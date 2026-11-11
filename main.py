# Example file showing a basic pygame "game loop"
import pygame
from os.path import join
from sprites import coin, enemy, platform, player , trap
from UI.Timer import display_timer
from UI.pause_menu import PauseMenu
from maps.tiles import *

def resizeimg(image,x,y): #small resize function to use when needed, uses pygame's transform function
    resize = pygame.transform.scale(image,(x, y))
    return resize


# pygame setup
pygame.init()
#start_time = pygame.time.get_ticks()  #count ms right after pygame is initialized. helper for timers.
elapsed_time = 0  # track elapsed time for the timer
screen_width, screen_height = 800, 720
tile_size = 40
screen = pygame.display.set_mode((screen_width, screen_height))
bg = pygame.image.load(join('img', 'bg1.png')).convert()
bg = pygame.transform.scale(bg, (screen_width, screen_height))
pause_menu = PauseMenu(screen)
clock = pygame.time.Clock()
running = True
clock = pygame.time.Clock()  #helper for framerate


######   DECLARE SURFACE IMAGE   ######
coin_surf = pygame.image.load(join('img', 'coin.png')).convert_alpha()
trap_surf = pygame.image.load(join('img', 'trap.png')).convert_alpha()


# 40x40 tiles in game   .................. can only go from (x_pos=(0-19), y_pos=(0-17)) if using bottomleft=
coin_xy_positions = [(1,14), (6,16), (13,14), (14,4)]
trap_xy_positions = [(1,16), (13,16), (12,5), (9, 2)]
#####..initializing the sprites..#####
#####............................#####
coin_sprites = pygame.sprite.Group()  #creates a sprite group for coins, so duplicated coin sprites can be declared
for x,y in coin_xy_positions:
    coin_sprite = coin.Coin(coin_surf, x, y, tile_size, coin_sprites)           #coin_sprite = coin.Coin(coin_surf, coin_x_pos, coin_y_pos, tile_size, coin_sprites)  #declare a coin, with arguments image of coin, position, and its group
player_sprites = pygame.sprite.Group()  #initialization for displaying sprite
player_sprite = player.Player(player_sprites)  #when creating a class sprite player, pass sprite group as a group argument
trap_sprites = pygame.sprite.Group()
for x,y in trap_xy_positions:
    trap_sprite = trap.Trap(trap_surf, x, y, tile_size, trap_sprites)           #trap_sprite = trap.Trap(trap_surf, trap_x_pos, trap_y_pos, tile_size, trap_sprites)
#creating a custom event for the event loop..
#custom_event = pygame.event.custom_type()  #meteor_event can now be checked as custom event in the event loop in gameloop.

# collision detection using hitboxes.
def hitbox_collision(sprite_a, sprite_b):
    box_a = getattr(sprite_a, 'hitbox', sprite_a.rect)
    box_b = getattr(sprite_b, 'hitbox', sprite_b.rect)

    return box_a.colliderect(box_b)



while running:
    dt = clock.tick(60) /1000  #current inverse of the frame rate, used to multiply current frame rate => 1. so movement stays consistent
    
    # poll for events
    for event in pygame.event.get():    # pygame.QUIT event means the user clicked X to close your window
        if event.type == pygame.QUIT:
            running = False
        
        # TODO: freeze timer while paused
        pause_menu.handle_event(event)      # let the pause menu check for ESC (toggles pause on/off)
        #in the event loop we can make events.. 

    # draw the background image
    screen.blit(bg,(0,0)) # draws the background image and resizes it to the screensize 
    player_sprites.update(dt) # update player movement and animation
    #draw map
    col = mapsetup(screen, player_sprite)
    #colcheckx(col, player_sprite)


    # ---------- GAME LOGIC: only runs when not paused ----------
    if not pause_menu.is_paused:
        #####..check collisions..#####
        player_coin_collisions = pygame.sprite.spritecollide(player_sprite, coin_sprites, True, collided=hitbox_collision)
        player_trap_collisions = pygame.sprite.spritecollide(player_sprite, trap_sprites, False, collided=hitbox_collision)
        # for coin in coin_sprites:
        #     collision = player_sprite.hitbox.colliderect(coin.rect)

        #     print("PLAYER HITBOX:", player_sprite.hitbox)
        #     print("COIN RECT:", coin.rect)
        #     print("COLLISION:", collision)

        #     if collision:
        #         coin.kill()
        if player_trap_collisions:
                player_sprite.kill()
        # for coin in player_coin_collisions:
        #     print(player_coin_collisions)
        #     coin_sprite.kill()

        # Draw actual sprite rectangles (red)
    for sprite in coin_sprites:
        pygame.draw.rect(screen, "red", sprite.rect, 1)

    for sprite in trap_sprites:
        pygame.draw.rect(screen, "red", sprite.rect, 1)

    # Draw player hitbox (green)
    pygame.draw.rect(screen, "green", player_sprite.hitbox, 1)
    # Draw player's full rectangle in red
    pygame.draw.rect(screen, "red", player_sprite.rect, 2)
    # Rectangle around visible pixels (green)

    elapsed_time += dt # add the time elapsed since the last frame in milliseconds

    # ---------- DRAWING: always runs, so the frozen world stays visible ----------

    player_sprites.draw(screen) # draw player
    coin_sprites.draw(screen)  #draw the coin onto the screen
    trap_sprites.draw(screen)

    display_timer(screen, elapsed_time)

    pause_menu.draw()  #draws the pause menu if the game is paused

    pygame.display.update()

    clock.tick(60)  # limits FPS to 60

pygame.quit()