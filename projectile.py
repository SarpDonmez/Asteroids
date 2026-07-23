import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

class Projectile(pygame.sprite.Sprite):
    """Projectile fired by enemies toward the player."""
    def __init__(self, assets, pos, velocity):
        super().__init__()
        self.image = assets.load_image('enemy_projectile.png')
        self.rect = self.image.get_rect(center=pos)
        self.velocity = pygame.Vector2(velocity)

    def update(self):
        self.rect.centerx += self.velocity.x
        self.rect.centery += self.velocity.y
        if (self.rect.right < 0 or self.rect.left > SCREEN_WIDTH or
                self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT):
            self.kill()