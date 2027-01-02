import heapq

graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 5), ('E', 3)],
    'C': [('E', 1)],
    'D': [('F', 2)],
    'E': [('F', 5)],
    'F': []
}

h = {
    'A': 7,
    'B': 6,
    'C': 5,
    'D': 2,
    'E': 4,
    'F': 0
}

def astar(start, goal):
    queue = [(h[start], 0, start, [start])]
    visited = {}

    while queue:
        f, cost, node, path = heapq.heappop(queue)

        if node == goal:
            return path, cost

        if node in visited and visited[node] <= cost:
            continue

        visited[node] = cost

        for neighbour, weight in graph[node]:
            new_cost = cost + weight
            new_f = new_cost + h[neighbour]

            heapq.heappush(
                queue,
                (new_f, new_cost, neighbour,
                 path + [neighbour])
            )

path, cost = astar('A', 'F')
print("Optimal Path:", path)
print("Total Cost:", cost)
