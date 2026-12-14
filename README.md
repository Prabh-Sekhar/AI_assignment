
# AI Lab Assignment

This project contains three Python programs based on fundamental Artificial Intelligence problem-solving techniques. All programs run through the terminal using a Command Line Interface (CUI).

## Requirements

- Python 3.x
- No external libraries required.
- A terminal or command prompt.

## 1. N-Queen Problem

**Algorithm:** Backtracking

**Objective:** Place N queens on an N × N chessboard such that no two queens attack each other.

**Working:**
- Takes the number of queens (N) as input.
- Places one queen in each row.
- Checks whether a position is safe before placing a queen.
- Uses backtracking to find a valid arrangement.

**Execution:**
```bash
python nqueen.py
```

## 2. Tic-Tac-Toe

**Technique:** Game-State Checking

**Objective:** Develop a two-player Tic-Tac-Toe game where players take turns placing X and O on a 3 × 3 board.

**Working:**
- Two players play using X and O.
- Players enter positions from 1 to 9.
- Checks for winning combinations in rows, columns, and diagonals.
- Declares the winner or a draw when the game ends.
- Prevents players from selecting occupied positions.

**Execution:**
```bash
python tictactoe.py
```

## 3. 8-Puzzle Problem

**Algorithm:** Breadth-First Search (BFS)

**Objective:** Arrange eight numbered tiles in the correct order by moving them into the empty space.

**Working:**
- Takes the initial puzzle configuration from the user.
- Accepts three numbers per row.
- Uses `0` to represent the empty space.
- Uses BFS to explore possible puzzle states.
- Displays the shortest sequence of moves to reach the goal state.

**Execution:**
```bash
python puzzle.py
```

**Sample Input:**
```text
1 2 3
4 0 6
7 5 8
```

**Goal State:**
```text
1 2 3
4 5 6
7 8 0
```

## Summary

| Problem | Algorithm / Technique | Main Concepts |
|---|---|---|
| N-Queen | Backtracking | Recursion, constraint checking |
| Tic-Tac-Toe | Game-State Checking | Lists, loops, conditions |
| 8-Puzzle | Breadth-First Search | Queue, state-space search |

## Conclusion

These programs demonstrate fundamental AI problem-solving techniques, including Backtracking, game-state checking, and Breadth-First Search. They provide a basic understanding of how AI algorithms solve different types of problems.

