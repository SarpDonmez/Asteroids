import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

class Bullet(pygame.sprite.Sprite):
    def __init__(self, pos, angle, speed=10, color=(0, 255, 255)):
        super().__init__()
        self.image = pygame.Surface((4, 4))
        #self.image.fill((255, 255, 0)) #Default Yellow
        self.image.fill(color) #Nathan's blue
        self.rect = self.image.get_rect(center=pos)
        direction = pygame.Vector2(0, -1).rotate(angle)
        self.velocity = direction * speed

    def update(self):
        self.rect.move_ip(self.velocity)
        if (self.rect.right < 0 or self.rect.left > SCREEN_WIDTH or
                self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT):
            self.kill()