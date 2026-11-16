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
<<<<<<< Updated upstream
start_time = pygame.time.get_ticks()  #count ms right after pygame is initialized. helper for timers.
screen_width, screen_height = 800, 720
tile_size = 40
screen = pygame.display.set_mode((screen_width, screen_height))
=======
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 720
TILE_SIZE = 40
coins_collected = 0
TOTAL_HEARTS = 3
time_limit = 20 #when we add more levels, we can update the time limit to less or more. 
game_timer = Timer(time_limit)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 
background = pygame.image.load(join('img', 'bg1.png')).convert()
background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
>>>>>>> Stashed changes
pause_menu = PauseMenu(screen)
clock = pygame.time.Clock()
running = True
clock = pygame.time.Clock()  #helper for framerate
bg = pygame.image.load('img/bg1.png') #loads the background image


######   DECLARE SURFACE IMAGE   ######
coin_surf = pygame.image.load(join('img', 'coin.png')).convert_alpha()
trap_surf = pygame.image.load(join('img', 'trap.png')).convert_alpha()


# 20x18 tiles in game   .................. can only go from (x_pos=(0-19), y_pos=(0-17)) if using bottomleft=
coin_x_pos, coin_y_pos = 18, 17
trap_x_pos, trap_y_pos = 17, 17
#####..initializing the sprites..#####
#####............................#####
coin_sprites = pygame.sprite.Group()  #creates a sprite group for coins, so duplicated coin sprites can be declared
coin_sprite = coin.Coin(coin_surf, coin_x_pos, coin_y_pos, tile_size, coin_sprites)  #declare a coin, with arguments image of coin, position, and its group
player_sprites = pygame.sprite.Group()  #initialization for displaying sprite
player_sprite = player.Player(player_sprites)  #when creating a class sprite player, pass sprite group as a group argument
trap_sprites = pygame.sprite.Group()
trap_sprite = trap.Trap(trap_surf, trap_x_pos, trap_y_pos, tile_size, trap_sprites)


# collision detection using hitboxes.
def hitbox_collision(sprite_a, sprite_b):
    box_a = getattr(sprite_a, 'hitbox', sprite_a.rect)
    box_b = getattr(sprite_b, 'hitbox', sprite_b.rect)

while running:
    dt = clock.tick(60) /1000  #current inverse of the frame rate, used to multiply current frame rate => 1. so movement stays consistent
    # poll for events
    for event in pygame.event.get():    # pygame.QUIT event means the user clicked X to close your window
        if event.type == pygame.QUIT:
            running = False
        
        # TODO: freeze timer while paused
        pause_menu.handle_event(event)      # let the pause menu check for ESC (toggles pause on/off)
        #in the event loop we can make events.. 

<<<<<<< Updated upstream
    # draw the background image
    screen.blit(resizeimg(bg,screen_width,screen_height),(0,0)) # draws the background image and resizes it to the screensize 

    #draw map
    mapcol = mapsetup(screen)
    colcheckx(mapcol,player_sprite)

    #####..check collisions..#####
    player_coin_collisions = pygame.sprite.spritecollide(player_sprite, coin_sprites, True, collided=hitbox_collision) # True, to kill the coin sprite
    player_trap_collisions = pygame.sprite.spritecollide(trap_sprite, player_sprites, True, collided=hitbox_collision) # True, to kill player sprite
 
    
    if player_coin_collisions:
        print(player_coin_collisions[0])
    
    player_sprites.update(dt) # update player movement and animation

=======
    screen.blit(background,(0,0)) # draws the background image and resizes it to the screensize 
    col = mapsetup(screen, player_sprite)
    colcheckx(col,player_sprite)
    colchecky(col,player_sprite)


    player_sprites.update(dt) # update player movement and animation

    # ---------- GAME LOGIC: only runs when not paused ----------
    if not pause_menu.is_paused:
        game_timer.update(dt)
        player_coin_collisions = pygame.sprite.spritecollide(player_sprite, coin_sprites, True, collided=hitbox_collision)
        player_trap_collisions = pygame.sprite.spritecollide(player_sprite, trap_sprites, False, collided=hitbox_collision)

        if player_trap_collisions and player_sprite.total_hearts>= 0:
            player_sprite.update_health(-1)
            if player_sprite.is_dead():
                player_sprite.kill()
        if player_coin_collisions:
            coins_collected += 1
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
>>>>>>> Stashed changes
    player_sprites.draw(screen) # draw player
    coin_sprites.draw(screen)  #draw the coin onto the screen
    trap_sprites.draw(screen)

    display_timer(screen, start_time)

    pause_menu.draw()  #draws the pause menu if the game is paused

    pygame.display.update()

    clock.tick(60)  # limits FPS to 60

pygame.quit()