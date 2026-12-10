# dudle_jumper
# Doodle Jumper (Penguin Jumper)

A simple 2D platformer game inspired by *Doodle Jump*, built as a learning project. The player controls a penguin that jumps upward on platforms, trying to climb as high as possible. The game continues endlessly until the character falls off the bottom of the screen.

## About the Project

This project was created to practice game development fundamentals in Python using the Pygame library. It implements a game loop, jump and gravity physics, procedural level generation, camera scrolling, and a score system.

## Features

- Endless vertical gameplay (the camera follows the player upward)
- Randomly generated platforms (varying vertical spacing)
- Physics: gravity, jumping, smooth falling
- Screen wrapping: when the player leaves the left or right edge, they appear on the opposite side
- Score tracking based on climbing height
- Game Over screen with restart option

## Controls

| Key | Action |
|-----|--------|
| `←` (Left Arrow) | Move left |
| `→` (Right Arrow) | Move right |
| `↑` (Up Arrow) | Jump (extra jump) |
| `M` | Restart the game (after Game Over) |
| `Esc` / Window Close | Quit the game |

## Technologies Used

- **Language:** Python 3.x
- **Library:** Pygame

## Installation and Running

1. Clone the repository:
   ```bash
   git clone https://github.com/lovedjoyasnow-spec/dudle_jumper.git
   cd dudle_jumper
