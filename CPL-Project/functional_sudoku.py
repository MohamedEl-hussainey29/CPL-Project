import sys
sys.setrecursionlimit(3000)


def update_board(board, row, col, value):
    new_row = board[row][:col] + (value,) + board[row][col+1:]
    return board[:row] + (new_row,) + board[row+1:]


def validate(constraints, board, row, col, num):
    if not constraints:
        return True
    first, *rest = constraints 
    return first(board, row, col, num) and validate(rest, board, row, col, num)


def check_row(board, row, col, num):
    return num not in board[row]


def check_col(board, row, col, num):
    if not board:
        return True
    return (board[0][col] != num) and check_col(board[1:], row, col, num)



def check_box(board, row, col, num):
    start_r = (row // 3) * 3
    start_c = (col // 3) * 3

    def check_block(r_offset, c_offset):
        if r_offset == 3:
            return True
        if c_offset == 3:
            return check_block(r_offset + 1, 0)
        if board[start_r + r_offset][start_c + c_offset] == num:
            return False
        return check_block(r_offset, c_offset + 1)

    return check_block(0, 0)


def find_empty(board, r=0, c=0):
    if r == 9:
        return None

    next_r = r + 1 if c == 8 else r
    next_c = (c + 1) % 9

    if board[r][c] == 0:
        return (r, c)

    return find_empty(board, next_r, next_c)


def try_numbers(numbers, board, row, col, constraints, solver, validator):
    if not numbers: 
        return None

    num = numbers[0]

    if validator(constraints, board, row, col, num):
        new_board = update_board(board, row, col, num)
        result = solver(new_board)
        if result is not None:
            return result

    return try_numbers(numbers[1:], board, row, col, constraints, solver, validator)


def solve(board):
    empty = find_empty(board)
    if empty is None:
        return board

    row, col = empty
    numbers = (1,2,3,4,5,6,7,8,9)

    return try_numbers(
        numbers,
        board,
        row,
        col,
        constraints,
        solve,
        validate
    )


def print_board_recursive(board, r=0, c=0, acc_string=""): 
    if r == 9:
        return acc_string + ("-" * 25)

    new_fragment = ""
    if c == 0 and r % 3 == 0:
        new_fragment += ("-" * 25) + "\n"
    if c % 3 == 0:
        new_fragment += "| "
    val = board[r][c]
    new_fragment += (str(val) if val != 0 else ".") + " "
    if c == 8:
        new_fragment += "|\n"

    next_r = r + 1 if c == 8 else r
    next_c = 0 if c == 8 else c + 1

    return print_board_recursive(board, next_r, next_c, acc_string + new_fragment)


#-------------------------------------------------------
constraints = (check_row, check_col, check_box)

initial_puzzle = (
    (5, 3, 0, 0, 7, 0, 0, 0, 0),
    (6, 0, 0, 1, 9, 5, 0, 0, 0),
    (0, 9, 8, 0, 0, 0, 0, 6, 0),
    (8, 0, 0, 0, 6, 0, 0, 0, 3),
    (4, 0, 0, 8, 0, 3, 0, 0, 1),
    (7, 0, 0, 0, 2, 0, 0, 0, 6),
    (0, 6, 0, 0, 0, 0, 2, 8, 0),
    (0, 0, 0, 4, 1, 9, 0, 0, 5),
    (0, 0, 0, 0, 8, 0, 0, 7, 9)
)

print("\nFunctional Sudoku Puzzle (Initial State):")
print(print_board_recursive(initial_puzzle))

solution = solve(initial_puzzle)

if(solution):
    print("\nSolved Sudoku:")
    print(print_board_recursive(solution))
else:
    print("\nNo solution exists for this board.")
