# Example file showing a basic pygame "game loop"
from maps.mapsetup import *

from logic import gameplay
from setup import *
from maps.mapsetup import draw_map
from UI.main_menu import MainMenu
from UI.win_screen import WinScreen
from sprites.player import Player
import random


col = None
respawn = None
respawn_point = []
selected_map = None
total_level_coins = 0
level_complete = False
main_menu = MainMenu(screen, background)
win_screen = WinScreen(screen)


def load_coins():
    available_XY_coin_positions = possible_XY_coin_positions.copy()
    coin_sprites.empty()
    for i in range(TOTAL_COINS):
        if not available_XY_coin_positions:
            break
        x, y = random.choice(available_XY_coin_positions)
        coin_sprite = coin.Coin(coin_surf, x, y, 40, coin_sprites)
        available_XY_coin_positions.remove((x, y))
    return len(coin_sprites)

def load_traps():
    available_XY_trap_positions = possible_XY_trap_positions.copy()
    trap_sprites.empty()
    for i in range(TOTAL_TRAPS):
        if not available_XY_trap_positions:
            break
        x, y = random.choice(available_XY_trap_positions)
        trap_sprite = trap.Trap(trap_surf, x, y, 40, trap_sprites)
        available_XY_trap_positions.remove((x,y))
    print("Number of traps:", len(trap_sprites))


def reset_player_stats():   #global to test, ok to move to its own file in the future
    game_timer.elapsed_time = 0
    counter_for_coins.coins_collected = 0
    player_sprite.is_alive = True
    player_sprite.total_hearts = 3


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
        new_map = lvl_select.handle_event(event)
        if new_map is not None:
            selected_map = new_map
            reset_player_stats()
            col, respawn, possible_XY_coin_positions, possible_XY_trap_positions, respawn_point = initialize_map(screen, selected_map, background)
            print(f"RESPAWN POINT POSITION ???????????? {respawn_point}")
            player_sprite._respawn(respawn_point)
            total_level_coins = load_coins()
            level_complete = False
            load_traps()
        pause_menu.handle_event(event)      # let the pause menu check for ESC (toggles pause on/off)
        if pause_menu.go_to_menu:
            pause_menu.go_to_menu = False
            main_menu.active = True
            lvl_select.state = True
            lvl_select.is_paused = True
            col = None
        if pause_menu.restart:
            if selected_map is not None:
                reset_player_stats()
                col, respawn, possible_XY_coin_positions, possible_XY_trap_positions, respawn_point = initialize_map(screen, selected_map, background)
                player_sprite._respawn(respawn_point)
                total_level_coins = load_coins()
                level_complete = False
                load_traps()
            pause_menu.restart = False
            
  
    if main_menu.active:
        main_menu.draw()
    elif col is None:
            lvl_select.draw(screen)
    # ---------- GAME LOGIC: only runs when not paused ----------
    if selected_map is not None and not main_menu.active and not lvl_select.state:
        draw_map(screen, selected_map, background)
        if not pause_menu.is_paused and not level_complete:
            gameplay(dt,col)
            # Finish the level only if the player is still alive after the pickup.
            level_complete = (
                total_level_coins > 0
                and counter_for_coins.coins_collected == total_level_coins
                and player_sprite.alive()
                and player_sprite.total_hearts > 0
            )
        if player_sprite.is_alive == True:
            player_sprites.draw(screen) # draw player
        player_sprite.display_health(screen)
        coin_sprites.draw(screen)  #draw the coin onto the screen
        trap_sprites.draw(screen)
        counter_for_coins.display(screen, total_level_coins)
        game_timer.display(screen)
        if level_complete and not pause_menu.is_paused:
            win_screen.draw()
        pause_menu.draw()  # draw the pause overlay if paused

    

pygame.quit()
