
import heapq

# Graph representation: edge costs between connected nodes
graph = {
    'A': {'B': 2, 'E': 3},
    'B': {'A': 2, 'C': 1, 'G': 9},
    'C': {'B': 1},
    'E': {'A': 3, 'D': 6},
    'D': {'E': 6, 'G': 1},
    'G': {'B': 9, 'D': 1}
}

# Heuristic values given in the assignment
heuristic = {
    'A': 11,
    'B': 6,
    'C': 99,
    'D': 1,
    'E': 7,
    'G': 0
}


def a_star(start, goal):
    # Priority queue stores (f-cost, current node)
    open_list = [(heuristic[start], start)]

    # Best known cost from start to each node
    g_cost = {start: 0}

    # Parent of each node for reconstructing the path
    parent = {}

    # Closed set contains explored nodes
    closed = set()

    while open_list:
        f, current = heapq.heappop(open_list)

        # Ignore outdated queue entries
        if current in closed:
            continue

        print(
            f"Visiting: {current}, "
            f"g(n) = {g_cost[current]}, "
            f"h(n) = {heuristic[current]}, "
            f"f(n) = {g_cost[current] + heuristic[current]}"
        )

        # Goal reached
        if current == goal:
            path = []
            node = goal

            while node in parent:
                path.append(node)
                node = parent[node]

            path.append(start)
            path.reverse()

            return path, g_cost[goal]

        closed.add(current)

        # Explore neighboring nodes
        for neighbor, edge_cost in graph[current].items():
            if neighbor in closed:
                continue

            tentative_g = g_cost[current] + edge_cost

            if tentative_g < g_cost.get(neighbor, float('inf')):
                g_cost[neighbor] = tentative_g
                parent[neighbor] = current

                f_cost = tentative_g + heuristic[neighbor]
                heapq.heappush(open_list, (f_cost, neighbor))

    return None, float('inf')


# Main program
start_node = 'A'
goal_node = 'G'

path, cost = a_star(start_node, goal_node)

print("\n--- A* Algorithm Result ---")

if path:
    print("Start node:", start_node)
    print("Goal node:", goal_node)
    print("Optimal path:", " -> ".join(path))
    print("Total path cost:", cost)
else:
    print("No path exists between the start and goal nodes.")
