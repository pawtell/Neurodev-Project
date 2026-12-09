# Example file showing a basic pygame "game loop"
from logic import gameplay
import game_settings
from setup import *
from maps.mapsetup import draw_map, initialize_map
from UI.menu_manager import MenuManager
#from UI.win_screen import WinScreen    # moved to MenuManager
from sprites.player import SPAWN_MIDBOTTOM


col = None
selected_map = None
total_level_coins = 0
level_complete = False
menus = MenuManager(screen, background, pause_menu)
#win_screen = WinScreen(screen)    # moved to MenuManager


def reset_player_stats():   #global to test, ok to move to its own file in the future
    difficulty = game_settings.difficulty
    game_timer.elapsed_time = 0
    game_timer.time_limit = time_limit + game_settings.EXTRA_TIME[difficulty] # adjust time limit based on difficulty
    counter_for_coins.coins_collected = 0
    player_sprite.is_alive = True
    player_sprite.total_hearts = game_settings.HEARTS[difficulty] # adjust hearts based on difficulty
    player_sprites.add(player_sprite)


def start_level(level_map):
    collisions, coin_positions, trap_positions, spawn_point = initialize_map(level_map)
    reset_player_stats()
    player_sprite._respawn(spawn_point if spawn_point is not None else SPAWN_MIDBOTTOM)

    coin_sprites.empty()
    for position in coin_positions:
        coin.Coin(coin_surf, position, coin_sprites)

    trap_sprites.empty()
    for position in trap_positions:
        trap.Trap(trap_surf, position, trap_sprites)

    return collisions, len(coin_sprites)


while running:
    dt = clock.tick(60) /1000  #current inverse of the frame rate, used to multiply current frame rate => 1. so movement stays consistent
    pygame.display.update()

    # poll for events
    for event in pygame.event.get():    # pygame.QUIT event means the user clicked X to close your window
        if event.type == pygame.QUIT:
            running = False
        if menus.is_active():
            menus.handle_event(event)
            continue # skip the rest of the loop if we're in the main menu
        new_map = lvl_select.handle_event(event)
        if new_map is not None:
            selected_map = new_map
            col, total_level_coins = start_level(selected_map)
            level_complete = False
        if lvl_select.go_back:
            lvl_select.go_back = False
            menus.show_main_menu()
        if col is not None:
            pause_menu.handle_event(event)      # let the pause menu check for ESC (toggles pause on/off)
            
  
    # Handled once per frame, after all events, so a click on the pause
    # menu, death screen or win screen is acted on before drawing.
    if pause_menu.go_to_menu:
        pause_menu.go_to_menu = False
        menus.show_main_menu()
        lvl_select.state = True
        lvl_select.is_paused = True
        col = None
    #if pause_menu.open_settings:
    #    pause_menu.open_settings = False
    #    menus.show_pause_settings()
    if pause_menu.restart:
        if selected_map is not None:
            col, total_level_coins = start_level(selected_map)
            level_complete = False
        pause_menu.restart = False

    if menus.is_active():
        menus.draw()
    elif col is None:
            lvl_select.draw(screen)
    # ---------- GAME LOGIC: only runs when not paused ----------
    if selected_map is not None and not menus.is_active() and not lvl_select.state:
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
        #if level_complete and not pause_menu.is_paused:
        #    win_screen.draw()
        pause_menu.draw()  # draw the pause overlay if paused
        if player_sprite.is_dead():
            menus.show_death_screen()   # the menus take over from the next frame
        if level_complete:
            menus.show_win_screen()     # same for the "Level Complete!" screen

    

pygame.quit()