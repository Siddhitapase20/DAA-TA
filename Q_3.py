N = 5
blocked = [(0, 2), (2, 3), (3, 0)]
solutions = []

def safe(row, col, queens):
    for r, c in queens:
        if c == col or r + c == row + col or r - c == row - col:
            return False
    return True

def place(row, queens):
    if row == N:
        solutions.append(queens[:])
        return
    for col in range(N):
        if (row, col) in blocked:
            continue
        if safe(row, col, queens):
            queens.append((row, col))
            place(row + 1, queens)
            queens.pop()

def show_board(sol):
    board = [["." for _ in range(N)] for _ in range(N)]
    for r, c in blocked:
        board[r][c] = "X"
    for r, c in sol:
        board[r][c] = "Q"
    for row in board:
        print(" ".join(row))
    print("-" * 10)

place(0, [])
print("Total solutions:", len(solutions), "\n")
for sol in solutions:
    show_board(sol)
