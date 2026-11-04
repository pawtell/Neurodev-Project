# Example file showing a basic pygame "game loop"
import pygame
from os.path import join
from sprites import coin, enemy, platform, player 
from UI.Timer import display_timer
from UI.pause_menu import PauseMenu
from pytmx.util_pygame import load_pygame

def resizeimg(image,x,y): #small resize function to use when needed, uses pygame's transform function
    resize = pygame.transform.scale(image,(x, y))
    return resize

# pygame setup
pygame.init()
start_time = pygame.time.get_ticks()  #count ms right after pygame is initialized. helper for timers.
screen_width, screen_height = 800, 720
screen = pygame.display.set_mode((screen_width, screen_height))
pause_menu = PauseMenu(screen)
clock = pygame.time.Clock()
running = True
clock = pygame.time.Clock()  #helper for framerate
bg = pygame.image.load('img/bg1.png') #loads the background image


######   DECLARE SURFACE IMAGE   ######
coin_surf = pygame.image.load(join('img', 'coin.png')).convert_alpha()

### MAP SETUP###
#def setup(self):
map = load_pygame(join('maps', 'testmap40.tmx')) # loads the map and sets it to the map variable


    


#####..initializing the sprites..#####
#####............................#####
coin_sprites = pygame.sprite.Group()  #creates a sprite group for coins, so duplicated coin sprites can be declared
coin_sprite = coin.Coin(coin_surf, (screen_width/2,screen_height-80), coin_sprites)  #declare a coin, with arguments image of coin, position, and its group
player_sprites = pygame.sprite.Group()  #initialization for displaying sprite
player_sprite = player.Player(player_sprites)  #when creating a class sprite player, pass sprite group as a group argument

#creating a custom event for the event loop..
#custom_event = pygame.event.custom_type()  #meteor_event can now be checked as custom event in the event loop in gameloop.



while running:
    dt = clock.tick(60) /1000  #current inverse of the frame rate, used to multiply current frame rate => 1. so movement stays consistent
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # TODO: freeze timer while paused
        pause_menu.handle_event(event)      # let the pause menu check for ESC (toggles pause on/off)
        #in the event loop we can make events.. 

    # draw the background image
    screen.blit(resizeimg(bg,screen_width,screen_height),(0,0)) # draws the background image and resizes it to the screensize 

        #####..check collisions..#####
    collision_sprites = pygame.sprite.spritecollide(player_sprite, coin_sprites, True)  #True, to kill the coin sprite
    if collision_sprites:
        print(collision_sprites[0])

    # RENDER YOUR GAME HERE
    
    player_sprites.update(dt) # update player movement and animation
    player_sprites.draw(screen) # draw player
    
    coin_sprites.draw(screen)  #draw the coin onto the screen
    #player_sprites.update()  # update the sprites, stars, player, etc. here in this one statement, could pass dt as arg

    display_timer(screen, start_time)

    pause_menu.draw()  #draws the pause menu if the game is paused

    # flip() the display to put your work on screen
    pygame.display.update()

    clock.tick(60)  # limits FPS to 60

pygame.quit()