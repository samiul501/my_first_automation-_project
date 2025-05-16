n = int(input("Enter Board Size: "))
solutions = []

# Print board from queen positions
def printBoard(queens):
    board = []
    for i in range(n):
        row = []
        for j in range(n):
            if queens[i] == j:
                row.append("Q")
            else:
                row.append(".")
        board.append(row)
    for r in board:
        print(" ".join(r))
    print()

# Check if placing queen is safe
def isSafe(row, col, queens):
    for r in range(row):
        c = queens[r]
        if c == col or abs(r - row) == abs(c - col):
            return False
    return True

# Recursively solve N-Queens
def solve(row, queens):
    if row == n:
        solutions.append(queens[:])
        printBoard(queens)
        return
    for col in range(n):
        if isSafe(row, col, queens):
            queens[row] = col
            solve(row + 1, queens)
            queens[row] = -1  # backtrack

# Start
queens = [-1] * n
solve(0, queens)

print(f"Total Solutions: {len(solutions)}")

# Check for transpose-equivalent solutions
def isTranspose(sol1, sol2):
    for i in range(n):
        if sol1[i] != [row[i] for row in sol2].index("Q"):
            return False
    return True

def toBoard(solution):
    board = []
    for i in range(n):
        row = ["."] * n
        row[solution[i]] = "Q"
        board.append(row)
    return board

found_transpose = False
for i in range(len(solutions)):
    for j in range(i + 1, len(solutions)):
        if solutions[i] != solutions[j]:
            b1 = toBoard(solutions[i])
            b2 = toBoard(solutions[j])
            transposed = list(map(list, zip(*b1)))
            if transposed == b2:
                print("Transpose found between:")
                printBoard(solutions[i])
                print("and")
                printBoard(solutions[j])
                found_transpose = True
                break
    if found_transpose:
        break

if not found_transpose:
    print("No transposable solutions found.")