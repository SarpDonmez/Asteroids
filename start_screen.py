import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

class StartScreen:
    def __init__(self, assets):
        self.assets = assets
        self.background = assets.load_image('backgroundS.png')
        self.background = pygame.transform.scale(
            self.background, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.font = pygame.font.Font('fonts/Orbitron-Medium.ttf', 32)

    def draw(self, surface):
        surface.blit(self.background, (0, 0))
        start = self.font.render('Press ENTER to Start', True, (255, 50, 0))
        train = self.font.render('Press T for Training', True, (255, 50, 0))
        quit_msg = self.font.render('Press Q to Quit', True, (255, 50, 0))
        full_screen_msg = self.font.render('Press F for Full Screen', True, (255, 50, 0))
        locker_msg = self.font.render('Press L for Locker', True, (255, 50, 0))
        surface.blit(start, start.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)))
        surface.blit(train, train.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 + 40)))
        surface.blit(quit_msg, quit_msg.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 + 80)))
        surface.blit(full_screen_msg, full_screen_msg.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 + 120)))
        surface.blit(locker_msg, locker_msg.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 + 160)))