import sys
import pygame
from pygame.sprite import Group
from src.ship import Ship
import src.game_functions as gf
from src.game_stats import GameStats
from src.settings import Settings
from src.button import Button
from src.scoreboard import Scoreboard

def run_game():

    ai_settings = Settings()
    # Initialize pygame, settings, and screen object.
    pygame.init()
    screen = pygame.display.set_mode((ai_settings.screen_width, ai_settings.screen_height))
    # Make the Play button.
    play_button = Button(ai_settings, screen, "Play")
    # ship instance
    ship = Ship(ai_settings, screen)
    # Make a group to store bullets in.
    bullets_container = Group()
    # Make an alien.
    aliens_container = Group()
    # Create an instance to store game statistics and create a scoreboard.
    stats = GameStats(ai_settings)
    sb = Scoreboard(ai_settings, screen, stats)
    # Start the main loop for the game.
    while True:

        gf.check_events(ai_settings, screen, stats, sb, play_button, ship, aliens_container, bullets_container)
        if stats.game_active:
            ship.update()
            # This line calls pygame.sprite.Group.update()
            bullets_container.update()
            gf.update_bullets(ai_settings, screen, stats, sb, ship, aliens_container, bullets_container)
            gf.update_aliens(ai_settings, screen, stats, sb, ship, aliens_container, bullets_container)
        gf.update_screen(ai_settings, screen, stats, sb, ship, aliens_container, bullets_container, play_button)
