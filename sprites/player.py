import pygame
from os.path import join

# Sprite sheet frame counts
WALK_FRAME_COUNT = 8
IDLE_FRAME_COUNT = 14
JUMP_FRAME_COUNT = 3
JUMP_TRANSITION_FRAME_COUNT = 3
FALL_FRAME_COUNT = 3
SPAWN_MIDBOTTOM = (100, 120)
HITBOX_BOTTOM_OFFSET = 10


class Player(pygame.sprite.Sprite):
    def __init__(self, total_hearts, groups):
        # Initialize the parent Sprite class and add player to the group
        super().__init__(groups)
        self.heart_surf = pygame.image.load(join('img', 'heart.png')).convert_alpha()
        self.heart_rect = self.heart_surf.get_rect()
        self.total_hearts = total_hearts
        self.is_alive = True
        self.spawn_point = SPAWN_MIDBOTTOM

            

        # Load each frame into a list
        self.walk_frames = self.load_frames("WALK.png", WALK_FRAME_COUNT)
        self.idle_frames = self.load_frames("IDLE.png", IDLE_FRAME_COUNT)
        self.jump_frames = self.load_frames("JUMP-START.png", JUMP_FRAME_COUNT)
        self.jump_transition_frames = self.load_frames("JUMP-TRANSITION.png", JUMP_TRANSITION_FRAME_COUNT)
        self.fall_frames = self.load_frames("JUMP-FALL.png", FALL_FRAME_COUNT)
        
        # Start with the first frame
        self.state = "idle"
        self.image = self.idle_frames[0]
        self.rect = self.image.get_rect()
        self.hitbox = pygame.Rect(0, 0, 23, 36)
        self._respawn(self.spawn_point)


        # Horizontal movement
        self.direction = pygame.Vector2()
        self.speed = 300    
        self.facing_right = True

        # Jumping physics
        self.gravity = 1500
        self.jump_strength = -450

        self.jump_was_down = False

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

    def _respawn(self, respawn_point):
        self.spawn_point = pygame.Vector2(respawn_point)
        self.position = self.spawn_point.copy()
        self.velocity_y = 0
        self.on_ground = True
        self.wall_jump_speed = 0
        self.wall_jump_time = 0.0
        self.rect.midbottom = respawn_point
        self.hitbox.midbottom = (self.rect.centerx, self.rect.bottom - HITBOX_BOTTOM_OFFSET)

    def update_health(self, heart_lost):
        self.total_hearts = max(0, self.total_hearts + heart_lost)
        print(f"total lives remaining = {self.total_hearts}")
        if self.total_hearts == 0:
            self.die()
            return

        self._respawn(self.spawn_point)

    def display_health(self, screen):
        for i in range(0, self.total_hearts): 
                            self.heart_rect.midbottom = (460 + i * 30, 32)
                            screen.blit(self.heart_surf, self.heart_rect)

    def is_dead(self):
        return not self.is_alive

    def die(self):
        self.is_alive = False
        self.kill()

    def update(self, dt, collisions):
        if self.is_dead():
            return
        keys = pygame.key.get_pressed()
        self.direction.x = int(keys[pygame.K_d]) - int(keys[pygame.K_a])

        space_down = keys[pygame.K_SPACE]
        jump_pressed = space_down and not self.jump_was_down
        self.jump_was_down = space_down

        # A wall jump briefly takes over horizontal movement.
        pushing_off = self.wall_jump_time > 0
        horizontal_speed = self.direction.x * self.speed
        if pushing_off:
            horizontal_speed = self.wall_jump_speed
            self.wall_jump_time = max(0.0, self.wall_jump_time - dt)

        if horizontal_speed != 0:
            self.facing_right = horizontal_speed > 0

        self._move_horizontal(horizontal_speed * dt, collisions)

        # Check support and wall contact at the new X position.
        grounded = (
            self.on_ground
            and self.hitbox.move(0, 1).collidelist(collisions) != -1
        )
        wall_side = self._wall_side(collisions)
        can_grab_wall = not grounded and wall_side != 0 and not pushing_off

        self.velocity_y += self.gravity * dt

        if jump_pressed and grounded:
            self.velocity_y = self.jump_strength
        elif jump_pressed and can_grab_wall:
            self.velocity_y = self.jump_strength
            self.wall_jump_speed = -wall_side * self.speed
            self.wall_jump_time = 0.15
        elif can_grab_wall and keys[pygame.K_w]:
            self.velocity_y = -150  # Climb up
        elif can_grab_wall and self.direction.x == wall_side:
            self.velocity_y = min(self.velocity_y, 110)  # Limit falling speed

        self._move_vertical(dt, collisions)

        if self.on_ground:
            self.wall_jump_time = 0.0

        self.animate(dt)

    def _wall_side(self, collisions):
        if self.hitbox.move(-1, 0).collidelist(collisions) != -1:
            return -1  # Wall on the left
        if self.hitbox.move(1, 0).collidelist(collisions) != -1:
            return 1   # Wall on the right
        return 0

    def _move_horizontal(self, distance, collisions):
        if distance == 0:
            return

        previous_left = self.hitbox.left
        previous_right = self.hitbox.right
        self.position.x += distance
        self.hitbox.centerx = round(self.position.x)

        # A wall must overlap the current height and cross the moving edge.
        for tile in collisions:
            if self.hitbox.bottom <= tile.top or self.hitbox.top >= tile.bottom:
                continue

            if distance > 0 and previous_right <= tile.left <= self.hitbox.right:
                self.hitbox.right = tile.left
            elif distance < 0 and self.hitbox.left <= tile.right <= previous_left:
                self.hitbox.left = tile.right
            else:
                continue

            self.position.x = self.hitbox.centerx

    def _move_vertical(self, dt, collisions):
        previous_top = self.hitbox.top
        previous_bottom = self.hitbox.bottom
        falling = self.velocity_y >= 0
        self.position.y += self.velocity_y * dt
        self.hitbox.bottom = round(self.position.y) - HITBOX_BOTTOM_OFFSET
        self.on_ground = False

        # Check crossed surfaces at the corrected X position. Exact contact
        # with a floor counts as support, even when movement rounds to zero.
        for tile in collisions:
            if self.hitbox.right <= tile.left or self.hitbox.left >= tile.right:
                continue

            if falling and previous_bottom <= tile.top <= self.hitbox.bottom:
                self.hitbox.bottom = tile.top
                self.on_ground = True
            elif not falling and self.hitbox.top <= tile.bottom <= previous_top:
                self.hitbox.top = tile.bottom
            else:
                continue

            self.position.y = self.hitbox.bottom + HITBOX_BOTTOM_OFFSET
            self.velocity_y = 0
