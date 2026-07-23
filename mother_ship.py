import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from alien_bullet import AlienBullet

class MotherShip(pygame.sprite.Sprite):
    def __init__(self, assets):
        super().__init__()
        self.images = []
        for i in range(1, 6):
            try:
                img = assets.load_image(f'mother_shipS{i}.png')
                img = pygame.transform.scale(img, (140, 90)) 
            except FileNotFoundError:
                img = pygame.Surface((100, 160))
                img.fill((255, 150, 0))
            self.images.append(img)

        self.image = self.images[0]
        self.rect = self.image.get_rect(center=(SCREEN_WIDTH/2, 100))
        self.health = 3
        self.hits_in_stage = 0
        self.direction = pygame.Vector2(2, 2)
        self.bullets = pygame.sprite.Group()
        self.timer = 0
        self.fire_rate = 60

        # death animation stuff
        self.dying = False
        self.death_sheet = assets.load_image('mothership_explosion.png')  # your sprite sheet
        self.frame_index = 0
        self.frame_timer = 0
        self.frames = []
        for i in range(60):  # assuming 60 frames horizontally
            frame = self.death_sheet.subsurface(pygame.Rect((i % 6) * 72, (i // 6) * 42, 72, 42))
            self.frames.append(pygame.transform.scale(frame, (140, 90)))

        # death sound
        self.death_sound = assets.load_sound('mothership_explosion.wav')
        self.death_sound_played = False

    def hit(self):

        if self.dying:
            return
        self.hits_in_stage += 1
        if self.hits_in_stage >= 5:
            self.health -= 1
            if self.health <= 0:
                if self.health <= 0:
                    self.dying = True  # trigger death animation
                    self.frame_index = 0
                    self.frame_timer = 0
                    if not self.death_sound_played:
                        self.death_sound.play()
                        self.death_sound_played = True
                    return
                self.kill()
                return
            self.hits_in_stage = 0
            self.image = self.images[3 - self.health]
            self.direction *= 1.5
            self.fire_rate -= 10

    def update(self):
        self.bullets.update()

        if self.dying:
            self.frame_timer += 1
            if self.frame_timer >= 5:  # hold each frame for 5 game frames
                self.frame_timer = 0
                self.frame_index += 1
                if self.frame_index < len(self.frames):
                    self.image = self.frames[self.frame_index]
                else:
                    self.kill()  # remove ship after animation
            return  # skip normal update when dying

        self.rect.move_ip(self.direction)
        if self.rect.left < 0 or self.rect.right > SCREEN_WIDTH:
            self.direction.x *= -1
        if self.rect.top < 0 or self.rect.bottom > SCREEN_HEIGHT / 2:
            self.direction.y *= -1
        self.timer += 1
        if self.timer % self.fire_rate == 0:
            if self.health == 1:
                for angle in (0, 45, 90, 125, 180, 225, 270, 315):
                    bullet = AlienBullet(self.rect.center, angle, 5, (255, 0, 0))
                    self.bullets.add(bullet)
            else:
                for angle in (0, 90, 180, 270):
                    if self.health == 2:
                        bullet = AlienBullet(self.rect.center, angle, 5, (0, 255, 50))
                        self.bullets.add(bullet)
                    else:
                        bullet = AlienBullet(self.rect.center, angle, 5, (0,220, 225))
                        self.bullets.add(bullet)
        self.bullets.update()