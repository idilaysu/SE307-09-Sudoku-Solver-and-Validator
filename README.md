# SE307-09-Sudoku-Solver-and-Validator

## Author

- Name: İdil Aysu
  
- Student Number: 230201069
  
- GitHub Username: idilaysu

- Course: SE307

- Topic Code: SE307-09
  
- Project Type: Individual
  
## Project Description

This project is a Sudoku Solver and Validator developed using Python.

The program checks whether a Sudoku puzzle is valid and solves it using the backtracking algorithm.

It can also test 10 different Sudoku puzzles and measure the solving time for each one.

## Features

- Reads Sudoku puzzles from text files.
- Checks the validity of Sudoku boards.
- Finds empty cells in the puzzle.
- Solves Sudoku puzzles using recursive backtracking.
- Measures the solving time.
- Tests 10 different Sudoku puzzles.

## Algorithm

The project uses the backtracking algorithm to solve Sudoku puzzles.

First, the program finds an empty cell. Then, it tries numbers from 1 to 9 and checks whether each number can be placed in that cell.

If a number is valid, the program places it and continues with the next empty cell.

If a number leads to an incorrect solution, the program removes it and tries another number.

The solve() function calls itself recursively to solve the next empty cell.

This process continues until the puzzle is solved or no solution is possible.

## Project Structure

```text
SE307-09-Sudoku-Solver-and-Validator/
│
├── main.py
├── puzzle.txt
├── puzzles/
│   ├── puzzle1.txt
│   ├── puzzle2.txt
│   ├── puzzle3.txt
│   ├── puzzle4.txt
│   ├── puzzle5.txt
│   ├── puzzle6.txt
│   ├── puzzle7.txt
│   ├── puzzle8.txt
│   ├── puzzle9.txt
│   └── puzzle10.txt
│
├── README.md
└── project.ipynb
```
- `main.py`: Contains the Sudoku validation and solving functions.
- `puzzle.txt`: Contains the main Sudoku puzzle used for demonstration.
- `puzzles/`: Contains 10 Sudoku puzzle files used for testing.
- `README.md`: Contains the project documentation.
- `project.ipynb`: Contains the project notebook, including implementation, demonstration, and testing.
  
## Installation and Usage

1. Make sure Python is installed on your computer.
2. Python 3.15 or a compatible version is required.
3. Download or clone the project.
4. Open the project folder in VS Code.
5. Open the terminal.
6. Run the program using the following command:
   
```bash
python main.py
```

The program will display the original Sudoku, check its validity, solve it, and test the 10 Sudoku puzzles.

## Tools and External Resources

- Python was used for implementation.
- No external Python libraries were required.
- ChatGPT was used as a supporting tool during development and testing.

## Test Results

The program was tested with 10 different Sudoku puzzles.

All 10 puzzles were solved successfully.

Solving times may vary between runs.

The solving time for each puzzle is displayed below: 

| Puzzle | Solving Time (seconds) |
|--------|------------------------|
| 1 | 0.016012 |
| 2 | 0.000285 |
| 3 | 0.065055 |
| 4 | 0.103130 |
| 5 | 0.001310 |
| 6 | 0.823612 |
| 7 | 0.000034 |
| 8 | 0.000268 |
| 9 | 0.000141 |
| 10 | 0.000030 |


## Contribution

This is an individual project. I implemented the Sudoku validator and solver, used recursive backtracking, tested the program with 10 Sudoku puzzles, and measured the solving times.
