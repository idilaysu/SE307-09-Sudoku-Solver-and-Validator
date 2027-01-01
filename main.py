# Import libraries
import time

# Read the Sudoku file
def load_board(filename):
    board = []

    with open(filename, "r") as file:
        for line in file:
            row = [int(num) for num in line.strip()]
            board.append(row)

    return board


# Display the Sudoku board
def print_board(board):
    for row in board:
        print(" ".join(str(num) for num in row))


# Check if the Sudoku board is valid
def is_valid(board):
    # Check the size of the board
    if len(board) != 9 or any(len(row) != 9 for row in board):
        return False

    # Check if the numbers are between 0 and 9
    for row in board:
        for num in row:
            if num < 0 or num > 9:
                return False

    # Check for repeated numbers in each row
    for row in board:
        numbers = [num for num in row if num != 0]
        if len(numbers) != len(set(numbers)):
            return False

    # Check each column
    for col in range(9):
        numbers = [board[row][col] for row in range(9) if board[row][col] != 0]
        if len(numbers) != len(set(numbers)):
            return False

    # Check each 3x3 box
    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):
            numbers = []

            for row in range(box_row, box_row + 3):
                for col in range(box_col, box_col + 3):
                    num = board[row][col]
                    if num != 0:
                        numbers.append(num)

            if len(numbers) != len(set(numbers)):
                return False

    return True


# Find the first empty cell
def find_empty(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col

    return None


# Check if a number can be placed in the cell
def is_safe(board, row, col, num):
    # Check the row
    for i in range(9):
        if board[row][i] == num:
            return False

    # Check the column
    for i in range(9):
        if board[i][col] == num:
            return False

    # Find the 3x3 box
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3

    # Check the box
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False

    return True


# Solve the Sudoku using backtracking
def solve(board):
    # Find an empty cell
    empty = find_empty(board)

    # The puzzle is solved if there are no empty cells
    if empty is None:
        return True

    row, col = empty

    # Try numbers from 1 to 9
    for num in range(1, 10):
        if is_safe(board, row, col, num):
            board[row][col] = num

            # Continue solving with the new number
            if solve(board):
                return True

            # Remove the number if it does not work
            board[row][col] = 0

    return False


# Test the Sudoku solver
board = load_board("puzzle.txt")

print("Original Sudoku:")
print_board(board)

print("Is the board valid?", is_valid(board))
print("First empty cell:", find_empty(board))

print("\nSolving Sudoku...")
start_time = time.perf_counter()

if solve(board):
    end_time = time.perf_counter()
    print_board(board)
    print("Solving time:", end_time - start_time, "seconds")
else:
    print("No solution exists.")


# Test with 10 different puzzles
print("\nTesting 10 Sudoku puzzles...")

for i in range(1, 11):
    filename = f"puzzles/puzzle{i}.txt"
    board = load_board(filename)

    if is_valid(board):
        start_time = time.perf_counter()
        solved = solve(board)
        end_time = time.perf_counter()

        if solved:
            print(f"Puzzle {i}: Solved - {end_time - start_time:.6f} seconds")
        else:
            print(f"Puzzle {i}: No solution")
    else:
        print(f"Puzzle {i}: Invalid puzzle")
