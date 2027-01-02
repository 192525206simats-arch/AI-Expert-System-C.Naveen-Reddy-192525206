def smart_home(temp, light, motion, smoke):

    if temp > 30:
        print("Fan/AC: ON")
    else:
        print("Fan/AC: OFF")

    if light == "dark":
        print("Lights: ON")
    else:
        print("Lights: OFF")

    if motion == "yes":
        print("Human detected")
    else:
        print("No human detected")

    if smoke == "yes":
        print("WARNING! Fire alarm ON")
    else:
        print("Smoke not detected")


# Input
temperature = 32
light = "dark"
motion = "yes"
smoke = "no"

smart_home(temperature, light, motion, smoke)
