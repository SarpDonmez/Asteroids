import random
import pygame
from player import Player
from asteroid import Asteroid
from worm_boss import WormBoss
from mother_ship import MotherShip
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

class Level:
    def __init__(self, assets, number, selected_ship):
        self.assets = assets
        self.number = number
        self.player = Player(self.assets, selected_ship)
        self.player.update_ship_image(selected_ship)
        self.all_sprites = pygame.sprite.Group(self.player)
        self.asteroids = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        self.boss = None
        self.boss_bullets = pygame.sprite.Group()
        self.create_level()

    def create_level(self):
        if self.number in (1, 2, 4):
            for _ in range(3 + self.number):
                asteroid = Asteroid(self.assets, size=3)
                self.all_sprites.add(asteroid)
                self.asteroids.add(asteroid)
        elif self.number == 3:
            self.boss = WormBoss(self.assets)
            self.all_sprites.add(self.boss)
        elif self.number == 5:
            self.boss = MotherShip(self.assets)
            self.all_sprites.add(self.boss)

    def update(self, keys):
        if keys[pygame.K_SPACE]:
            self.player.shoot(self.bullets)

        self.player.update(keys)
        self.asteroids.update()
        self.bullets.update()
        if self.boss:
            self.boss.update()
            if not self.boss.alive():
                self.boss = None
            self.boss_bullets.update()

        
        if pygame.sprite.spritecollide(self.player, self.asteroids, False):
            return 'restart'
        if self.boss and pygame.sprite.collide_rect(self.player, self.boss):
            return 'restart'
        if self.boss and hasattr(self.boss, 'bullets'):
            if pygame.sprite.spritecollide(self.player, self.boss.bullets, False):
                return 'restart'

        collisions = pygame.sprite.groupcollide(self.bullets, self.asteroids, True, True)
        for bullet, ast_list in collisions.items():
            for ast in ast_list:
                for new_ast in ast.split():
                    self.all_sprites.add(new_ast)
                    self.asteroids.add(new_ast)

        if self.boss:
            hits = pygame.sprite.spritecollide(self.boss, self.bullets, True)
            for _ in hits:
                if hasattr(self.boss, 'hit'):
                    self.boss.hit()
                    # Fix: clear the boss reference if it died
                    if not self.boss.alive():
                        self.boss = None

        if not self.asteroids and not self.boss:
            return 'next'
        return None

    def draw(self, surface, lives=0):
        surface.fill((0, 0, 20))
        self.all_sprites.draw(surface)
        self.bullets.draw(surface)
        if self.boss and hasattr(self.boss, 'bullets'):
            self.boss.bullets.draw(surface)

        font = pygame.font.SysFont('arial', 24)
        level_text = font.render(f'Level: {self.number}', True, (255, 255, 255))
        surface.blit(level_text, (10, 10))
        icon = pygame.transform.scale(self.player.image_idle, (20, 20))
        for i in range(lives):
            rect = icon.get_rect()
            rect.bottomright = (SCREEN_WIDTH - i * 25 - 10, SCREEN_HEIGHT - 10)
            surface.blit(icon, rect)