import heapq

# Weighted graph and heuristic values from the Assignment 2 worked example.
graph = {
    "A": {"B": 2, "E": 3},
    "B": {"C": 1, "G": 9},
    "C": {}, "E": {"D": 6}, "D": {"G": 1}, "G": {}
}
heuristic = {"A": 11, "B": 6, "C": 99, "E": 6, "D": 1, "G": 0}

def a_star(graph, start, goal, h):
    open_list = [(h[start], 0, start)]  # (f, g, node)
    came_from = {}
    g_score = {node: float("inf") for node in graph}
    g_score[start] = 0
    closed = set()

    while open_list:
        f, current_g, current = heapq.heappop(open_list)
        if current in closed:
            continue
        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            path.reverse()
            return path, current_g

        closed.add(current)
        for neighbour, edge_cost in graph[current].items():
            tentative_g = current_g + edge_cost
            if tentative_g < g_score[neighbour]:
                g_score[neighbour] = tentative_g
                came_from[neighbour] = current
                heapq.heappush(
                    open_list,
                    (tentative_g + h[neighbour], tentative_g, neighbour)
                )
    return None, float("inf")

if __name__ == "__main__":
    path, cost = a_star(graph, "A", "G", heuristic)
    print("Optimal path:", " -> ".join(path) if path else "No path found")
    print("Total path cost:", cost)
