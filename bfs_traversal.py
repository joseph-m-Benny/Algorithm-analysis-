from collections import deque

graph = {
    'A': ['B', 'D'],
    'B': ['C', 'E', 'F'],
    'C': ['G'],
    'D': ['F'],
    'E': ['B', 'G'],
    'F': ['A', 'E'],
    'G': []
}

def bfs(start):
    visited = set()
    queue = deque([start])
    order = []

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.add(node)
            order.append(node)

            neighbors = sorted(graph[node])
            for n in neighbors:
                if n not in visited:
                    queue.append(n)

    return order

result = bfs('A')
print("BFS Traversal:", result)

with open("bfs_results.txt", "w") as f:
    f.write("BFS Traversal starting from A:\n")
    f.write(" -> ".join(result))
