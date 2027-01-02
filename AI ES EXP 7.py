rooms = {
    'A': 'Unknown',
    'B': 'Unknown',
    'C': 'Unknown'
}

environment = {
    'A': 'Empty',
    'B': 'Obstacle',
    'C': 'Goal'
}

current = 'A'

while current != 'C':
    rooms[current] = environment[current]
    print("Current Room:", current)

    if current == 'A':
        print("Moving to Room B")
        current = 'B'

    elif current == 'B':
        print("Obstacle detected")
        print("Moving to Room C")
        current = 'C'

rooms[current] = environment[current]
print("Goal Found at:", current)
