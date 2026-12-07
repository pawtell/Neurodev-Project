import pygame
import pytmx
from sprites.player import * # importing the player file to get the player collisions
from pytmx.util_pygame import load_pygame

#def colcheck(screen,col):
    # pygame.draw.rect(screen,(255,0,0),col) # draws the rectangle object to test if its there/ for debugging

def load_map(map):
    map = load_pygame(map)
    return map

def draw_map(screen, map, background):
    screen.blit(background, (0, 0))
    for layer in map.layers:
        if isinstance(layer, pytmx.TiledTileLayer):
            for x, y, image in layer.tiles():
                position = (x * 40, y * 40)
                screen.blit(image, position)

def initialize_map(level_map):
    collisions = [] # holds the created collisions
    coin_positions = []
    trap_positions = []
    spawn_point = None

    for layer in level_map.layers:
        if not isinstance(layer, pytmx.TiledObjectGroup):
            continue
        for obj in layer:
            marker = pygame.Rect(obj.x, obj.y, obj.width, obj.height)
            if layer.name == "respawn":
                spawn_point = marker.midbottom
            elif layer.name == "coins":
                coin_positions.append(marker.topleft)
            elif layer.name == "traps":
                trap_positions.append(marker.bottomleft)
            elif layer.name == "collisions":
                collisions.append(marker)

    return collisions, coin_positions, trap_positions, spawn_point
