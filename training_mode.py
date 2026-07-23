import random
import pygame
import json
from player import Player
from asteroid import Asteroid
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, TRAINING_HIGHSCORE_FILE


class TrainingMode:
    def __init__(self, assets, selected_ship):
        self.assets = assets
        self.player = Player(assets)
        self.player = Player(self.assets, selected_ship)
        self.all_sprites = pygame.sprite.Group(self.player)
        self.asteroids = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        self.score = 0
        self.wave = 4
        self.lives = 3
        self.high_score = self.load_high_score()

        for _ in range(self.wave):
            self.spawn_asteroid()

    def load_high_score(self):
        try:
            with open(TRAINING_HIGHSCORE_FILE, 'r') as f:
                return json.load(f).get('high_score', 0)
        except FileNotFoundError:
            return 0

    def save_high_score(self):
        with open(TRAINING_HIGHSCORE_FILE, 'w') as f:
            json.dump({'high_score': self.high_score}, f)

    def spawn_asteroid(self):
        asteroid = Asteroid(self.assets, size=3)
        self.all_sprites.add(asteroid)
        self.asteroids.add(asteroid)

    def update(self, keys):
        if keys[pygame.K_SPACE]:
            self.player.shoot(self.bullets)

        self.player.update(keys)
        self.asteroids.update()
        self.bullets.update()

        # Check collision with player
        hits = pygame.sprite.spritecollide(self.player, self.asteroids, False)
        if hits:
            #pygame.time.sleep(2)
            self.lives -= 1
            if self.lives < 0:
                if self.score > self.high_score:
                    self.high_score = self.score
                    self.save_high_score()
                return 'restart'
            else:
                # Respawn player position
                self.reset()

        # Check bullet-asteroid collisions
        collisions = pygame.sprite.groupcollide(self.bullets, self.asteroids, True, True)
        for bullet, ast_list in collisions.items():
            for ast in ast_list:
                self.score += 50
                for new_ast in ast.split():
                    self.all_sprites.add(new_ast)
                    self.asteroids.add(new_ast)

        # New wave
        if not self.asteroids:
            self.wave += 1
            for _ in range(self.wave):
                self.spawn_asteroid()

        return None
    
    def reset(self):
        center = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        self.player.vel_x = 0
        self.player.vel_y = 0
        self.player.velocity = pygame.Vector2(0, 0)
        self.player.angular_velocity = 0
        self.player.pos = center
        self.player.rect.center = center
        for asteroid in self.asteroids:
            self.all_sprites.remove(asteroid)
        self.asteroids.empty()
        self.bullets.empty()
        self.player.angle = 0
        for _ in range(self.wave):
            self.spawn_asteroid()

    def draw(self, surface, lives=0):
        surface.fill((0, 0, 20))
        self.all_sprites.draw(surface)
        self.bullets.draw(surface)

        font = pygame.font.SysFont('arial', 24)

        # Draw current score
        score_text = font.render(f'Score: {self.score}', True, (255, 255, 255))
        surface.blit(score_text, (10, 10))

        # Draw high score
        high_text = font.render(f'High Score: {self.high_score}', True, (255, 255, 255))
        surface.blit(high_text, (10, 40))

        # Draw game mode
        mode_text = font.render('Training', True, (255, 255, 255))
        surface.blit(mode_text, (10, 70))

        # Draw lives icons (if you decide to use lives)
        icon = pygame.transform.scale(self.player.image_idle, (20, 20))
        for i in range(lives):
            rect = icon.get_rect()
            rect.bottomright = (SCREEN_WIDTH - i * 25 - 10, SCREEN_HEIGHT - 10)
            surface.blit(icon, rect)