import pygame
import pytmx
from sprites.player import Player # importing the player file to get the player collisions
from pytmx.util_pygame import load_pygame


def mapsetup(screen): # todo set spawn point up here
    collisions = [] # holds the created collisions
    map = load_pygame("maps/testmap40.tmx")# loads the map and sets it to the map variable'
    for layer in map.layers: # iterates through every layer on the map to place tiles
        if isinstance(layer,pytmx.TiledTileLayer): # checks if the layer is from tile layer
            for x,y,image in layer.tiles(): # uses the x,y,image data from tmx file to iterate through the tile layer
                    position = (x*40,y*40) # multiplies the position of the tile by 40 (tile size) to calculate the position
                    screen.blit(image,position) #draws image using blit function and from screen data passed in,
        elif isinstance(layer,pytmx.TiledObjectGroup): # checks if the layer is an object layer
             for object in layer: # for the objects in the object layer
                  col = pygame.Rect(object.x,object.y,object.width,object.height) # creates a rectangle object using the object layer from tiled
                  #pygame.draw.rect(screen,(255,0,0),col) # draws the rectangle object to test if its there/ for debugging
                  collisions.append(col) #appends the created rects to the collisions list

    return collisions # return the list of rects
     
def colcheckx(collisions,player):
    for obj in collisions:
<<<<<<< Updated upstream
         if obj.colliderect(player.hitbox):
              print("collision!")
              print(player.hitbox.right, " and " ,player.hitbox.midbottom, " and ", obj.left)
              if player.direction.x > 0: #moving right
                  player.hitbox.right = obj.left
                  player.position.x = player.hitbox.centerx
                  player.rect.centerx = player.hitbox.centerx
                  #pass
              if player.direction.x < 0: #moving left
                   player.hitbox.x = obj.right
                   player.position.x = player.hitbox.centerx
                   player.rect.centerx = player.hitbox.centerx
                   #pass
            
         
=======
         if player.hitbox.colliderect(obj):
              #print("collision!")
              #print(player.hitbox.right, " and " ,player.hitbox.midbottom, " and ", obj.left)
              if player.direction.x > 0: #checks if the player was heading right
                  player.rect.right = obj.left #sets the player hitboxes right edge to be equal to the object rect left edge
                  player.position.x = player.hitbox.midbottom[0]#ayers position on the x scale to be equal to the player's hitbox /2 (the middle)

              if player.direction.x < 0: #moving left same code applies just for moving to the left
                   player.hitbox.x = obj.right
                   player.position.x = player.hitbox.midbottom[0]
                   

def colchecky(collisions,player): #poop
     for obj in collisions:
          if obj.colliderect(player.hitbox):
               if player.velocity_y < 0: #jump
                    player.velocity_y = 0
                    player.hitbox.top =obj.bottom
                    player.position.y = player.hitbox.midbottom[1]
                   
>>>>>>> Stashed changes

               if player.velocity_y > 0: # not jumping ground collisions
                    #player.velocity_y=0
                    #player.hitbox.bottom = obj.top
                    player.position.y = player.hitbox.midbottom[1]
                    pass