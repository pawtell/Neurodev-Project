import pygame
from UI.button import Button
from maps.mapsetup import load_map, draw_map
from setup import *

class lvlSel:
    def __init__(self,screen):
        self.screen = screen # game window to draw on
        self.state = True # state to track if drawn
        self.is_paused = True 

        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 255))    # draw totally black screen

        cx, cy = screen.get_rect().center
        self.testlvl_button = Button("test lvl", (cx, cy +60))
        self.boxlvl_button = Button("box level", (cx, cy +125))


    def handle_event(self, event):
        if self.testlvl_button.is_clicked(event) and self.state == True:
            lvl_map = load_map("maps/testmap40.tmx")

        elif self.boxlvl_button.is_clicked(event) and self.state == True: 
            lvl_map = load_map("maps/map_box.tmx")
            
        else:
            return None

        
        self.is_paused = False
        self.state = not self.state
        return lvl_map
           

       
            
    def draw(self, screen):
        if self.is_paused and self.state:
            print("drawing screen")
            self.screen.blit(self.overlay)
            self.testlvl_button.draw(self.screen)
            self.boxlvl_button.draw(self.screen)
