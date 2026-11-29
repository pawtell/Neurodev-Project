import pygame
from os.path import join
from UI.coin_counter import CoinCounter
from UI.Timer import Timer
from maps.lvldata import coin_xy_positions, trap_xy_positions
from sprites import coin, player, trap
from UI.pause_menu import PauseMenu
from UI.lvl_select import lvlSel

pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 720
TILE_SIZE = 40
TOTAL_COINS = 4
TOTAL_HEARTS = 3
time_limit = 20 #when we add more levels, we can update the time limit to less or more. 
game_timer = Timer(time_limit)
counter_for_coins = CoinCounter(coins_collected=0)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pause_menu = PauseMenu(screen)
lvl_select = lvlSel(screen)
running = True
clock = pygame.time.Clock()  #helper for framerate
background = pygame.image.load(join('img', 'bg1.png')).convert()
background = pygame.transform.scale(background, (800, 720))
screen.blit(background,(0,0)) # draws the background image and resizes it to the screensize 

trap_surf = pygame.image.load(join('img', 'trap.png')).convert_alpha()
coin_surf = pygame.image.load(join('img', 'coin.png')).convert_alpha()

coin_sprites = pygame.sprite.Group()  #creates a sprite group for coins, so duplicated coin sprites can be declared
for x,y in coin_xy_positions:
    coin_sprite = coin.Coin(coin_surf, x, y, TILE_SIZE, coin_sprites)           #coin_sprite = coin.Coin(coin_surf, coin_x_pos, coin_y_pos, tile_size, coin_sprites)  #declare a coin, with arguments image of coin, position, and its group
player_sprites = pygame.sprite.Group()  #initialization for displaying sprite
player_sprite = player.Player(TOTAL_HEARTS, player_sprites)  #when creating a class sprite player, pass sprite group as a group argument
trap_sprites = pygame.sprite.Group()
for x,y in trap_xy_positions:
    trap_sprite = trap.Trap(trap_surf, x, y, TILE_SIZE, trap_sprites)           #trap_sprite = trap.Trap(trap_surf, trap_x_pos, trap_y_pos, tile_size, trap_sprites)
#creating a custom event for the event loop..