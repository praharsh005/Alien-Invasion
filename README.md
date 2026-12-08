
# 👾 Alien Invasion – Python Arcade Game

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-Game_Development-green)
![Pytest](https://img.shields.io/badge/Testing-Pytest-orange)
![Harvard](https://img.shields.io/badge/Harvard-CS50P-red)
![Status](https://img.shields.io/badge/Status-Completed-success)

**Alien Invasion** is a 2D arcade-style shooting game developed using Python and Pygame as my final project for Harvard University's CS50's Introduction to Programming with Python (CS50P) course.

The objective is to control a spaceship, destroy incoming aliens, collect power-ups, and achieve the highest possible score while avoiding collisions.

## 🎮 Game Overview

Take control of a spaceship and defend yourself against waves of incoming aliens!

Shoot down enemies, collect power-ups to unlock advanced shooting modes, and survive as long as possible. The game features increasing difficulty, score tracking, and a restart system.

## ✨ Features

- **Player Movement:** Control the spaceship using left and right arrow keys.
- **Shooting Mechanism:** Fire bullets to destroy incoming aliens.
- **Multiple Shooting Modes:** Single, double, and triple shooting modes.
- **Power-ups:** Collect special items to unlock shooting upgrades.
- **Alien Spawning:** Aliens appear at random horizontal positions.
- **Dynamic Difficulty:** Alien speed increases as your score grows.
- **Collision Detection:** Detect interactions between bullets, aliens, the player, and power-ups.
- **Score Tracking:** Earn points for every alien destroyed.
- **Lives System:** Start with three lives.
- **Game States:** Main menu, active gameplay, and game-over screen.
- **Restart Functionality:** Restart the game or return to the main menu.

## 🕹️ Controls

| Key | Action |
|---|---|
| ← Left Arrow | Move spaceship left |
| → Right Arrow | Move spaceship right |
| SPACE | Shoot bullets |
| ENTER | Start the game |
| R | Restart after game over |
| ESC | Return to the main menu |

## 🛠️ Technologies Used

- **Python 3** – Core programming language.
- **Pygame** – Graphics, keyboard input, and game development.
- **Pytest** – Automated testing.
- **Random Module** – Randomized alien and power-up spawning.
- **Math Module** – Distance-based collision detection.

## 📂 Project Structure

```text
Alien-Invasion/
│
├── AlienInvasion.py    # Main game implementation
├── test_project.py     # Automated test cases
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/praharsh005/Alien-Invasion.git
```

### 2. Navigate to the project directory

```bash
cd Alien-Invasion
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**macOS / Linux**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the game

```bash
python AlienInvasion.py
```

## 🧪 Running Tests

This project includes automated tests using Pytest to validate important game functionality.

Run the tests using:

```bash
pytest -v
```

## 🧠 Concepts Learned

Developing this project helped me strengthen my understanding of:

- Python functions and modular programming.
- Lists and data structures.
- Event-driven programming.
- Keyboard input handling.
- Collision detection algorithms.
- Game loops and frame-rate management.
- Randomization and game mechanics.
- Automated testing using Pytest.

## 🎓 Course Information

Developed as the final project for:

**Harvard University's CS50's Introduction to Programming with Python (CS50P).**

Course: https://cs50.harvard.edu/python/

## 🔮 Future Improvements

- Add background music and sound effects.
- Introduce multiple alien types and enemy behaviors.
- Add difficulty selection.
- Implement high-score persistence.
- Improve graphics and animations.
- Add additional levels and gameplay challenges.

## 👨‍💻 Author

**Praharsh**

- GitHub: https://github.com/praharsh005
- Project Repository: https://github.com/praharsh005/Alien-Invasion

---

⭐ If you find this project interesting, consider giving it a star!
