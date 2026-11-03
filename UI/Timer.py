# Example file showing a basic pygame "game loop"
import pygame
from os.path import join

# pygame setup
pygame.init()
screen = pygame.display.set_mode((800, 800))
clock = pygame.time.Clock()
running = True
clock = pygame.time.Clock()  #helper for framerate


#####..initializing the sprites..#####
#####............................#####
#all_sprites = pygame.sprite.Group()  #initialization for displaying sprite
#player = player.Player(all_sprites)  #when creating a class sprite player, pass sprite group as a group argument


#creating a custom event for the event loop..
#custom_event = pygame.event.custom_type()  #meteor_event can now be checked as custom event in the event loop in gameloop.


def display_timer():
    start_time = pygame.time.get_ticks()
    print(start_time)




while running:
    dt = clock.tick(60) /1000  #current inverse of the frame rate, used to multiply current frame rate => 1. so movement stays consistent
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        #in the event loop we can make events.. 

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("white")

        #####..check collisions..#####
    # collision_sprites = pygame.sprite.spritecollide(player, someother_sprite, True)
    # if collision_sprites:
    #     print(collision_sprites[0])

    # RENDER YOUR GAME HERE
    #all_sprites.update(dt)  # update the sprites, stars, player, etc. here in this one statement.

    display_timer()

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()