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

def initialize_map(screen, map, background): # todo set spawn point up here
    collisions = [] # holds the created collisions
    possible_Coin_XY_positions = []     #ERASING PREVIOUS SAVED POSITIONS< SETS NEW ONE BASED ON LEVEL SELECTED
    possible_Trap_XY_positions = []
    respawn = None
    respawn_XY_point = None
    screen.blit(background,(0,0)) # draws the background image and resizes it to the screensize 

    for layer in map.layers: # iterates through every layer on the map to place tiles
        if isinstance(layer, pytmx.TiledTileLayer): # checks if the layer is an object layer
            for y in range(layer.height):
                 for x in range(layer.width):
                    tile_id = layer.data[y][x]
                    if tile_id == 0:
                        possible_Coin_XY_positions.append((x,y))
                        if y > 0:
                            above_tile = layer.data[y-1][x]
                            if above_tile == 0:
                                print("Trap position:", x, y-1)
                                possible_Trap_XY_positions.append((x,y-1))
            for x,y,image in layer.tiles(): # uses the x,y,image data from tmx file to iterate through the tile layer
                position = (x*40, y*40) # multiplies the position of the tile by 40 (tile size) to calculate the position
                screen.blit(image, position) #draws image using blit function and from screen data passed in,

        elif isinstance(layer,pytmx.TiledObjectGroup): # checks if the layer is an object layer
            for object in layer: # for the objects in the object layer
                if layer.name == "respawn":
                    respawn = pygame.Rect(object.x,object.y,object.width,object.height)
                    respawn_XY_point = respawn.midbottom
                    continue
                col = pygame.Rect(object.x, object.y, object.width, object.height) # creates a rectangle object using the object layer from tiled
                #pygame.draw.rect(screen, (255,0,0), col) # draws the rectangle object to test if its there/ for debugging
                collisions.append(col) #appends the created rects to the collisions list

    return collisions, respawn, possible_Coin_XY_positions, possible_Trap_XY_positions, respawn_XY_point # return the list of rects