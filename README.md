# ROTA - Zip Puzzle Game

## EE103 - Introduction to Programming
### Izmir Institute of Technology
### Department of Electrical and Electronics Engineering

## About the Project

ROTA is a number puzzle game developed using Python and Pygame
as a bonus project for the EE103 course.

The main goal of the game is to connect numbered cells in the
correct order while visiting every cell exactly once.

## Features

- 10 different levels with increasing difficulty
- Grid sizes ranging from 3x3 to 8x8
- Mouse clicking and dragging support
- Undo functionality
- Restart functionality
- Automatic level progression
- Puzzle solution validation

## Requirements

- Python 3
- Pygame Community Edition (pygame-ce)

## Installation

Install the required library using the following command:

```bash
python -m pip install pygame-ce
```

## How to Run

Download the repository and open a terminal in the project folder.

Run the following command:

```bash
python oyun.py
```

## How to Play

1. Start from the cell containing number 1.
2. Move horizontally or vertically.
3. Visit the numbered cells in ascending order.
4. Visit every cell exactly once.
5. Finish at the highest numbered cell.

When the puzzle is completed, the game displays "Solved!"
and automatically moves to the next level.

## Controls

| Control | Action |
|---------|--------|
| Left Mouse Button | Select a cell |
| Mouse Drag | Extend the path |
| Move to Previous Cell | Undo the last move |
| R Key | Restart the current level |

## Game Logic

The game includes three main logic functions that are
independent of Pygame.

### is_adjacent(a, b)

Checks whether two cells are horizontally or vertically adjacent.

### can_move(path, cell, level)

Checks whether the player can legally extend the current path
to a selected cell.

### is_solved(path, level)

Checks whether the puzzle has been completed according to
all game rules.

## Testing

Each of the three main logic functions is tested using
three assert statements, resulting in nine tests in total.

These tests run automatically before the game starts.

## AI Usage

OpenAI ChatGPT was used to generate the initial game code,
implement game logic, create test cases and troubleshoot
installation errors.

### Example Prompts

The following examples summarize the requests made during
development, translated into English.

1. How can I complete the attached Zip puzzle game assignment
   using Python and Pygame?

2. How can I download and run the project on my Windows computer
   using Visual Studio Code?

3. How can I fix the Pygame installation error in my Anaconda
   Python environment?

## Author

Samet Topallı

Electrical and Electronics Engineering

Izmir Institute of Technology
