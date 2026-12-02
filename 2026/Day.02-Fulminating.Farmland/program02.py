from sys import stdin

waypoints = {
    'r': 6, # We start at R so we want it highest value
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}
movement = 0

instructions = [waypoints[char] for line in stdin.read().splitlines() for char in line.strip()]
instructions.sort(reverse=True)

for idx, instruction in enumerate(instructions):
    if idx == 0:
        waypoint = waypoints['r']
    else:
        waypoint = instructions[idx-1]
    
    distance = instruction-waypoint
    if distance <= 0:
        distance += 6
    movement+= distance

print(movement)
