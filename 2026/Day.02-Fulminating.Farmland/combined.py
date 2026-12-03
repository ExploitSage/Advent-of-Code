from sys import stdin

waypoints = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def run_instructions(instructions):
    global waypoints
    movement = 0
    waypoint = waypoints['r']
    for instruction in instructions:
        movement += ((instruction-waypoint-1)%6)+1
        waypoint = instruction
    return movement

aoc_input = stdin.read().splitlines()

instructions = [waypoints[char] for line in aoc_input for char in line.strip()]
print(run_instructions(instructions))

waypoints['r'] = 6 # We want our starting point to be the largest value
instructions = [waypoints[char] for line in aoc_input for char in line.strip()]
instructions.sort(reverse=True)
print(run_instructions(instructions))
