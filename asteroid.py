import random
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

class Asteroid(pygame.sprite.Sprite):
    def __init__(self, assets, size=3, pos=None):
        """size 3=large, 2=medium, 1=small"""
        super().__init__()
        self.assets = assets
        self.size = size
        base = assets.load_image('asteroidE.png')
        if size == 3:
            scale = 1.0
        elif size == 2:
            scale = 0.65
        else:
            scale = 0.5
        self.image = pygame.transform.scale(
            base, (int(base.get_width() * scale), int(base.get_height() * scale)))
        self.rect = self.image.get_rect()

        # self.pos = pygame.Vector2(pos if pos else (
        #     random.randint(0, SCREEN_WIDTH),
        #     random.randint(0, SCREEN_HEIGHT)))
        
        if pos:
            self.pos = pygame.Vector2(pos)
        else:
            while True:
                x = random.randint(0, SCREEN_WIDTH)
                y = random.randint(0, SCREEN_HEIGHT)
                # avoid spawning near the center area
                if not (350 < x < 450 and 250 < y < 350):
                    break
            self.pos = pygame.Vector2(x, y)

        self.rect.center = self.pos
        self.velocity = pygame.Vector2(random.choice([-2, -1, 1, 2]), random.choice([-2, -1, 1, 2]))

    def update(self):
        self.pos += self.velocity
        self.rect.center = self.pos
        if self.rect.left < 0 or self.rect.right > SCREEN_WIDTH:
            self.velocity.x *= -1
            self.pos += self.velocity
            self.rect.centerx = max(self.rect.width//2, min(SCREEN_WIDTH - self.rect.width//2, self.rect.centerx))
        if self.rect.top < 0 or self.rect.bottom > SCREEN_HEIGHT:
            self.velocity.y *= -1
            self.pos += self.velocity
            self.rect.centery = max(self.rect.height//2, min(SCREEN_HEIGHT - self.rect.height//2, self.rect.centery))

    def split(self):
        """Return list of smaller asteroids after destruction."""
        new = []
        if self.size > 1:
            for _ in range(2):
                new.append(Asteroid(self.assets, self.size - 1, self.pos))
        return new