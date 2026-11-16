import pygame
from os.path import join

# Sprite sheet frame counts
WALK_FRAME_COUNT = 8
IDLE_FRAME_COUNT = 14
JUMP_FRAME_COUNT = 3
JUMP_TRANSITION_FRAME_COUNT = 3
FALL_FRAME_COUNT = 3


class Player(pygame.sprite.Sprite):
    def __init__(self, groups):
        # Initialize the parent Sprite class and add player to the group
        super().__init__(groups)

        # Load each frame into a list
        self.walk_frames = self.load_frames("WALK.png", WALK_FRAME_COUNT)
        self.idle_frames = self.load_frames("IDLE.png", IDLE_FRAME_COUNT)
        self.jump_frames = self.load_frames("JUMP-START.png", JUMP_FRAME_COUNT)
        self.jump_transition_frames = self.load_frames("JUMP-TRANSITION.png", JUMP_TRANSITION_FRAME_COUNT)
        self.fall_frames = self.load_frames("JUMP-FALL.png", FALL_FRAME_COUNT)
        
        # Start with the first frame
        self.state = "idle"
        self.image = self.idle_frames[0]
<<<<<<< Updated upstream
        self.rect = self.image.get_rect(bottomleft=(740,700)) 
=======
        self.rect = self.image.get_rect(midbottom=(400+20,17*40+10)) 

        # Used to see dimensions of player
        # print("Visible character bounds:", self.image.get_bounding_rect())
>>>>>>> Stashed changes

        # Smaller collision box: 50% of image width, 80% of image height.
        self.hitbox = pygame.Rect(0, 0, max(1, int(self.rect.width * 0.5)), max(1, int(self.rect.height * 0.8))) # creates the collision for the player sprite
        # Align their bottom centers
        self.hitbox.midbottom = self.rect.midbottom

        # stores players position for precise movement
        self.position = pygame.Vector2(self.rect.midbottom)  

        # Hortizontal movement
        self.direction = pygame.Vector2()
        self.speed = 300    
        self.facing_right = True

        # Jumping physics
        self.velocity_y = 0
        self.gravity = 1500
        self.jump_strength = -450

        # Temporary floor invinsible 
        self.ground_y = 640

        # Check if player is on ground
        self.on_ground = True


        # Animation variables
        self.frame_index = 0
        self.animation_time = 0
        self.walk_animation_speed = 24 # frames per second
        self.idle_animation_speed = 24
        self.jump_animation_speed = 24
        self.jump_transition_animation_speed = 24
        self.fall_animation_speed = 24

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
        if self.on_ground:
            if self.direction.x != 0:
                new_state = 'walk'
            else:
                new_state = 'idle'

        # let jump transitiion finish before switching to fall state
        elif self.state == "jump_transition":
            duration = (len(self.jump_transition_frames) / self.jump_transition_animation_speed)

            if self.animation_time >= duration:
                new_state = "fall"
            else: 
                new_state = "jump_transition"

        elif self.velocity_y < 0:
            new_state = "jump"

        elif self.state == "jump":
            new_state = "jump_transition"

        else:
            new_state = "fall"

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

        
        elif self.state == "idle":
            frames = self.idle_frames
            animation_speed = self.idle_animation_speed

        elif self.state == "jump":
            frames = self.jump_frames
            animation_speed = self.jump_animation_speed

        elif self.state == "jump_transition":
            frames = self.jump_transition_frames
            animation_speed = self.jump_transition_animation_speed

        elif self.state == "fall":
            frames = self.fall_frames
            animation_speed = self.fall_animation_speed

        if self.state == "jump_transition":
            # play transition only once
            self.frame_index = min(int(self.animation_time * animation_speed), len(frames) - 1)
        else:
            # Check which frame it is currently on given time.
            self.frame_index = int(self.animation_time * animation_speed) % len(frames)

        frame = frames[self.frame_index]

        if not self.facing_right:
            frame = pygame.transform.flip(frame, True, False)

        # Keep the bottom center fixed when image dimensions change.
        # anchor = self.rect.midbottom
        self.image = frame
        self.rect = self.image.get_rect(midbottom=(round(self.position.x), round(self.position.y)))

    def update(self, dt):
        # check which keys are pressed
        keys = pygame.key.get_pressed()

        # A moves left(-1), and D moves right(+1)
        self.direction.x = (int(keys[pygame.K_d]) - int(keys[pygame.K_a]))

        # Move player using delta time
        self.position.x += self.direction.x * self.speed * dt


        # Keep player inside the 800-pixel-wide screen
        #self.position.x = max(
        #    0, min(self.position.x, 800 - self.rect.width)
        #)

        # Determine which direction the player faces
        if self.direction.x < 0:
            self.facing_right = False
        elif self.direction.x > 0:
            self.facing_right = True

        # Jump while space is being held and player is on the ground
        if keys[pygame.K_SPACE] and self.on_ground:
            self.velocity_y = self.jump_strength
            self.on_ground = False
        
        if not self.on_ground:

            # gravity changes vertical velocity over time
            self.velocity_y += self.gravity * dt

            # vertical velocity changes player's Y position
            self.position.y += self.velocity_y * dt

            # check if player has hit the floor
            if self.position.y >= self.ground_y:
                
                # Place player on the ground
                self.position.y = self.ground_y
                
                # stop vertical movement
                self.velocity_y = 0

                # Player can now jump again
                self.on_ground = True

        self.animate(dt)

        # Calculate half the current image width
        half_width = self.rect.width / 2

        # Keep the image inside the screen
        self.position.x = max(half_width, min(self.position.x, 800 - half_width))

        # Update the image rectangle after correcting position
        self.rect.midbottom = (round(self.position.x), round(self.position.y))

        # Make sure that hitbox follows players position
        self.hitbox.midbottom = self.rect.midbottom
