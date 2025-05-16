import itertools

# Check if a given permutation of queen positions is valid
def is_valid(queen_pos):
    n = len(queen_pos)
    for i in range(n):
        for j in range(i + 1, n):
            if abs(queen_pos[i] - queen_pos[j]) == abs(i - j):
                return False
    return True

# Generate all valid N-Queens solutions using permutations
def n_queens_solutions(n):
    solutions = []
    for perm in itertools.permutations(range(n)):
        if is_valid(perm):
            solutions.append(perm)
    return solutions

# Check if any two solutions are transposes of each other
def transpose_check(solutions):
    transposables = []
    for i in range(len(solutions)):
        for j in range(i + 1, len(solutions)):
            transpose = tuple(solutions[j].index(k) for k in range(len(solutions[j])))
            if solutions[i] == transpose:
                transposables.append((solutions[i], solutions[j]))
    return transposables

# Main function to run the code
def main():
    n = int(input("Enter the value of N for N-Queens: "))
    solutions = n_queens_solutions(n)
    print(f"\nTotal solutions found: {len(solutions)}\n")

    for idx, sol in enumerate(solutions, 1):
        print(f"Solution {idx}: {sol}")

    transposables = transpose_check(solutions)
    if transposables:
        print("\nTransposable solution pairs found:")
        for s1, s2 in transposables:
            print(f"{s1} <--> {s2}")
    else:
        print("\nNo transposable solution pairs found.")

# Entry point
if __name__ == "__main__":
    main()
