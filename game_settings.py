# Shared setting values. Every file that does "import game_settings"
# reads and changes these same values.

# Difficulty: hearts the player starts with, and seconds added to
# (or taken from) each level's time limit.
HEARTS = {"Easy": 5, "Normal": 3, "Hard": 1}
EXTRA_TIME = {"Easy": 10, "Normal": 0, "Hard": -10}
difficulty = "Normal"

# Music: the volume for each button (0.0 silent to 1.0 full), and the one in use.
MUSIC_VOLUME = {"Off": 0.0, "Low": 0.3, "Med": 0.6, "High": 1.0}
music = "High"