# Sudoku Solver

A lightweight Python implementation of a Sudoku puzzle solver utilizing the **Backtracking Algorithm**. This script uses a depth-first search approach to systematically find a valid solution for any solvable 9x9 Sudoku grid and leverages NumPy for clean matrix formatting in the console output.

## Features

- **Backtracking Algorithm:** Efficiently navigates through potential solutions and backtracks immediately upon hitting an invalid configuration.
- **Grid Validation:** Features a robust checking mechanism (`possible`) that validates entries across:
  - Horizontal rows
  - Vertical columns
  - Local 3x3 subgrids
- **Matrix Visualization:** Formats and prints the finalized board using NumPy matrices for enhanced readability.

---

## How It Works

1. **Scanning the Board:** The `solver()` function iterates through each cell of the 9x9 grid looking for an empty slot (represented by `0`).
2. **Constraint Checking:** When an empty cell is found, the script attempts to place numbers from `1` to `9`. The `possible(x, y, n)` function validates whether the number `n` obeys standard Sudoku rules for that specific row, column, and 3x3 square.
3. **Recursion & Backtracking:** - If a number is valid, it is temporarily placed in the cell, and `solver()` recursively calls itself to solve the next empty cell.
   - If the subsequent path leads to a dead-end (no numbers 1-9 are valid), the algorithm resets the cell back to `0` (**backtracks**) and tries the next available number for the previous cell.
4. **Completion:** Once all cells are successfully filled, the complete board is printed to the console using `numpy.matrix`.

---

## Prerequisites

To run this script, you need Python installed along with the `numpy` library. 

You can install NumPy via pip:

```bash
pip install numpy
