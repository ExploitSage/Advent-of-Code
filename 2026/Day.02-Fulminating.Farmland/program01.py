from sys import stdin

waypoints = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

instructions = [waypoints[instruction] for instruction in stdin.read().splitlines()[0].strip()]

movement = 0
waypoint = waypoints['r']
for instruction in instructions:
    movement += ((instruction-waypoint-1)%len(waypoints))+1
    waypoint = instruction

print(movement)
