# Alien Invasion Game 🚀

A 2D arcade-style space shooter developed in Python using Pygame, based on the Alien Invasion project from *Python Crash Course*.

The player controls a spaceship positioned at the bottom center of the screen. The objective is to defend against waves of invading aliens by moving the spaceship and shooting bullets.

## 🎮 Game Description

In Alien Invasion, the player controls a ship that appears at the bottom center of the screen.

- Move the spaceship left and right using the arrow keys.
- Shoot bullets using the spacebar.
- Destroy the alien fleet before it reaches the bottom of the screen.
- Each time the entire fleet is destroyed, a new fleet appears with increased movement speed.
- If an alien collides with the player's ship or reaches the bottom of the screen, the player loses one ship.
- The game ends when the player loses all three ships.

![Alien Invasion Gameplay](images/start_screen.png)

## 🕹️ Controls

| Key      | Action      |
|----------|-------------|
| p key    | start game  |
| ←        | Move left   |
| →        | Move right  |
| Spacebar | Shoot       |
| ESC      | Exit game   |

## 🖥️ Screenshots

![Alien Invasion Gameplay](images/game_screen.png)


## 🛠️ Technologies

- Python 3
- Pygame
- Object-Oriented Programming (OOP)
- Git / GitHub

## 📁 Project Structure

```text
Alien_Invasion_Game/
│
├── files/
│   └── high_score.txt
│
├── images/
│   ├── nave_alienigena_caza.bmp
│   ├── nave_blanca_azul.bmp
│   ├── nave_espacial_blanca_roja.bmp
│   ├── planetas.png
│   ├── Retro_Arcade_Nebula_with_Planets.png
│   └── Retro_Pixel_Space_Dogfight.png
│
├── src/
│   ├── alien.py
│   ├── bullet.py
│   ├── button.py
│   ├── game_functions.py
│   ├── game_stats.py
│   ├── run_game.py
│   ├── scoreboard.py
│   ├── settings.py
│   └── ship.py
│
├── main_Alien_Invasion.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Alien_Invasion_Game.git
```

### 2. Navigate to the project directory

```bash
cd Alien_Invasion_Game
```

### 3. Create a virtual environment (optional)

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the game

```bash
python3 main_Alien_Invasion.py
```

## 🧠 Project Objectives

This project is part of my Python learning journey, focusing on:

- Object-Oriented Programming.
- Classes, objects, and inheritance.
- Managing multiple game objects using Pygame Sprite Groups.
- Event handling and keyboard input.
- Collision detection.
- Game state management.
- File handling for high score persistence.
- Organizing Python code into reusable modules.

## 👨‍💻 Author

- Jorge Luis Oficial López
- Senior Software Engineer
- Developed as a personal Python project to practice software development concepts and game programming.
