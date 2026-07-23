import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

class LockerScreen:
    def __init__(self, assets, selected_ship):
        self.assets = assets
        self.background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.background.fill((0, 0, 20))
        self.font = pygame.font.Font('fonts/Orbitron-Medium.ttf', 28)

        # Ship options (image file + label)
        self.ships = [
            {'file': 'spaceship_modelS.png', 'label': 'Model S'},
            {'file': 'spaceship_modelN.png', 'label': 'Model N'},
            {'file': 'spaceship.png', 'label': 'Model C'}
        ]

        # Load ship images
        self.ship_images = []
        for ship in self.ships:
            img = self.assets.load_image(ship['file'])
            img = pygame.transform.scale(img, (100, 100))
            self.ship_images.append(img)

        # Keep track of which one is selected
        self.selected_index = next(
            (i for i, ship in enumerate(self.ships) if ship['file'] == selected_ship),
            0
        )

    def draw(self, surface):
        surface.blit(self.background, (0, 0))

        title = self.font.render('Select Your Spaceship', True, (255, 255, 255))
        surface.blit(title, title.get_rect(center=(SCREEN_WIDTH / 2, 50)))

        spacing = 180
        start_x = SCREEN_WIDTH / 2 - (spacing * (len(self.ships) - 1) / 2)

        for i, ship in enumerate(self.ships):
            x = start_x + i * spacing
            y = SCREEN_HEIGHT / 2
            rect = self.ship_images[i].get_rect(center=(x, y))
            surface.blit(self.ship_images[i], rect)

            label = self.font.render(ship['label'], True, (255, 255, 255))
            surface.blit(label, label.get_rect(center=(x, y + 80)))

            # Draw green border if selected
            if i == self.selected_index:
                pygame.draw.rect(surface, (0, 255, 0), rect, 4)

    def move_selection(self, direction):
        self.selected_index = (self.selected_index + direction) % len(self.ships)

    def get_selected_ship(self):
        return self.ships[self.selected_index]['file']