import pygame
import random
import math
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

class BossBullet(pygame.sprite.Sprite):
    def __init__(self, assets, pos, direction):
        super().__init__()
        try:
            self.image = assets.load_image('enemy_projectile.png')
        except FileNotFoundError:
            self.image = pygame.Surface((8, 8))
            self.image.fill((255, 50, 50))
        self.rect = self.image.get_rect(center=pos)
        self.speed = 6
        self.direction = direction  # (dx, dy)

    def update(self):
        self.rect.x += self.direction[0] * self.speed
        self.rect.y += self.direction[1] * self.speed
        if (self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT or
                self.rect.right < 0 or self.rect.left > SCREEN_WIDTH):
            self.kill()


class WormBoss(pygame.sprite.Sprite):
    def __init__(self, assets):
        super().__init__()
        self.assets = assets
        self.images = []
        for i in range(1, 6):
            try:
                img = assets.load_image(f'worm_bossS{i}.png')
                img = pygame.transform.scale(img, (220, 45)) 
            except FileNotFoundError:
                img = pygame.Surface((100, 160))
                img.fill((255, 150, 0))
            self.images.append(img)

        self.health = 5
        self.hits_in_stage = 0
        self.image = self.images[0]
        self.rect = self.image.get_rect(center=(SCREEN_WIDTH / 2, 100))
        self.flip = False

        self.direction = 1
        self.speed = 3
        self.fire_timer = 0
        self.bullets = pygame.sprite.Group()

    def hit(self):
        self.hits_in_stage += 1
        if self.hits_in_stage >= 3:
            self.health -= 1
            if self.health <= 0:
                self.kill()
                return
            self.hits_in_stage = 0
            if self.flip == False:
                self.image = self.images[5 - self.health]
                self.speed += 3
            elif self.flip == True:
                self.image = self.images[5 - self.health]
                self.image = pygame.transform.flip(self.image, True, False)
                self.speed += 3

    def fire(self):
        center = self.rect.center
        if self.health == 5:
            self.bullets.add(BossBullet(self.assets, center, (0, -1)))
            self.bullets.add(BossBullet(self.assets, center, (0, 1)))
        elif self.health == 4:
            self.bullets.add(BossBullet(self.assets, center, (0, -1)))
            self.bullets.add(BossBullet(self.assets, center, (0, 1)))
            self.bullets.add(BossBullet(self.assets, center, (self.direction, 0)))
            self.bullets.add(BossBullet(self.assets, center, (-self.direction, 0)))
        elif self.health == 3:
            for dy in [-1, 1]:
                self.bullets.add(BossBullet(self.assets, center, (0, dy)))
            for dx in [-self.direction, self.direction]:
                self.bullets.add(BossBullet(self.assets, center, (dx, 0)))
        elif self.health == 2:
            for dy in [-1, 1]:
                self.bullets.add(BossBullet(self.assets, center, (0, dy)))
            for dx in [-self.direction, self.direction]:
                self.bullets.add(BossBullet(self.assets, center, (dx, 0)))
            self.bullets.add(BossBullet(self.assets, center, (0, 0.5)))
        elif self.health == 1:
            angles = [(-1, 0), (1, 0), (0, -1), (0, 1), (0.5, -0.5), (-0.5, -0.5)]
            for angle in angles:
                self.bullets.add(BossBullet(self.assets, center, angle))

    def update(self):
        self.rect.x += self.speed * self.direction

        # Clean screen wrap without disappearing
        if self.rect.left > SCREEN_WIDTH:
            self.rect.y += 20
            self.image = pygame.transform.flip(self.image, True, False)
            self.direction *= -1
            self.flip = True
        elif self.rect.right < 0:
            self.rect.y += 20
            self.image = pygame.transform.flip(self.image, True, False)
            self.direction *= -1
            self.flip = False

        # Fire bullets
        self.fire_timer += 1
        if self.fire_timer >= 60:
            self.fire()
            self.fire_timer = 0

        self.bullets.update()
