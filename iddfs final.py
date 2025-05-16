import random

# Directions: up, down, left, right
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# Generate a grid with random obstacles
def create_grid(N, obstacle_count):

    grid = [['.' for _ in range(N)] for _ in range(N)]
    obstacles = set()
    while len(obstacles) < obstacle_count:
        x, y = random.randint(0, N - 1), random.randint(0, N - 1)
        if (x, y) not in obstacles and (x, y) != (0, 0) and (x, y) != (N - 1, N - 1):
            obstacles.add((x, y))
            grid[x][y] = '#'
    return grid

# Print the grid
def print_grid(grid):
    for row in grid:
        print(' '.join(row))
    print()

# Check if a move is valid
def is_valid(x, y, N, grid):
    return 0 <= x < N and 0 <= y < N and grid[x][y] != '#'

# Depth-Limited Search (DLS)
def DLS(x, y, goal, depth, grid, visited, path):
    if (x, y) == goal:
        path.append((x, y))
        return True
    if depth == 0:
        return False
    visited.add((x, y))
    for dx, dy in DIRS:
        nx, ny = x + dx, y + dy
        if is_valid(nx, ny, len(grid), grid) and (nx, ny) not in visited:
            if DLS(nx, ny, goal, depth - 1, grid, visited, path):
                path.append((x, y))
                return True
    visited.remove((x, y))
    return False


def IDDFS(start, goal, grid, max_depth):
    for depth in range(max_depth + 1):
        visited = set()
        path = []
        if DLS(start[0], start[1], goal, depth, grid, visited, path):
            return path[::-1]  # reverse to get start-to-goal order
    return None

# Detect cycles using DFS
def detect_cycle(grid, x, y, visited, parent):
    visited.add((x, y))
    for dx, dy in DIRS:
        nx, ny = x + dx, y + dy
        if is_valid(nx, ny, len(grid), grid):
            if (nx, ny) not in visited:
                if detect_cycle(grid, nx, ny, visited, (x, y)):
                    return True
            elif (nx, ny) != parent:
                return True
    return False

# Main program
def main():
    N = int(input("Enter grid size N (e.g., 5): "))
    obstacle_count = int(input("Enter number of obstacles (e.g., 5): "))

    grid = create_grid(N, obstacle_count)
    print("\nGenerated Grid ('.' = free, '#' = obstacle):")
    print_grid(grid)

    start = (0, 0)
    goal = (N - 1, N - 1)
    max_depth = N * N

    print("Running IDDFS...")
    path = IDDFS(start, goal, grid, max_depth)

    if path:
        print("Path found:")
        for p in path:
            print(p, end=' ')
            grid[p[0]][p[1]] = '*'
        print("\n\nGrid with path ('*'):")
        print_grid(grid)
    else:
        print("No path found from start to goal.")

    # Reset grid for cycle detection
    for i in range(N):
        for j in range(N):
            if grid[i][j] == '*':
                grid[i][j] = '.'

    print("Checking for cycles...")
    visited = set()
    has_cycle = False
    for i in range(N):
        for j in range(N):
            if grid[i][j] == '.' and (i, j) not in visited:
                if detect_cycle(grid, i, j, visited, None):
                    has_cycle = True
                    break
        if has_cycle:
            break

    if has_cycle:
        print("Cycle detected in the graph.")
    else:
        print("No cycle detected in the graph.")

# Entry point
if __name__ == "__main__":
    main()

