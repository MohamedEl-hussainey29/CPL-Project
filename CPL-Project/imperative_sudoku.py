import copy


def validate(constraints, board, row, col, num):
    for constraint in constraints:
        if not constraint(board, row, col, num):
            return False
    return True


def check_row(board, row, col, num):
    for c in range(9):
        if board[row][c] == num:
            return False
    return True

def check_col(board, row, col, num):
    for r in range(9):
        if board[r][col] == num:
            return False
    return True

def check_box(board, row, col, num):
    start_row, start_col = row - row % 3, col - col % 3
    for r in range(start_row, start_row + 3):
        for c in range(start_col, start_col + 3):
            if board[r][c] == num:
                return False
    return True


def solve(board, validator, rules):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if validator(rules, board, row, col, num):
                        board[row][col] = num
                        if solve(board, validator, rules):
                            return True
                        
                        board[row][col] = 0
                return False
    return True


def print_board(board):
    for r in range(9):
        if r % 3 == 0:
            print("-" * 25)
        for c in range(9):
            if c % 3 == 0:
                print("|", end=" ")
            print(board[r][c] if board[r][c] != 0 else ".", end=" ")
        print("|")
    print("-" * 25)



# -----------------------------
initial_puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

print("\nSudoku Puzzle (Initial State):")
print_board(initial_puzzle)

solved_puzzle = copy.deepcopy(initial_puzzle)

sudoku_rules = [check_row, check_col, check_box]

if solve(solved_puzzle, validate, sudoku_rules):
    print("\nSolved Sudoku:")
    print_board(solved_puzzle)
else:
    print("\nNo solution exists for this board.")



