# Example file showing a basic pygame "game loop"
import pygame
from os.path import join
from sprites import coin, enemy, platform, player , trap
from UI.Timer import Timer
from UI.pause_menu import PauseMenu
from UI.coin_counter import CoinCounter
from maps.mapsetup import *
#from UI.lvl_select import lvlSel

def resizeimg(image,x,y): #small resize function to use when needed, uses pygame's transform function
    resize = pygame.transform.scale(image,(x, y))
    return resize


# pygame setup
pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 720
TILE_SIZE = 40
TOTAL_COINS = 4
TOTAL_HEARTS = 3
time_limit = 20 #when we add more levels, we can update the time limit to less or more. 
game_timer = Timer(time_limit)
counter_for_coins = CoinCounter(coins_collected=0)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
background = pygame.image.load(join('img', 'bg1.png')).convert()
background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
map = load_map() #loads the map from level setup fix???
pause_menu = PauseMenu(screen)
#level_sel = lvlSel(screen)
running = True
clock = pygame.time.Clock()  #helper for framerate


######   DECLARE SURFACE IMAGE   ######
trap_surf = pygame.image.load(join('img', 'trap.png')).convert_alpha()
coin_surf = pygame.image.load(join('img', 'coin.png')).convert_alpha()


# 40x40 tiles in game   .................. can only go from (x_pos=(0-19), y_pos=(0-17)) if using bottomleft=
coin_xy_positions = [(1,14), (6,16), (13,14), (14,4)]
trap_xy_positions = [(1,16), (13,16), (12,5), (9, 2)]
#------------ sprite initialization ----------------------#
coin_sprites = pygame.sprite.Group()  #creates a sprite group for coins, so duplicated coin sprites can be declared
for x,y in coin_xy_positions:
    coin_sprite = coin.Coin(coin_surf, x, y, TILE_SIZE, coin_sprites)           #coin_sprite = coin.Coin(coin_surf, coin_x_pos, coin_y_pos, tile_size, coin_sprites)  #declare a coin, with arguments image of coin, position, and its group
player_sprites = pygame.sprite.Group()  #initialization for displaying sprite
player_sprite = player.Player(TOTAL_HEARTS, player_sprites)  #when creating a class sprite player, pass sprite group as a group argument
trap_sprites = pygame.sprite.Group()
for x,y in trap_xy_positions:
    trap_sprite = trap.Trap(trap_surf, x, y, TILE_SIZE, trap_sprites)           #trap_sprite = trap.Trap(trap_surf, trap_x_pos, trap_y_pos, tile_size, trap_sprites)
#creating a custom event for the event loop..
#custom_event = pygame.event.custom_type()  #meteor_event can now be checked as custom event in the event loop in gameloop.

# collision detection using hitboxes.
def hitbox_collision(sprite_a, sprite_b):
    box_a = getattr(sprite_a, 'hitbox', sprite_a.rect)
    box_b = getattr(sprite_b, 'hitbox', sprite_b.rect)

    return box_a.colliderect(box_b)

def testlvl():
    screen.blit(background,(0,0)) # draws the background image and resizes it to the screensize 
    col, respawn = draw_map(screen, map)
    return col, respawn
    

while running:
    dt = clock.tick(60) /1000  #current inverse of the frame rate, used to multiply current frame rate => 1. so movement stays consistent

    # poll for events
    for event in pygame.event.get():    # pygame.QUIT event means the user clicked X to close your window
        if event.type == pygame.QUIT:
            running = False
        pause_menu.handle_event(event)      # let the pause menu check for ESC (toggles pause on/off)

    
    screen.blit(background,(0,0)) # draws the background image and resizes it to the screensize 
    col, respawn = testlvl() #draw_map(screen, map)

    #level_sel.draw()

    # ---------- GAME LOGIC: only runs when not paused ----------
    if not pause_menu.is_paused:
        game_timer.update(dt)
        player_sprites.update(dt,col) # update player movement and animation
        player_coin_collisions = pygame.sprite.spritecollide(player_sprite, coin_sprites, True, collided=hitbox_collision)
        player_trap_collisions = pygame.sprite.spritecollide(player_sprite, trap_sprites, False, collided=hitbox_collision)

        if player_trap_collisions and player_sprite.total_hearts>= 0:
            player_sprite.update_health(-1)
            if player_sprite.is_dead():
                player_sprite.kill()
        if player_coin_collisions:
            counter_for_coins.update(+1)
        if game_timer.out_of_time():
            player_sprite.kill()

    #--------------DEBUGGING CODE for coin, trap, player rects and checking for collisions------------#
    for sprite in coin_sprites:
        pygame.draw.rect(screen, "red", sprite.rect, 1)

    for sprite in trap_sprites:
        pygame.draw.rect(screen, "red", sprite.rect, 1)

    # Draw player hitbox (green)
    pygame.draw.rect(screen, "green", player_sprite.hitbox, 1)
    # Draw player's full rectangle in red
    pygame.draw.rect(screen, "red", player_sprite.rect, 2)
    # Rectangle around visible pixels (green)

    # ---------- DRAWING: always runs, so the frozen world stays visible ----------
    player_sprites.draw(screen) # draw player
    coin_sprites.draw(screen)  #draw the coin onto the screen
    trap_sprites.draw(screen)
    player_sprite.display_health(screen)
    pause_menu.draw()  #draws the pause menu if the game is paused
    counter_for_coins.display(screen, TOTAL_COINS)
    game_timer.display(screen)
    pygame.display.update()

pygame.quit()