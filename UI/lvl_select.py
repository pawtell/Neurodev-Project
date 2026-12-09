import pygame
from os.path import join
from UI.button import Button
from maps.mapsetup import load_map

class lvlSel:
    def __init__(self, screen, background):
        self.screen = screen # game window to draw on
        self.state = True # state to track if drawn
        self.is_paused = True 
        self.background = background
        self.go_back = False

        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((4, 13, 24, 112))    # Darken the cave so the text is easy to read.

        cx, cy = screen.get_rect().center
        font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 56)
        self.title = font.render("Select Level", False, (255, 244, 215))
        self.title_rect = self.title.get_rect(center=(cx, cy - 60))
        self.testlvl_button = Button("Test Level", (cx, cy + 60))
        self.boxlvl_button = Button("Box Level", (cx, cy + 125))
        self.back_button = Button("Back", (cx, cy + 190))


 

    def handle_event(self, event):
        if self.back_button.is_clicked(event) and self.state == True:
            self.go_back = True
            return None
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
            self.screen.blit(self.background, (0, 0))
            self.screen.blit(self.overlay, (0, 0))
            self.screen.blit(self.title, self.title_rect)
            self.testlvl_button.draw(self.screen)
            self.boxlvl_button.draw(self.screen)
            self.back_button.draw(self.screen)