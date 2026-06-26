import sys

import pygame
from pygame.sprite import Group

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship
from alien import Alien
import game_functions as gf

def run_game():
    #initialize pygame, settings, and the screen object
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height))
    pygame.display.set_caption("Alien Invasion")


    #make the play button.
    play_button = Button(ai_settings,screen,"Play")
    #create an instance to store game statistics and create a scoreboard.
    stats = GameStats(ai_settings)
    sb = Scoreboard(ai_settings, screen, stats)
    #make a ship
    ship = Ship(ai_settings,screen)
    #make a group to store bullets in.
    bullets = Group()
    #make a group of aliens.
    aliens = Group()
    

    #create the fleet of aliens
    gf.create_fleet(ai_settings,screen,ship,aliens)

    #set the background color
    bg_color = (230, 230, 230)

    # Start the main loop for the game.
    while True:
        gf.check_events(ai_settings, stats, screen, sb, ship, aliens, bullets, play_button)
        
        if stats.game_active:
            ship.update()
            gf.update_bullets(ai_settings, stats, screen, sb, ship, aliens, bullets)
            gf.update_aliens(ai_settings, stats, screen, sb, ship, aliens, bullets)
            print(len(bullets))
        
        gf.update_screen(ai_settings, stats, screen, sb, ship, aliens, bullets, play_button)


        # Redraw the screen during each pass through the loop.
        screen.fill(ai_settings.bg_color)
        ship.blitme()

        # Make the most recently drawn screen visible.
        pygame.display.flip()

run_game()
