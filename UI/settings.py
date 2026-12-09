import pygame
import game_settings
from os.path import join
from UI.button import Button
from UI.card import Card

# Settings screen: difficulty (Easy/Normal/Hard) and music volume
# (Off/Low/Med/High). The same class is used in two places:
#   MenuManager shows it from the main menu, over the cave background.
#   PauseMenu shows it over the frozen level by passing None as the
#   background, so a card is drawn behind it instead.
# Both copies read and change the shared values in game_settings.py.
class MainSettings:
    def __init__(self, screen, background):
        self.screen = screen
        self.background = background

        # Darken the cave so the title and buttons are easy to read.
        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((4, 13, 24, 112))

        # Render the title once, in the same Silkscreen font as the HUD.
        self.font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 56)
        self.text_surface = self.font.render("Settings", False, (255, 244, 215))

        # There is no layout manager, though I should have used one...
        # All positions are relative offsets from the screen center
        # (cx, cy) = (400, 360).
        # Rows from top to bottom (y):
        #   140 title, 230 "Difficulty", 285 difficulty buttons,
        #   340 hearts preview, 410 "Music", 465 music buttons,
        #   510 and 532 orange hints, 590 Back.
        cx, cy = screen.get_rect().center
        self.cx = cx
        self.text_rect = self.text_surface.get_rect(center=(cx, cy - 220))

        # Only drawn when opened from the pause menu (see draw), so the
        # text stays readable over the busy level behind it.
        card_rect = pygame.Rect(0, 0, 620, 560)
        card_rect.center = (cx, cy)
        self.card = Card(card_rect)

        # Difficulty section: a label, three buttons and a preview.
        label_font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 28)
        self.difficulty_label = label_font.render("Difficulty", False, (255, 244, 215))
        self.difficulty_label_rect = self.difficulty_label.get_rect(center=(cx, cy - 130))
        self.easy_button = Button("Easy", (cx - 170, cy - 75), (150, 50))
        self.normal_button = Button("Normal", (cx, cy - 75), (150, 50))
        self.hard_button = Button("Hard", (cx + 170, cy - 75), (150, 50))

        # A clicked difficulty waits here until Back is pressed, because
        # changing it during a level restarts the level. None means
        # nothing has been clicked since this screen was last closed.
        self.picked = None

        # Same image and names Player uses, so the preview hearts look
        # exactly like the hearts in the HUD.
        self.heart_surf = pygame.image.load(join('img', 'heart.png')).convert_alpha()
        self.heart_rect = self.heart_surf.get_rect()
        self.hint_font = pygame.font.Font(join('fonts', 'Silkscreen-Regular.ttf'), 18)
        self.preview_y = cy - 20

        # Paused only: a two-line warning that Back will restart the
        # level. Rendered once here; draw decides when to show it.
        self.apply_hint = self.hint_font.render("Press Back to apply", False, (255, 200, 120))
        self.apply_hint_rect = self.apply_hint.get_rect(center=(cx, cy + 150))
        self.restart_hint = self.hint_font.render("The level will restart", False, (255, 200, 120))
        self.restart_hint_rect = self.restart_hint.get_rect(center=(cx, cy + 172))

        # Music section: four volume buttons spaced like the difficulty
        # buttons. "Off" doubles as mute.
        self.music_label = label_font.render("Music", False, (255, 244, 215))
        self.music_label_rect = self.music_label.get_rect(center=(cx, cy + 50))
        self.off_button = Button("Off", (cx - 195, cy + 105), (120, 50))
        self.low_button = Button("Low", (cx - 65, cy + 105), (120, 50))
        self.med_button = Button("Med", (cx + 65, cy + 105), (120, 50))
        self.high_button = Button("High", (cx + 195, cy + 105), (120, 50))

        # Back returns to whichever screen opened settings (main menu or
        # pause menu) and applies the picked difficulty on the way out.
        self.back_button = Button("Back", (cx, cy + 230))

    # Called for every event while this screen is showing, by
    # MenuManager (main menu) or PauseMenu (paused level).
    # Returns "back" when Back is clicked, otherwise None.
    def handle_event(self, event):
        if self.back_button.is_clicked(event):
            # Clear the pick after applying it, so the other copy of
            # this screen never shows an old choice.
            if self.picked is not None:
                game_settings.difficulty = self.picked
                self.picked = None
            return "back"
        elif self.easy_button.is_clicked(event):
            self.picked = "Easy"
        elif self.normal_button.is_clicked(event):
            self.picked = "Normal"
        elif self.hard_button.is_clicked(event):
            self.picked = "Hard"
        elif self.off_button.is_clicked(event):
            self.set_music("Off")
        elif self.low_button.is_clicked(event):
            self.set_music("Low")
        elif self.med_button.is_clicked(event):
            self.set_music("Med")
        elif self.high_button.is_clicked(event):
            self.set_music("High")
        return None
    
    # Draws the hearts and a time hint for one difficulty, centered
    # under the difficulty buttons. The hint only says "+ time" or
    # "- time" on purpose: players should not see the exact seconds
    # in EXTRA_TIME.
    def draw_preview(self, choice):
        hearts = game_settings.HEARTS[choice]
        extra = game_settings.EXTRA_TIME[choice]
        if extra > 0:
            time_text = "+ time"
        elif extra < 0:
            time_text = "- time"
        else:
            time_text = "same time"
        time_surface = self.hint_font.render(time_text, False, (255, 244, 215))

        # Center the hearts and text as one group. Each heart gets a
        # 30px slot, the same spacing as Player.display_health, then a
        # 10px gap before the text.
        total_width = hearts * 30 + 10 + time_surface.get_width()
        left = self.cx - total_width // 2
        for i in range(0, hearts):
            # +15 centers the heart in its slot. +12 is half the 24px
            # heart, which lines the hearts up with the text.
            self.heart_rect.midbottom = (left + 15 + i * 30, self.preview_y + 12)
            self.screen.blit(self.heart_surf, self.heart_rect)
        time_rect = time_surface.get_rect(midleft=(left + hearts * 30 + 10, self.preview_y))
        self.screen.blit(time_surface, time_rect)

    # Music applies the moment it is clicked, unlike difficulty: it
    # restarts nothing, and the player can hear the change right away.
    def set_music(self, level):
        game_settings.music = level
        pygame.mixer.music.set_volume(game_settings.MUSIC_VOLUME[level])

    # Draws the settings screen. Later blits cover earlier ones, so the
    # background (or card) goes first and the buttons go on top.
    def draw(self):
        # The pause menu passes None for background: the frozen level
        # shows through, with a card behind the text, not the cave.
        if self.background is not None:
            self.screen.blit(self.background, (0, 0))
            self.screen.blit(self.overlay, (0, 0))
        else:
            self.card.draw(self.screen)
        self.screen.blit(self.text_surface, self.text_rect)

        # Difficulty buttons. The cream outline goes around the picked
        # difficulty if there is one, otherwise the one in use.
        self.screen.blit(self.difficulty_label, self.difficulty_label_rect)
        self.easy_button.draw(self.screen)
        self.normal_button.draw(self.screen)
        self.hard_button.draw(self.screen)

        choice = game_settings.difficulty
        if self.picked is not None:
            choice = self.picked
        if choice == "Easy":
            selected = self.easy_button
        elif choice == "Normal":
            selected = self.normal_button
        else:
            selected = self.hard_button

        # inflate(10, 10) grows the rect 5px on every side, so the
        # outline sits just outside and the hover color still shows.
        outline = selected.rect.inflate(10, 10)
        pygame.draw.rect(self.screen, (255, 244, 215), outline, 3, border_radius=10)
        self.draw_preview(choice)

        # Music buttons, outlined the same way. There is no "picked"
        # step here, because music applies as soon as it is clicked.
        self.screen.blit(self.music_label, self.music_label_rect)
        self.off_button.draw(self.screen)
        self.low_button.draw(self.screen)
        self.med_button.draw(self.screen)
        self.high_button.draw(self.screen)

        if game_settings.music == "Off":
            selected = self.off_button
        elif game_settings.music == "Low":
            selected = self.low_button
        elif game_settings.music == "Med":
            selected = self.med_button
        else:
            selected = self.high_button

        outline = selected.rect.inflate(10, 10)
        pygame.draw.rect(self.screen, (255, 244, 215), outline, 3, border_radius=10)

        # Warn only when paused and the pick differs from the difficulty
        # in use; clicking the current difficulty again changes nothing.
        if self.background is None and self.picked is not None and self.picked != game_settings.difficulty:
            self.screen.blit(self.apply_hint, self.apply_hint_rect)
            self.screen.blit(self.restart_hint, self.restart_hint_rect)

        self.back_button.draw(self.screen)