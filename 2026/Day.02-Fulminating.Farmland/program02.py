from sys import stdin

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

instructions = [waypoints.index(instruction) for instruction in stdin.read().splitlines()[0].strip()]
instructions.sort(reverse=True)

movement = 0
waypoint = waypoints.index('v')
for instruction in instructions:
    movement += ((instruction-waypoint-1)%len(waypoints))+1
    waypoint = instruction

print(movement)
