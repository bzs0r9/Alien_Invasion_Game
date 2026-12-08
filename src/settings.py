from pathlib import Path
import pygame

class Settings():
    """A class to store all settings for Alien Invasion."""
    def __init__(self):
        """Initialize the game's settings."""

        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800

        # Tonalidad	RGB
        # Gris claro	    192, 192, 192
        self.bg_color = (150, 150, 150)

        # Ship settings
        self.ship_speed_factor = 1.5
        self.ship_limit = 3

        # Bullet settings
        self.bullet_speed_factor = 3
        self.bullet_width = 5 # 3
        self.bullet_height = 20 # 15
        # White bullets
        self.bullet_color = 255, 255, 255
        self.bullets_allowed = 3

        # Alien settings
        self.alien_speed_factor = 1
        self.fleet_drop_speed = 10
        # fleet_direction of 1 represents right; -1 represents left.
        # self.fleet_direction = 1

        # How quickly the game speeds up
        self.speedup_scale = 1.1    # 10%
        # How quickly the alien point values increase
        self.score_scale = 1.5

        self.initialize_dynamic_settings()


    def load_background_init_image(self):
        # Load background image
        images_path = Path(__file__).resolve().parent.parent / "images" / "Retro_Pixel_Space_Dogfight.png"
        self.bg_image = pygame.image.load(str(images_path)).convert()
        self.bg_image = pygame.transform.scale(self.bg_image,(self.screen_width, self.screen_height))
        pygame.display.set_caption("Alien Invasion")

    def initialize_dynamic_settings(self):
        """Initialize settings that change throughout the game."""
        self.ship_speed_factor = 1.5
        self.bullet_speed_factor = 3

        self.alien_speed_factor = 1
        # fleet_direction of 1 represents right; -1 represents left.
        self.fleet_direction = 1
        # Scoring
        self.alien_points = 50

    def increase_speed(self):
        """Increase speed settings."""
        self.ship_speed_factor *= self.speedup_scale
        self.bullet_speed_factor *= self.speedup_scale
        self.alien_speed_factor *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)
        print(self.alien_points)
