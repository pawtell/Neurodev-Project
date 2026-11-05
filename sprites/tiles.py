import pygame
from pytmx.util_pygame import load_pygame

def mapsetup(screen):
    col = row = lID = 0 # variable initiation for column rown and layer ID
    x = y = 0 # setting up position variables for later in for loop to iterate 

    map = load_pygame("maps/testmap40.tmx")# loads the map and sets it to the map variable

    image = map.get_tile_image(col, row, lID) # sets the tile image from the (column, row, and layer id) from tiled data
    position = (15 * 40,17 * 40) #sets the position for where the tile is being placed, it has to be multiplied by the tile size to ensure being placed consistently and equally on a 'grid'

    for layer in map.layers:
        for x,y,image in layer.tiles():
                screen.blit(image,position) #draws image using blit function and from screen data passed in,

                

    
    
       