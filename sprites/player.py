import pygame
from os.path import join

WALK_FRAME_COUNT = 8
IDLE_FRAME_COUNT = 14

class Player(pygame.sprite.Sprite):
    def __init__(self, groups):
        # Initialize the parent Sprite class and add player to the group
        super().__init__(groups)

        # Load each frame into a list
        self.walk_frames = self.load_frames("WALK.png", WALK_FRAME_COUNT)
        self.idle_frames = self.load_frames("IDLE.png", IDLE_FRAME_COUNT)
        
        # Start with the first frame
        self.state = "idle"
        self.image = self.idle_frames[0]
        self.rect = self.image.get_rect(bottomleft=(100,700)) 

        # Smaller collision box: 50% of image width, 80% of image height.
        self.hitbox = pygame.Rect(0, 0, max(1, int(self.rect.width * 0.5)), max(1, int(self.rect.height * 0.8)))
        # Align their bottom centers
        self.hitbox.midbottom = self.rect.midbottom

        # stores players position for precise movement
        self.position = pygame.Vector2(self.rect.topleft)  

        self.direction = pygame.Vector2()
        self.speed = 300

        # keep track of direction the player faces
        self.facing_right = True

        # Animation variables
        self.frame_index = 0
        self.animation_time = 0
        self.walk_animation_speed = 24 # frames per second
        self.idle_animation_speed = 24

    def load_frames(self, filename, frame_count):
        # load the sprite sheet
        sheet = pygame.image.load(join('img', 'player', filename)).convert_alpha()

        # calculate the dimensions of each frame
        frame_width = sheet.get_width() // frame_count
        frame_height = sheet.get_height()

        frames = []

        for i in range(frame_count):
            frame = sheet.subsurface((i * frame_width, 0, frame_width, frame_height)).copy()

            frames.append(frame)

        return frames

    def animate(self, dt):
        # check the current animation state
        if self.direction.x != 0:
            new_state = 'walk'
        else:
            new_state = 'idle'

        # Restart timer when switching animations
        if new_state != self.state:
            self.state = new_state
            self.animation_time = 0
        else:
            self.animation_time += dt

        # Check state and stores animation frames and speed
        if self.state == "walk":
            frames = self.walk_frames
            animation_speed = self.walk_animation_speed
        else:
            frames = self.idle_frames
            animation_speed = self.idle_animation_speed

        # Check which frame it is currently on given time.
        self.frame_index = int(self.animation_time * animation_speed) % len(frames)

        frame = frames[self.frame_index]

        if not self.facing_right:
            frame = pygame.transform.flip(frame, True, False)

        # Keep the bottom center fixed when image dimensions change.
        anchor = self.rect.midbottom
        self.image = frame
        self.rect = self.image.get_rect(midbottom=anchor)

        # Match the float position to the resized rectangle.
        # Preserve any fractional movement for smooth motion.
        self.position.x += self.rect.x - round(self.position.x)
        self.position.y = self.rect.y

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

        self.animate(dt)
        # Make sure that hitbox follows players position
        self.hitbox.midbottom = self.rect.midbottom
