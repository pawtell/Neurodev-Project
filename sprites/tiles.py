import pygame
import pytmx
from pytmx.util_pygame import load_pygame

def mapsetup(screen):
    map = load_pygame("maps/testmap40.tmx")# loads the map and sets it to the map variable'
    for layer in map.layers: # iterates through every layer on the map to place tiles
        if isinstance(layer,pytmx.TiledTileLayer): # checks if the layer is an object layer
            for x,y,image in layer.tiles(): # uses the x,y,image data from tmx file to iterate through the tile layer
                    position = (x*40,y*40) # multiplies the position of the tile by 40 (tile size) to calculate the position
                    screen.blit(image,position) #draws image using blit function and from screen data passed in,
        elif isinstance(layer,pytmx.TiledObjectGroup): # checks if the layer is an object layer
             for object in layer: # for the objects in the object layer
                  collisions = pygame.Rect(object.x,object.y,object.width,object.height) # creates a rectangle object using the object layer from tiled
                  #pygame.draw.rect(screen,(255,0,0),collisions) # draws the rectangle object to test if its there/ for debugging

                

    
    
       