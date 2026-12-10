# Neurodev-Project
Software Engineering Project repo

2D platformer game, developed using python version 3.14 or higher, pygame-ce, Tiled, PyTMX, VS-CODE, Github

## Game screenshots: 

<p align="center">
  <img src="screenshots/mainmenu_ss.png" width="250">
  <img src="screenshots/lvlselect_ss.png" width="250">
  <img src="screenshots/boxmap_ss.png" width="250">
</p>

<p align="center">
  <img src="screenshots/testmap_ss.png" width="250">
  <img src="screenshots/pausemenu_ss.png" width="250">
</p>

## How to install, and play game: 

download python 3.14 or later.
open terminal, install dependencies. <br>
    pip install pygame-ce pytmx <br>
    git clone https://github.com/pawtell/Neurodev-Project.git <br>
    git clone https://github.com/bitcraft/pytmx <br>
    cd NueroDev-Project 
    py main.py 

## To navigate/play game. 
    mouse click interactable buttons in main menu, level select and pause menu. 
    "esc" key - pause menu
## Interacting with the player movement: 
    "Space" key - Jump
    "D" key - move right
    "A" key - move left

## To beat the game: 
    navigate the map with player, collect all 4 coins before the countdown reaches zero.
    A limit of 3 lives is set. A life (heart) is lost when player touches a trap. 
    If player touches trap and loses heart, the player will respawn to spawn point 
    but the countdown continues and doesnt stop until reaching zero or level beat.

## Project Structure: 

```text
NueroDev-Project/
│
├── setup.py
├── main.py
│
├── maps/
│   ├── mapsetup.py
│   ├── testmap40.tmx
│   ├── map_box.tmx
│   ├── lvldata.py
│   └── simpletilesresized.tsx
│
├── sprites/
│   ├── coin.py
│   ├── player.py
│   └── trap.py
│
├── UI/
│   ├── button.py
│   ├── coin_counter.py
│   ├── lvl_select.py
│   ├── main_menu.py
│   ├── pause_menu.py
│   ├── Timer.py
│   ├── tryagain.py
│   └── win_screen.py
│
├── img/
│   ├── coin.png
│   ├── heart.png
│   ├── trap.png
│   ├── bg1.png
│   └── player/
│       ├── IDLE.png
│       ├── DEATH.png
│       ├── JUMP-FALL.png
│       ├── JUMP-TRANSITION.png
│       ├── WALK.png
│       └── RUN.png
│
├── fonts/
│   └── Silkscreen-Regular.ttf
│
├── .venv/
│
└── README.md
```
## Features / Implementations:

- player movement
    - player frame animations for idle, walk, jump, run
        - key detection
- collision detection: 
    - RECT-sprite, RECT-RECT, sprite-sprite, hitbox collision detection. 
    - player and coin collisions
    - player and trap collisions
    - player and map (tile) collisions
- collectible coins
    - coin sprite group
    - individual coin object killed after collected
    - coin object declared/ reset after level selection
- player health
    - player respawning, based on map selected
    - countdown timer displayed and linked to player health
        - timer object
            - display, update, draw
            - if zero, player no longer updates
    - trap collision effecting player health
    - hearts remaining displayed on screen and linked to player object
        - heart sprite group
        - heart displayed, killed, reset. 
        - if zero, player no longer updates
- Tiled map rendering
    - map tmx file rendering
    - respawn points 
    - collision boxes
- User Interface
    - mouse click detection
    - "esc" key detection
    - Main Menu screen
        - "Start" button
        - "Quit" button
    - Map selection screen
        - "Test Level" button
        - "Box Level" button
    - Pause screen
        - "Resume" button
        - "Restart" button
        - "Menu" button
        - "Quit" button
