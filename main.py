# Example file showing a basic pygame "game loop"
from maps.mapsetup import *

from logic import gameplay
from setup import *
from maps.mapsetup import draw_map
from UI.main_menu import MainMenu
from sprites.player import Player


col = None
respawn = None
main_menu = MainMenu(screen)

def reset_player_stats():   #global to test, ok to move to its own file in the future
    game_timer.elapsed_time = 0
    counter_for_coins.coins_collected = 0
    player_sprite.is_alive = True
    player_sprite.total_hearts = 3
    player_sprite._respawn()  # works


while running:
    dt = clock.tick(60) /1000  #current inverse of the frame rate, used to multiply current frame rate => 1. so movement stays consistent
    pygame.display.update()

    # poll for events
    for event in pygame.event.get():    # pygame.QUIT event means the user clicked X to close your window
        if event.type == pygame.QUIT:
            running = False
        if main_menu.active:
             main_menu.handle_event(event)
             continue # skip the rest of the loop if we're in the main menu
        selected_map = lvl_select.handle_event(event)
        if selected_map is not None:
            reset_player_stats()
            map = selected_map
        pause_menu.handle_event(event)      # let the pause menu check for ESC (toggles pause on/off)
        if pause_menu.go_to_menu:
            pause_menu.go_to_menu = False
            main_menu.active = True
            lvl_select.state = True
            lvl_select.is_paused = True
            col = None
        if pause_menu.restart:
            reset_player_stats()
            pause_menu.restart = False
            
  
    if main_menu.active:
        main_menu.draw()
    elif col is None:
            lvl_select.draw(screen)
    # ---------- GAME LOGIC: only runs when not paused ----------
    if not lvl_select.state:
        
        col, respawn = draw_map(screen, map, background)
        if not pause_menu.is_paused:
            gameplay(dt,col)
        if player_sprite.is_alive == True:
            player_sprites.draw(screen) # draw player
        coin_sprites.draw(screen)  #draw the coin onto the screen
        trap_sprites.draw(screen)
        player_sprite.display_health(screen)
        counter_for_coins.display(screen, TOTAL_COINS)
        game_timer.display(screen)
        pause_menu.draw()  # draw the pause overlay if paused

    

pygame.quit()