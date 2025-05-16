import random
from collections import deque

# part a

length = int(input("Enter the length of your matrix: "))
matrix = []

for i in range(length):
    row = []
    for j in range(length):
        row.append(1)
    matrix.append(row)

for mat in matrix:
    for i in mat:
        print(i, end=" ")
    print()

obstacle = int(input("Enter how many obstacle you want: "))
count = 0

while count != obstacle:
    randRow = random.randint(0, length - 1)
    randCol = random.randint(0, length - 1)
    if matrix[randRow][randCol] != 0:
        matrix[randRow][randCol] = 0
        count += 1
    else:
        continue

for mat in matrix:
    for i in mat:
        print(i, end=" ")
    print()

start = list(input("Enter Starting Position: "))
start = list(map(int, start))
end = list(input("Enter Ending Position: "))
end = list(map(int, end))

# part b

movement = [[1, 0], [-1, 0], [0, 1], [0, -1]]  # Down , Up , Right , Left

track = [[start, None]]

def dfs(start, track, depth):  # Start from depth
    if depth < 0:
        return False
    if start == end:
        print(f"Reached the end! {end[0], end[1]}")
        return True
    matrix[start[0]][start[1]] = 0  # Make current node 0 or visited
    for mov in movement:
        if start[0] + mov[0] != -1 and start[0] + mov[0] != length and start[1] + mov[1] != -1 and start[1] + mov[1] != length and matrix[start[0] + mov[0]][start[1] + mov[1]] != 0:
            if mov == [1, 0]:
                print("Going Down!", end=" ")
            elif mov == [-1, 0]:
                print("Going Up!", end=" ")
            elif mov == [0, 1]:
                print("Going Right!", end=" ")
            else:
                print("Going Left!", end=" ")
            print(start[0] + mov[0], start[1] + mov[1])
            track.append([[start[0] + mov[0], start[1] + mov[1]], start])
            newstart = [start[0] + mov[0], start[1] + mov[1]]
            if dfs(newstart, track, depth - 1):
                return True
            matrix[start[0]][start[1]] = 1  # backtracking
    return False

# part c

def is_cyclic_util(x, y, parent_x, parent_y, visited):
    visited[x][y] = True
    for dx, dy in movement:
        nx, ny = x + dx, y + dy
        if 0 <= nx < length and 0 <= ny < length and matrix[nx][ny] == 1:
            if not visited[nx][ny]:
                if is_cyclic_util(nx, ny, x, y, visited):
                    return True
            elif (nx, ny) != (parent_x, parent_y):
                return True
    return False

def is_cyclic():
    visited = [[False for _ in range(length)] for _ in range(length)]
    for i in range(length):
        for j in range(length):
            if matrix[i][j] == 1 and not visited[i][j]:
                if is_cyclic_util(i, j, -1, -1, visited):
                    return True
    return False

print("\nChecking for cycles...")
if is_cyclic():
    print("⚠️ Cycle detected in the grid!")
else:
    print("✅ No cycle found in the grid.")
print()


depth = 0

while True:
    print(f"For Depth {depth}")
    if dfs(start, track, depth):
        break
    print()
    depth += 1

# path print

path = []
goal = end

while goal is not None:
    path.append(goal)
    for tr in track:
        if tr[0] == goal:
            goal = tr[1]
            break

path.reverse()
for pa in path:
    if pa != end:
        print(pa, end="->")
    else:
        print(pa)