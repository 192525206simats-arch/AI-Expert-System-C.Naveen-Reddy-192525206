import heapq

graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 7), ('E', 3)],
    'C': [('E', 1)],
    'D': [('F', 2)],
    'E': [('F', 5)],
    'F': []
}

def ucs(start, goal):
    queue = [(0, start, [start])]
    visited = set()

    while queue:
        cost, node, path = heapq.heappop(queue)

        if node == goal:
            return path, cost

        if node not in visited:
            visited.add(node)

            for neighbour, weight in graph[node]:
                heapq.heappush(
                    queue,
                    (cost + weight, neighbour,
                     path + [neighbour])
                )

path, cost = ucs('A', 'F')
print("Path:", path)
print("Total Cost:", cost)
