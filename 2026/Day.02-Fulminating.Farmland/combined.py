from sys import stdin

def run_instructions(instructions):
    movement = 0
    for idx, instruction in enumerate(instructions):
        if idx == 0:
            waypoint = waypoints['r']
        else:
            waypoint = instructions[idx-1]
        
        distance = instruction-waypoint
        if distance <= 0:
            distance += 6
        movement+= distance
    return movement

waypoints = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

aoc_input = stdin.read().splitlines()

instructions = [waypoints[char] for line in aoc_input for char in line.strip()]
print(run_instructions(instructions))

waypoints['r'] = 6 # We want our starting point to be the largest value
instructions = [waypoints[char] for line in aoc_input for char in line.strip()]
instructions.sort(reverse=True)
print(run_instructions(instructions))
