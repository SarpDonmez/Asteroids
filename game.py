import json
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, SAVE_FILE
from assets import Assets
from start_screen import StartScreen
from story_screen import StoryScreen
from level import Level
from training_mode import TrainingMode
from locker import LockerScreen

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption('Asteroids')
        pygame.mouse.set_visible(False)
        self.clock = pygame.time.Clock()
        self.assets = Assets()
        self.state = 'start'
        self.level_number = 1
        self.lives = 3
        self.load_save()
        self.start_screen = StartScreen(self.assets)
        self.story_screen = None
        self.level = None
        self.training = None
        self.fullscreen = False

        # Create a dedicated game surface for rendering
        self.game_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))

        self.locker_screen = None
        self.selected_ship = 'spaceship_modelS.png'  # default ship

        #music 
        self.lobby_music = 'sounds/lobby_theme.wav'
        self.gameplay_music = 'sounds/game_theme.wav'
        self.boss_music = 'sounds/boss_music.wav'

    def load_save(self):
        try:
            with open(SAVE_FILE, 'r') as f:
                data = json.load(f)
                self.level_number = data.get('level', 1)
        except FileNotFoundError:
            self.level_number = 1

    def save(self):
        with open(SAVE_FILE, 'w') as f:
            json.dump({'level': self.level_number}, f)

    def set_display_mode(self, fullscreen):
        if fullscreen:
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
            info = pygame.display.Info()
            self.screen_width = info.current_w
            self.screen_height = info.current_h
        else:
            self.screen_width = SCREEN_WIDTH
            self.screen_height = SCREEN_HEIGHT
            self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))

        # Update offset correctly after getting actual screen dimensions
        self.x_offset = (self.screen_width - SCREEN_WIDTH) // 2
        self.y_offset = (self.screen_height - SCREEN_HEIGHT) // 2

    def play_music(self, track, loops=-1, volume=0.7):
        pygame.mixer.music.stop()
        pygame.mixer.music.load(track)
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(loops)

    def run(self):
        running = True
        while running:
            dt = self.clock.tick(FPS)
            keys = pygame.key.get_pressed()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        running = False

                    elif event.key == pygame.K_ESCAPE:
                        if self.state == 'pause':
                            self.state = self.prev_state
                            pygame.mouse.set_visible(False)

                        elif self.state == 'locker':
                                # Return to previous screen
                                self.state = self.prev_state
                        else:
                            self.prev_state = self.state
                            self.state = 'pause'
                            pygame.mouse.set_visible(True)

                    elif event.key == pygame.K_f:
                        self.fullscreen = not self.fullscreen
                        self.set_display_mode(self.fullscreen)

                    elif event.key == pygame.K_l:
                        if self.state != 'locker':
                            self.locker_screen = LockerScreen(self.assets, self.selected_ship)
                            self.prev_state = self.state
                            self.state = 'locker'

                    elif self.state == 'start':
                        if event.key == pygame.K_RETURN:
                            self.state = 'story'
                            self.lives = 3
                            self.story_screen = StoryScreen(self.assets, [
                                'Aliens are invading Earth!',
                                'Fly past the asteroids to reach the mother ship.'
                            ])
                        elif event.key == pygame.K_t:
                            self.state = 'training'
                            self.training = TrainingMode(self.assets, self.selected_ship)

                    elif self.state == 'story':
                        if self.story_screen.finished and event.key == pygame.K_RETURN:
                            self.state = 'level'
                            self.level = Level(self.assets, self.level_number, self.selected_ship)

                            if self.level_number in (3, 5):
                                self.play_music(self.boss_music)
                            else:
                                self.play_music(self.gameplay_music)

                    elif self.state == 'training':
                        if event.key == pygame.K_ESCAPE:
                            self.state = 'start'

                    elif self.state == 'locker':
                        if event.key == pygame.K_LEFT:
                            self.locker_screen.move_selection(-1)
                        elif event.key == pygame.K_RIGHT:
                            self.locker_screen.move_selection(1)
                        elif event.key == pygame.K_RETURN:
                            self.selected_ship = self.locker_screen.get_selected_ship()
                            self.state = self.prev_state

                        # Update player images in level or training mode immediately if necessary
                            if self.prev_state == 'level' and self.level:
                                self.level.player.update_ship_image(self.selected_ship)
                            elif self.prev_state == 'training' and self.training:
                                self.training.player.update_ship_image(self.selected_ship)

                    elif self.state == 'end_story':
                        if self.end_story_screen.finished and event.key == pygame.K_RETURN:
                            self.level_number = 1
                            self.lives = 3
                            self.state = 'start'
                            self.play_music(self.lobby_music)

            # Clear game_surface before drawing anything new
            self.game_surface.fill((0, 0, 0))

            # Draw to game_surface (not screen!)
            if self.state == 'start':
                self.start_screen.draw(self.game_surface)
                if not pygame.mixer.music.get_busy():
                    self.play_music(self.lobby_music)

            elif self.state == 'story':
                self.story_screen.update(dt)
                self.story_screen.draw(self.game_surface)

            elif self.state == 'level':
                result = self.level.update(keys)
                self.level.draw(self.game_surface, self.lives)
                if result == 'restart':
                    self.lives -= 1
                    if self.lives < 0:
                        self.level_number = 1
                        self.state = 'start'
                        self.play_music(self.lobby_music) 
                        self.save()
                        continue
                    self.level = Level(self.assets, self.level_number, self.selected_ship,)
                elif result == 'next':
                    self.level_number += 1
                    self.lives = 3
                    if self.level_number > 5:
                        self.state = 'end_story'
                        self.end_story_screen = StoryScreen(self.assets, [
                            'Congratulations!',
                            'You have destroyed the alien mother ship!',
                            'Earth is safe... for now.'
                        ])
                    else:
                        self.level = Level(self.assets, self.level_number, self.selected_ship,)

                        if self.level_number in (3, 5):
                            self.play_music(self.boss_music)
                        else:
                            self.play_music(self.gameplay_music)
                    self.save()

            elif self.state == 'training':
                result = self.training.update(keys)
                self.training.draw(self.game_surface, self.training.lives)
                if result == 'restart':
                    self.training = TrainingMode(self.assets, self.selected_ship)

            elif self.state == 'locker':
                self.locker_screen.draw(self.game_surface)

            elif self.state == 'pause':
                self.game_surface.fill((0, 0, 0))
                font = pygame.font.SysFont('arial', 32)
                cont = font.render('Continue', True, (255, 255, 255))
                restart = font.render('Restart Level', True, (255, 255, 255))
                start = font.render('Restart Game', True, (255, 255, 255))
                cont_rect = cont.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 - 40))
                res_rect = restart.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2))
                start_rect = start.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 + 40))
                self.game_surface.blit(cont, cont_rect)
                self.game_surface.blit(restart, res_rect)
                self.game_surface.blit(start, start_rect)
                mouse = pygame.mouse.get_pressed()
                mouse = pygame.mouse.get_pressed()
                if mouse[0]:
                    pos = pygame.mouse.get_pos()
                    if self.fullscreen:
                        # scale mouse pos to game_surface scale
                        scale_w = self.screen_width / SCREEN_WIDTH
                        scale_h = self.screen_height / SCREEN_HEIGHT
                        scale_factor = min(scale_w, scale_h)
                        x_offset = (self.screen_width - SCREEN_WIDTH * scale_factor) // 2
                        y_offset = (self.screen_height - SCREEN_HEIGHT * scale_factor) // 2

                        # convert screen-space pos to game-surface space
                        game_x = (pos[0] - x_offset) / scale_factor
                        game_y = (pos[1] - y_offset) / scale_factor
                        game_pos = (game_x, game_y)
                    else:
                        game_pos = pos
                        
                    if cont_rect.collidepoint(game_pos):
                        self.state = self.prev_state
                        pygame.mouse.set_visible(False)
                    elif res_rect.collidepoint(game_pos):
                        if self.prev_state == 'level':
                            self.level = Level(self.assets, self.level_number, self.selected_ship,)
                        self.state = self.prev_state
                        pygame.mouse.set_visible(False)
                    elif start_rect.collidepoint(game_pos):
                        self.level_number = 1
                        self.lives = 3
                        self.state = 'start'
                        pygame.mouse.set_visible(False)

                    if cont_rect.collidepoint(game_pos):
                        self.state = self.prev_state
                    elif res_rect.collidepoint(game_pos):
                        if self.prev_state == 'level':
                            self.level = Level(self.assets, self.level_number, self.selected_ship)
                        self.state = self.prev_state
                    elif start_rect.collidepoint(game_pos):
                        self.level_number = 1
                        self.lives = 3
                        self.state = 'start'

            elif self.state == 'end_story':
                self.end_story_screen.update(dt)
                self.end_story_screen.draw(self.game_surface)

            # Finally, blit the game_surface onto the actual screen
            if self.fullscreen:
                self.screen.fill((0, 0, 0))

                # Calculate scaling factor to preserve aspect ratio
                scale_w = self.screen_width / SCREEN_WIDTH
                scale_h = self.screen_height / SCREEN_HEIGHT
                scale_factor = min(scale_w, scale_h)

                # Calculate new scaled size
                scaled_width = int(SCREEN_WIDTH * scale_factor)
                scaled_height = int(SCREEN_HEIGHT * scale_factor)

                # Scale the game surface
                scaled_surface = pygame.transform.smoothscale(self.game_surface, (scaled_width, scaled_height))

                # Calculate centering position
                x_offset = (self.screen_width - scaled_width) // 2
                y_offset = (self.screen_height - scaled_height) // 2

                self.screen.blit(scaled_surface, (x_offset, y_offset))
            else:
                self.screen.blit(self.game_surface, (0, 0))

            pygame.display.flip()

        pygame.mouse.set_visible(True)
        pygame.quit()
        self.save()