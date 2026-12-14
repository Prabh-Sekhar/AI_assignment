# AI Lab Assignment: Classic AI Problems in Python

## Overview

This assignment contains three command-line (CUI) Python programs that
demonstrate basic problem-solving techniques used in Artificial
Intelligence:

1.  **N-Queen Problem** --- uses Backtracking to place queens safely on
    a chessboard.
2.  **Tic-Tac-Toe** --- implements a two-player game using basic
    game-state checks.
3.  **8-Puzzle Problem** --- uses Breadth-First Search (BFS) to find a
    sequence of moves from an initial state to a goal state.

All programs run in the terminal and use only Python's standard library.
No graphical interface or external packages are required.

## Requirements

-   Python 3.8 or later
-   A terminal or command prompt

The 8-Puzzle program imports `deque` from Python's built-in
`collections` module. This does not require a separate installation.

## Files

Keep the following files in the same folder:

``` text
AI-Assignment/
├── nqueen.py
├── tictactoe.py
├── puzzle.py
└── README.md
```

## 1. N-Queen Problem

### Objective

Place **N queens** on an **N × N chessboard** so that no two queens
attack each other. Therefore, no two queens may share the same row,
column, or diagonal.

### AI technique: Backtracking

The program places one queen in each row. Before placing a queen, it
checks whether the chosen column and diagonals are safe. If a position
is unsafe, it tries another column. If no position works in the current
row, it returns to the previous row and changes that queen's position.

### How to run

``` bash
python nqueen.py
```

Enter the number of queens when prompted. The program displays the first
valid arrangement it finds, or reports that no solution exists.

## 2. Tic-Tac-Toe

### Objective

Allow two players to play Tic-Tac-Toe on a 3 × 3 board. Player X and
Player O take turns. A player wins by placing three of their symbols in
a horizontal row, vertical column, or diagonal. If all cells are filled
and nobody wins, the game is a draw.

### Technique: Game-state checking

The program stores the board in a list of nine cells. After each move,
it checks all possible winning combinations. It also checks for invalid
or already occupied positions and switches the current player after a
valid move.

### How to run

``` bash
python tictactoe.py
```

Enter a position from **1 to 9** when prompted. The positions correspond
to the board as follows:

``` text
1 | 2 | 3
--+---+--
4 | 5 | 6
--+---+--
7 | 8 | 9
```

This is a two-player, human-versus-human program; it does not implement
an AI opponent.

## 3. 8-Puzzle Problem

### Objective

Arrange the numbered tiles from 1 to 8 into the goal configuration by
sliding tiles into the empty space. The program represents the empty
space using `0`.

### AI technique: Breadth-First Search (BFS)

BFS explores states level by level. It uses a queue to store states
waiting to be explored and a visited set to avoid exploring the same
state more than once. When the goal state is found, the program displays
the sequence of board states leading to it.

BFS finds a solution with the fewest moves when every move has the same
cost.

### How to run

``` bash
python puzzle.py
```

The initial and goal states are defined inside the program. The program
prints the solution path if one is found.

**Note:** The supplied program uses fixed initial and goal states. To
test another puzzle, edit the `start` and `goal` tuples in `puzzle.py`.
Not every arrangement is solvable.

## Running the programs

Open a terminal in the assignment folder and run each program
separately:

``` bash
python nqueen.py
python tictactoe.py
python puzzle.py
```

On some systems, use `python3` instead of `python`:

``` bash
python3 nqueen.py
python3 tictactoe.py
python3 puzzle.py
```

## Summary

  -----------------------------------------------------------------------
  Program                 Problem-solving         Main concepts
                          technique               
  ----------------------- ----------------------- -----------------------
  N-Queen                 Backtracking            Recursion, constraint
                                                  checking

  Tic-Tac-Toe             Rule-based game-state   Lists, loops,
                          checking                conditions

  8-Puzzle                Breadth-First Search    Queue, state-space
                          (BFS)                   search, visited states
  -----------------------------------------------------------------------

## Conclusion

These programs demonstrate three introductory approaches to AI problem
solving: constraint-based search through Backtracking, rule-based
decision checking in a game, and uninformed state-space search using
BFS. Each program is designed to be simple to execute and understand
through a terminal interface.
