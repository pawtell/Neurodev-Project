import pygame
from os.path import join
from sprites import coin, enemy, platform, player , trap
from UI.Timer import Timer
from UI.pause_menu import PauseMenu
from UI.coin_counter import CoinCounter
from maps.mapsetup import *
#from UI.lvl_select import lvlSel
from setup import *
def hitbox_collision(sprite_a, sprite_b):
    box_a = getattr(sprite_a, 'hitbox', sprite_a.rect)
    box_b = getattr(sprite_b, 'hitbox', sprite_b.rect)

    return box_a.colliderect(box_b)

def gameplay(dt, col):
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