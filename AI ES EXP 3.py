monkey = "door"
box = "corner"
banana = "ceiling"
climbed = False
obtained = False

print("Initial Position:")
print("Monkey:", monkey)
print("Box:", box)

# Move towards box
monkey = "corner"
print("1. Monkey moves towards the box")

# Push box below bananas
box = "below bananas"
monkey = "below bananas"
print("2. Monkey pushes the box below bananas")

# Climb onto box
climbed = True
print("3. Monkey climbs onto the box")

# Grab bananas
if climbed:
    obtained = True
    print("4. Monkey grabs the bananas")

if obtained:
    print("Goal Achieved: Monkey obtained bananas!")
