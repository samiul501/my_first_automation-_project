import random

def print_matrix(mat):
    for row in mat:
        print(" ".join(str(cell) for cell in row))
    print()

# Take input for matrix size
length = int(input("Enter the length of your matrix: "))

# Initialize matrix with 1s
matrix = [[1 for _ in range(length)] for _ in range(length)]

# Place obstacles
obstacle = int(input("Enter how many obstacles you want: "))
count = 0

while count < obstacle:
    randRow = random.randint(0, length - 1)
    randCol = random.randint(0, length - 1)
    if matrix[randRow][randCol] == 1:
        matrix[randRow][randCol] = 0
        count += 1

print("\nGenerated Matrix with Obstacles (0s):")
print_matrix(matrix)

# Input start and end positions
start = list(map(int, input("Enter Starting Position (row col): ").split()))
end = list(map(int, input("Enter Ending Position (row col): ").split()))

# Check that start and end are not on obstacles
if matrix[start[0]][start[1]] == 0 or matrix[end[0]][end[1]] == 0:
    print("Start or End position is on an obstacle. Exiting.")
    exit()

# DFS traversal setup
visited = [[False for _ in range(length)] for _ in range(length)]
movement = [[1, 0], [-1, 0], [0, 1], [0, -1]]  # Down, Up, Right, Left
path = []
found = [False]  # To mark if the goal is found and exit early from recursion

def dfs(x, y):
    if found[0]:
        return
    visited[x][y] = True
    path.append([x, y])
    if [x, y] == end:
        print(f"Reached the goal at: {end}")
        found[0] = True
        return
    for dx, dy in movement:
        nx, ny = x + dx, y + dy
        if 0 <= nx < length and 0 <= ny < length and matrix[nx][ny] == 1 and not visited[nx][ny]:
            dfs(nx, ny)

# Run DFS
dfs(start[0], start[1])

# Print result
print("\nTopological Order of Node Traversal (Path):")
for step in path:
    print(step)

if not found[0]:
    print("No path found from start to end.")
