import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT


class Player(pygame.sprite.Sprite):
    def __init__(self, assets, ship_image_file='spaceship_modelS.png'):
        super().__init__()
        self.assets = assets
        self.ship_image_file = ship_image_file  
        self.image_idle = assets.load_image(self.ship_image_file)
        try:
            self.image_thrust = assets.load_image(self.ship_image_file.replace('.png', '_flight.png'))
        except FileNotFoundError:
            self.image_thrust = self.image_idle
        self.ship_image_file = ship_image_file
        self.image_idle = assets.load_image(self.ship_image_file)
        self.image = self.image_idle
        self.rect = self.image.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2))
        self.pos = pygame.Vector2(self.rect.center)
        self.velocity = pygame.Vector2(0, 0)
        self.angle = 0
        self.angular_velocity = 0
        self.thrusting = False
        self.thrust_timer = 0
        self.reload = 0

        self.bullet_color = (0, 255, 255)
        self.update_ship_image(ship_image_file)
        self.max_speed = 5

    def shoot(self, group):
        from bullet import Bullet
        if self.reload <= 0:
            bullet = Bullet(self.rect.center, -self.angle, color = self.bullet_color)
            group.add(bullet)
            self.reload = 15

    def update(self, keys):
        self.thrusting = False
        if keys[pygame.K_LEFT]:
            self.angular_velocity += 0.75
        if keys[pygame.K_RIGHT]:
            self.angular_velocity -= 0.75
        if keys[pygame.K_UP]:
            thrust = pygame.Vector2(0, -0.3).rotate(-self.angle)
            self.velocity += thrust
            self.thrusting = True

        self.angle += self.angular_velocity
        self.angular_velocity *= 0.9

        if not self.thrusting:
            self.velocity *= 0.99
        if self.velocity.length() > self.max_speed:
            self.velocity.scale_to_length(self.max_speed)
        self.pos += self.velocity
        self.rect.center = self.pos
        self.rect.clamp_ip(pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        self.pos = pygame.Vector2(self.rect.center)

        self.thrust_timer += 1
        if self.thrusting and self.thrust_timer % 10 < 5:
            self.image = pygame.transform.rotate(self.image_thrust, self.angle)
        else:
            self.image = pygame.transform.rotate(self.image_idle, self.angle)
        self.rect = self.image.get_rect(center=self.rect.center)
        if self.reload > 0:
            self.reload -= 1

    def update_ship_image(self, ship_image_file):
        self.ship_image_file = ship_image_file
        self.image_idle = self.assets.load_image(self.ship_image_file)
        try:
            self.image_thrust = self.assets.load_image(self.ship_image_file.replace('.png', '_flight.png'))
        except FileNotFoundError:
            self.image_thrust = self.image_idle
        self.image = self.image_idle

        # Set bullet color based on ship
        if self.ship_image_file == 'spaceship_modelS.png':
            self.bullet_color = (0, 220, 255)
        elif self.ship_image_file == 'spaceship_modelN.png':
            self.bullet_color = (0, 255, 255)
        elif self.ship_image_file == 'spaceship.png':
            self.bullet_color = (255, 255, 0)