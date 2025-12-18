import random
import copy

SIZE = 4
NUMBERS = [1, 2, 3, 4]

def is_valid(board, row, col, num):
    for i in range(SIZE):
        if board[row][i] == num or board[i][col] == num:
            return False

    start_row, start_col = (row // 2) * 2, (col // 2) * 2
    for r in range(start_row, start_row + 2):
        for c in range(start_col, start_col + 2):
            if board[r][c] == num:
                return False
    return True

def solve(board):
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == 0:
                for num in NUMBERS:
                    if is_valid(board, r, c, num):
                        board[r][c] = num
                        if solve(board):
                            return True
                        board[r][c] = 0
                return False
    return True

def generate_full_board():
    board = [[0]*SIZE for _ in range(SIZE)]
    solve(board)
    return board

def remove_cells(board):
    removed = random.randint(11, 13)
    cells = [(r, c) for r in range(SIZE) for c in range(SIZE)]
    random.shuffle(cells)

    for _ in range(removed):
        r, c = cells.pop()
        board[r][c] = 0

def print_board(board):
    for row in board:
        print(" ".join(str(x) if x != 0 else "." for x in row))

full = generate_full_board()
initial = copy.deepcopy(full)
remove_cells(initial)

print("Initial Board:")
print_board(initial)

solve(initial)
print("\nSolved Board:")
print_board(initial)
