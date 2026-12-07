from sys import stdin

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

def run_instructions(instructions: list[int], start: int) -> int:
    global waypoints
    movement = 0
    waypoint = start
    for instruction in instructions:
        movement += ((instruction-waypoint-1)%len(waypoints))+1
        waypoint = instruction
    return movement

instructions = [waypoints.index(instruction) for instruction in stdin.read().splitlines()[0].strip()]
print(run_instructions(instructions, waypoints.index('r')))

instructions.sort(reverse=True)
print(run_instructions(instructions, waypoints.index('v')))
