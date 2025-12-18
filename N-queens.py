def solve_n_queens(n):
    board = [-1] * n

    def is_safe(row, col):
        for r in range(row):
            if board[r] == col or abs(board[r] - col) == row - r:
                return False
        return True

    def backtrack(row):
        if row == n:
            return True
        for col in range(n):
            if is_safe(row, col):
                board[row] = col
                if backtrack(row + 1):
                    return True
                board[row] = -1
        return False

    if backtrack(0):
        return board
    return None

def print_board(board):
    n = len(board)
    for r in range(n):
        row = ["Q" if board[r] == c else "." for c in range(n)]
        print(" ".join(row))

n = 8
solution = solve_n_queens(n)

if solution:
    print("Solution found:")
    print_board(solution)
else:
    print("No solution exists.")
