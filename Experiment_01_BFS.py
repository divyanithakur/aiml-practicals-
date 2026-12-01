from collections import deque

graph = {
    "A": ["B", "C"], "B": ["D", "E"], "C": ["F", "G"],
    "D": [], "E": [], "F": [], "G": []
}

def bfs(graph, start):
    if start not in graph:
        print("Starting node does not exist.")
        return
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        print(node, end=" ")
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

if __name__ == "__main__":
    print("BFS Traversal:")
    bfs(graph, "A")
    print()
