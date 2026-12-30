# ROTA - Zip Puzzle Game

EE103 - Introduction to Programming

Izmir Institute of Technology
Electrical and Electronics Engineering

## About

ROTA is a number puzzle game developed with Python and Pygame
for my EE103 bonus project.

The goal is to connect all numbered cells in ascending order
while visiting every cell exactly once.

The game has 10 levels, starting with a 3x3 grid and ending
with an 8x8 grid.

## Installation

Python 3 and Pygame Community Edition are required.

```bash
python -m pip install pygame-ce
```

## How to Run

Open a terminal in the project folder and run:

```bash
python oyun.py
```

## Game Rules

- Start from number 1.
- Move horizontally or vertically.
- Follow the numbers in ascending order.
- Visit every cell exactly once.
- Finish at the highest number.

## Controls

| Control | Action |
|---------|--------|
| Left Click | Select a cell |
| Mouse Drag | Extend the path |
| Previous Cell | Undo the last move |
| R | Restart the level |
| C | Toggle continuity check |

## Additional Features

### Continuity Check

This feature is inspired by electrical continuity testing.

When the player presses C, the game checks whether the
remaining empty cells are connected to the final numbered cell.

Disconnected cells are highlighted in pink.

This helps the player notice mistakes without showing
the complete solution.

### Custom Level Design

I designed the path for the second level by starting
from the center and moving around the outer cells.

My route was:

5 - 2 - 3 - 6 - 9 - 8 - 7 - 4 - 1

The choose_pins function selects three positions from
this route to create the numbered clues.

### Other Features

- Level progress bar
- Visited cell counter
- Highlighted next number
- Automatic level progression

## Game Logic

The main logic functions are independent of Pygame.

- is_adjacent() checks whether two cells are neighbours.
- can_move() checks whether a move is valid.
- is_solved() checks whether the puzzle is completed correctly.
- cut_off_cells() detects disconnected cells.

## Testing

The program includes 15 assert statements to test
the game logic.

The tests run automatically before the game starts.

## AI Usage

I used OpenAI ChatGPT (Codex) to help develop the game,
implement the game logic, create tests, add the continuity
check and solve installation problems.

I also designed a custom route for the second level.

### Example Prompts

The following are English summaries of my original
requests in Turkish.

1. How can I create a Zip puzzle game using Python and Pygame
   according to my assignment requirements?

2. How can I fix the Pygame installation error on Windows
   using Anaconda?

3. How can I make my project more original and contribute
   to the game design myself?

## Author

Samet Topallı

Izmir Institute of Technology

Electrical and Electronics Engineering
