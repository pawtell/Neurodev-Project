import pygame
from os.path import join


class Player(pygame.sprite.Sprite):
    def __init__(self, groups):
        # Initialize the parent Sprite class and add player to the group
        super().__init__(groups)

        # Load the sprite sheet from the img folder containing 8 walking frames
        sheet = pygame.image.load(join('img', 'player', 'WALK.png')).convert_alpha()

        # Get the size of each individual frame
        frame_width = sheet.get_width() // 8 # 8
        frame_height = sheet.get_height()

        # store all walking frames in a list
        self.walk_frames = []

        for i in range(8):
            # Extract one frame from the sprit sheet
            frame = sheet.subsurface((i * frame_width, 0, frame_width, frame_height)).copy()

            self.walk_frames.append(frame)

        # Start with the first frame
        self.image = self.walk_frames[0]
        self.rect = self.image.get_rect(bottomleft=(100,700)) 

        # stores players position for precise movement
        self.position = pygame.Vector2(self.rect.topleft)  

        self.direction = pygame.Vector2()
        self.speed = 300

        # keep track of direction the player faces
        self.facing_right = True

        # Animation variables
        self.frame_index = 0
        self.animation_time = 0
        self.animation_speed = 10 # frames per second

    def update(self, dt):
        # check which keys are pressed
        keys = pygame.key.get_pressed()

        # A moves left(-1), and D moves right(+1)
        self.direction.x = (int(keys[pygame.K_d]) - int(keys[pygame.K_a]))

        # Move player using delta time
        self.position.x += self.direction.x * self.speed * dt

        # Keep player inside the 800-pixel-wide screen
        self.position.x = max(
            0, min(self.position.x, 800 - self.rect.width)
        )

        # Update rectangle position
        self.rect.x = round(self.position.x)

        # Determine which direction the player faces
        if self.direction.x < 0:
            self.facing_right = False
        elif self.direction.x > 0:
            self.facing_right = True

        # Play walking animation only when moving
        if self.direction.x != 0:
            self.animation_time += dt

            # Select the current walking frame
            self.frame_index = int(
                self.animation_time * self.animation_speed
            ) % len(self.walk_frames)

        else:
            # Reset to first frame when standing still
            self.frame_index = 0
            self.animation_time = 0

        # Get the current animation frame
        self.image = self.walk_frames[self.frame_index]

        # Flip the image when facing left
        if not self.facing_right:
            self.image = pygame.transform.flip(
                self.image, True, False
            )

