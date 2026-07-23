import os
import pygame
from constants import ASSET_DIR, SOUND_DIR

class Assets:
    """Loads and stores images and sounds."""
    def __init__(self):
        self.images = {}
        self.sounds = {}

    def load_image(self, name):
        path = os.path.join(ASSET_DIR, name)
        if name not in self.images:
            self.images[name] = pygame.image.load(path).convert_alpha()
        return self.images[name]

    def load_sound(self, name):
        path = os.path.join(SOUND_DIR, name)
        if name not in self.sounds:
            self.sounds[name] = pygame.mixer.Sound(path)
        return self.sounds[name]