# Define the adjacency list based on the map
adjacency_list = {
    'Western Australia': ['Northern Territory', 'South Australia'],
    'Northern Territory': ['Western Australia', 'South Australia', 'Queensland'],
    'South Australia': ['Western Australia', 'Northern Territory', 'Queensland', 'New South Wales', 'Victoria'],
    'Queensland': ['Northern Territory', 'South Australia', 'New South Wales'],
    'New South Wales': ['Queensland', 'South Australia', 'Victoria'],
    'Victoria': ['South Australia', 'New South Wales'],
    'Tasmania': []  # No land borders
}

# Define a list of colors to use
colors = ['Red', 'Green', 'Blue', 'Yellow', 'Orange']

# Greedy coloring algorithm
def greedy_coloring(graph):
    color_map = {}  # Dictionary to store color assigned to each region
    for node in graph:
        # Collect colors of neighboring regions
        neighbor_colors = {color_map[neighbor] for neighbor in graph[node] if neighbor in color_map}
        # Assign the lowest-numbered color that isn't taken
        for color in colors:
            if color not in neighbor_colors:
                color_map[node] = color
                break
    return color_map

# Apply the coloring algorithm
coloring_result = greedy_coloring(adjacency_list)

# Print the result
print("Graph Coloring of Australian States and Territories:\n")
for state, color in coloring_result.items():
    print(f"{state}: {color}")
