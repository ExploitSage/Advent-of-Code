from sys import stdin

waypoints = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def run_instructions(instructions: list[int], start: int) -> int:
    global waypoints
    movement = 0
    waypoint = start
    for instruction in instructions:
        movement += ((instruction-waypoint-1)%len(waypoints))+1
        waypoint = instruction
    return movement

instructions = [waypoints[instruction] for instruction in stdin.read().splitlines()[0].strip()]
print(run_instructions(instructions, waypoints['r']))

instructions.sort(reverse=True)
print(run_instructions(instructions, waypoints['v']))
