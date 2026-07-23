import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

class StoryScreen:
    def __init__(self, assets, lines):
        self.assets = assets
        self.lines = lines
        self.font = pygame.font.SysFont('arial', 24)
        self.current_line = 0
        self.timer = 0
        self.type_pos = 0
        self.finished = False
        self.sound = assets.load_sound('typewriter.wav')
        self.channel = None

    def update(self, dt):
        if self.finished:
            if self.channel:
                self.channel.stop()
                self.channel = None
            return

        self.timer += dt
        if self.timer > 50:  # typing speed
            self.timer = 0
            self.type_pos += 1

            # Start the looping typewriter sound if not playing
            if self.channel is None:
                self.channel = self.sound.play(-1)

            if self.type_pos > len(self.lines[self.current_line]):
                self.type_pos = 0
                self.current_line += 1

                if self.current_line >= len(self.lines):
                    # End of story — stop the looping sound
                    if self.channel:
                        self.channel.stop()
                        self.channel = None
                    self.finished = True

    def draw(self, surface):
        surface.fill((0, 0, 0))
        y = SCREEN_HEIGHT / 2 - 20 * len(self.lines)
        for i in range(self.current_line):
            text = self.font.render(self.lines[i], True, (255, 255, 255))
            surface.blit(text, (50, y))
            y += 30
        if not self.finished:
            part = self.lines[self.current_line][:self.type_pos]
            text = self.font.render(part, True, (255, 255, 255))
            surface.blit(text, (50, y))

    def stop(self):
        if self.channel:
            self.channel.stop()
            self.channel = None