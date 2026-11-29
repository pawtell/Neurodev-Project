import pygame
import pytmx
from sprites.player import * # importing the player file to get the player collisions
from pytmx.util_pygame import load_pygame

#def colcheck(screen,col):
    # pygame.draw.rect(screen,(255,0,0),col) # draws the rectangle object to test if its there/ for debugging

def draw_background(screen):
    background = pygame.image.load(join('img', 'bg1.png')).convert()
    background = pygame.transform.scale(background, (800, 720))
    screen.blit(background,(0,0)) # draws the background image and resizes it to the screensize 

def load_map(map):
    map = load_pygame(map)
    return map

def draw_map(screen, map): # todo set spawn point up here
    collisions = [] # holds the created collisions
    respawn = None
    draw_background(screen)
    for layer in map.layers: # iterates through every layer on the map to place tiles
        if isinstance(layer, pytmx.TiledTileLayer): # checks if the layer is an object layer
            for x,y,image in layer.tiles(): # uses the x,y,image data from tmx file to iterate through the tile layer
                    position = (x*40, y*40) # multiplies the position of the tile by 40 (tile size) to calculate the position
                    screen.blit(image, position) #draws image using blit function and from screen data passed in,
        elif isinstance(layer,pytmx.TiledObjectGroup): # checks if the layer is an object layer
            for object in layer: # for the objects in the object layer
                if layer.name == "respawn":
                    respawn = pygame.Rect(object.x,object.y,object.width,object.height)
                    pygame.draw.rect(screen, (0,255,0), respawn)
                    print(respawn.midbottom[0],respawn.midbottom[1])
                    continue
                col = pygame.Rect(object.x, object.y, object.width, object.height) # creates a rectangle object using the object layer from tiled
                #pygame.draw.rect(screen, (255,0,0), col) # draws the rectangle object to test if its there/ for debugging
                collisions.append(col) #appends the created rects to the collisions list

    return collisions, respawn # return the list of rects




            
    

    


    

       