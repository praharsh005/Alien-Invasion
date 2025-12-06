Alien Invasion: Ultimate Edition
Video Demo:
https://youtu.be/QGrrLT2ZjoU

Description:
Alien Invasion: Ultimate Edition is an exciting arcade-style space shooter game developed using Python and Pygame for my CS50 final project(filename changed). The player controls a spaceship represented by a green triangle, which can move left and right and shoot bullets to destroy incoming alien enemies. As the player scores more points, the game becomes increasingly challenging with faster alien spawns and movements. To assist in the battle, the player can collect randomly dropping power-ups that enhance their fire mode from single-shot to double or triple shots, adding strategic depth to the gameplay. The game also implements a lives system, score tracking, and a "game over" condition with an option to restart or return to the main menu. I implemented collision detection, randomized alien and powerup spawns, and increasing difficulty over time to create an engaging experience. Testing was done using Pytest to verify critical game logic like collision detection and drawing functionality. In the future, I would like to add background music, boss fights, and more complex enemy patterns to make the game even more immersive.

Features:
Bullet firing and collision detection
Aliens with hitpoints and increasing difficulty
Power-ups that upgrade the player’s fire mode (single, double, triple)
Score tracking
Lives system
Game over and restart conditions
Testing:
Automated testing was included using pytest to verify core logic, such as:

Drawing functions
Collision detection
Notes:
Since CS50 Codespace is headless (no GUI support), the game runs in “dummy mode” without opening a visual window. To play the game with full graphics, run it locally with Pygame installed and GUI support enabled.

How to run the tests:

pip install -r requirements.txt
pytest test_project.py
