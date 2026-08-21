# 🎮 2D Games Collection (Pygame)

A collection of classic arcade and puzzle-platformer games built from scratch in Python using **Pygame**. This repository features polished recreations of popular games along with custom mechanics, physics engine implementations, sprite animations, and level designs.

---

## 📑 Table of Contents
- [Overview](#-overview)
- [Games Included](#-games-included)
  - [1. Choppy Orc](#1-choppy-orc)
  - [2. Dino Game](#2-dino-game)
  - [3. Flappy Bird](#3-flappy-bird)
- [Controls Summary](#-controls-summary)
- [Folder & Asset Structure](#-folder--asset-structure)
- [Installation & Setup](#-installation--setup)
- [How to Run](#-how-to-run)
- [Technical Features](#-technical-features--architecture)
- [Contributing](#-contributing)
- [License](#-license)

---

## 📸 Overview

This project showcases fundamental and advanced 2D game development concepts in Python:
- **Custom Physics & Collision Handling:** Custom line-segment collision routines, bounding-box hitboxes, and gravity/acceleration mechanics.
- **Trigonometric Motion & Enemy AI:** Sine-wave driven enemy movement patterns (bats & ghosts).
- **Sprite Animation & State Management:** Dynamic texture flipping, state machine architectures, and object lifecycle resets.

---

## 🕹️ Games Included

### 1. Choppy Orc
> **File:** `choppyorc.py`
> **Genre:** Puzzle Platformer
> **Resolution:** 1147 × 647 px

**Description:**
An action-puzzle platformer where you control an Orc armed with a throwable axe. Throw your axe to stick it into walls, bounce off it to reach higher ledges, disable roaming ghosts using ghost sticks, defeat flying bats, and collect all treasure chests to advance through 9 increasingly difficult levels.

**Key Mechanics:**
- **Axe Mechanics:** Throw the axe horizontally; recall it back to your hands mid-air or off walls.
- **Axe Bounce:** Jump on top of an axe embedded in a wall to launch high into the air.
- **Dynamic Hazards:** Fire pits, ground/ceiling spikes, sine-wave flying bats, and ethereal ghosts.
- **Ghost Deactivation:** Hit hidden ghost sticks with your axe to temporarily neutralize ghost threats.
- **Level Progression:** Open all chests on a stage to automatically unlock the next level.

---

### 2. Dino Game
> **File:** `dino_game.py`
> **Genre:** Endless Runner
> **Resolution:** 800 × 600 px

**Description:**
A recreation of the iconic Chrome Offline Dino runner. Avoid oncoming cacti by timing your jumps accurately as the game speed progressively increases!

**Key Mechanics:**
- **Running Animations:** Dynamic 2-frame sprite switching for the running dino.
- **Procedural Obstacles:** Randomly chosen cactus types (single, double, giant cluster) spawned off-screen.
- **Dynamic Difficulty:** Obstacle speed scales smoothly over time to test your reaction speed.
- **High-Score Tracking:** Continuous score counter based on survival duration and obstacle speed.

---

### 3. Flappy Bird
> **File:** `flappy_bird.py`
> **Genre:** Arcade / Precision
> **Resolution:** 600 × 800 px

**Description:**
The classic arcade precision game! Control a bird flying through endless pairs of green pipes. Time your flaps carefully to pass through narrow gaps without hitting pipes or crashing into the floor.

**Key Mechanics:**
- **Gravity & Velocity:** Realistic downward acceleration offset by upward impulse flaps.
- **Randomized Pipe Gap Generation:** Pipe gaps generate at varying vertical positions.
- **Score System:** Increments as you pass through each pipe threshold.
- **Hitbox Collision:** Precise rectangular bounding box detection for walls and obstacles.

---

## ⌨️ Controls Summary

| Game | Input Key | Action |
| :--- | :--- | :--- |
| **Choppy Orc** | `A` / `D` | Move Left / Right |
| | `W` | Jump (when grounded) |
| | `SPACE` | Throw Axe (when held) / Recall Axe (when thrown/stuck) |
| | `O` | Reset Axe to player |
| **Dino Game** | `SPACE` / `UP` / `W` | Jump / Restart game (after death) |
| **Flappy Bird** | `SPACE` | Start game / Flap wings |

---

## 📁 Folder & Asset Structure

To run the games properly, ensure your repository files and asset folders are organized as follows:

```text
2DGames/
│
├── choppyorc.py              # Main script for Choppy Orc
├── dino_game.py              # Main script for Dino Game
├── flappy_bird.py            # Main script for Flappy Bird
│
├── choppyorc/                # Assets for Choppy Orc
│   ├── Font.ttf              # Game font
│   ├── axe/                  # Axe sprite states (in_air, on_wall, with_player)
│   ├── bat/                  # Bat sprite directional variations
│   ├── bg/                   # Level background images (bg0.png - bg8.png)
│   ├── chest/                # Chest states (closed, open)
│   ├── fire/                 # Fire obstacle textures
│   ├── ghost/                # Ghost states (active, passive, stick)
│   ├── player/                # Orc player sprites
│   └── spike/                # Spike obstacle textures
│
├── dino_game/                # Assets for Dino Game
│   ├── cacti/                # Cactus obstacle sprites (cactus1 - cactus5)
│   └── dinos/                # Dinosaur running animation frames (dino1, dino2)
│
└── flappy_bird/               # Assets for Flappy Bird
    ├── bg.png                 # Background texture
    ├── bird.png                # Bird character sprite
    └── pipe/                   # Pipe obstacle textures (pipe.png, pipe_hole.png)
```

---

## ⚙️ Installation & Setup

### Prerequisites
Python 3.8+ installed on your system. You can verify your Python installation by running:

```bash
python --version
```

### Install Dependencies
This project relies on Pygame. Install it via pip:

```bash
pip install pygame
```

---

## 🚀 How to Run

Clone the repository and run any game script directly using Python:

```bash
# 1. Clone the repository
git clone https://github.com/Jay-Gupta0607/2DGames.git

# 2. Navigate to the project directory
cd 2DGames

# 3. Launch your preferred game
python choppyorc.py
# OR
python dino_game.py
# OR
python flappy_bird.py
```

---

## 🛠️ Technical Features & Architecture

- **Modular Pygame OOP Design:** Clean class structures (Player, Axe, Enemy, Cactus, Bird, Pipe) handling physics, input response, and rendering loops independently.
- **Custom Trigonometric Enemy Paths:** Sine wave calculations (`y = y₀ + A·sin(ωt + δ)`) for harmonic vertical and horizontal motion.
- **Custom Line Segment Collisions:** `clipline()` and `colliderect()` implementations for surface alignment, wall sticking, and floor detection.
- **Framerate Capping:** Standardized 60 FPS / 120 FPS game loops using `pygame.time.Clock()`.

---

## 🤝 Contributing

Contributions, bug fixes, and feature additions (e.g., new levels, high score saving, sound effects) are welcome! Feel free to fork the repository and submit a pull request.

---

## 📜 License

This project is open-source and available under the MIT License.
