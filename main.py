# Example file showing a basic pygame "game loop"
import pygame
from os.path import join
from sprites import coin, enemy, platform, player 
from UI.timer import display_timer

def resizeimg(image,x,y): #small resize function to use when needed, uses pygame's transform function
    resize = pygame.transform.scale(image,(x, y))
    return resize

# pygame setup
pygame.init()
start_time = pygame.time.get_ticks()
screen = pygame.display.set_mode((800, 720))
clock = pygame.time.Clock()
running = True
clock = pygame.time.Clock()  #helper for framerate
bg = pygame.image.load('img/bg1.png') #loads the background image


#####..initializing the sprites..#####
#####............................#####
all_sprites = pygame.sprite.Group()  #initialization for displaying sprite
player.player = player.Player(all_sprites)  #when creating a class sprite player, pass sprite group as a group argument


#creating a custom event for the event loop..
#custom_event = pygame.event.custom_type()  #meteor_event can now be checked as custom event in the event loop in gameloop.



while running:
    dt = clock.tick(60) /1000  #current inverse of the frame rate, used to multiply current frame rate => 1. so movement stays consistent
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        #in the event loop we can make events.. 

    # draw the background image
    screen.blit(resizeimg(bg,800,720),(0,0)) # draws the background image and resizes it to the screensize 

        #####..check collisions..#####
    # collision_sprites = pygame.sprite.spritecollide(player, someother_sprite, True)
    # if collision_sprites:
    #     print(collision_sprites[0])

    # RENDER YOUR GAME HERE
    all_sprites.update(dt)  # update the sprites, stars, player, etc. here in this one statement.

    display_timer(screen, start_time)

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()