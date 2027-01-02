from collections import deque

def water_jug():
    capacity_a = 4
    capacity_b = 3
    start = (0, 0)
    goal = 2

    queue = deque([(start, [])])
    visited = set()

    while queue:
        (a, b), path = queue.popleft()

        if (a, b) in visited:
            continue

        visited.add((a, b))
        path = path + [(a, b)]

        if a == goal or b == goal:
            return path

        states = [
            (capacity_a, b),
            (a, capacity_b),
            (0, b),
            (a, 0),
            (a - min(a, capacity_b-b),
             b + min(a, capacity_b-b)),
            (a + min(b, capacity_a-a),
             b - min(b, capacity_a-a))
        ]

        for state in states:
            if state not in visited:
                queue.append((state, path))

    return None

solution = water_jug()

for step in solution:
    print(step)
