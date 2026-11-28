# Example file showing a basic pygame "game loop"
from maps.mapsetup import *

from logic import gameplay
from setup import *

def resizeimg(image,x,y): #small resize function to use when needed, uses pygame's transform function
    resize = pygame.transform.scale(image,(x, y))
    return resize


######   DECLARE SURFACE IMAGE   ######
trap_surf = pygame.image.load(join('img', 'trap.png')).convert_alpha()
coin_surf = pygame.image.load(join('img', 'coin.png')).convert_alpha()



# collision detection using hitboxes.
def hitbox_collision(sprite_a, sprite_b):
    box_a = getattr(sprite_a, 'hitbox', sprite_a.rect)
    box_b = getattr(sprite_b, 'hitbox', sprite_b.rect)

    return box_a.colliderect(box_b)

def testlvl():
    map = load_map()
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

    # ---------- GAME LOGIC: only runs when not paused ----------
    if not pause_menu.is_paused:
        gameplay(dt,col)

    #--------------DEBUGGING CODE for coin, trap, player rects and checking for collisions------------#
   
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