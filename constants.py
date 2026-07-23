import os

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSET_DIR = os.path.join(BASE_DIR, 'images')
SOUND_DIR = os.path.join(BASE_DIR, 'sounds')
SAVE_FILE = os.path.join(BASE_DIR, 'save.json')
TRAINING_HIGHSCORE_FILE = os.path.join(BASE_DIR, 'training_highscore.json')