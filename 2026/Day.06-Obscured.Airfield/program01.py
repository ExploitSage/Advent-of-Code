from sys import stdin

aoc_input = [line.strip() for line in stdin.read().splitlines()]

lights = {}
for line in aoc_input:
    components = line.split("-")
    light = int(components[0])
    connections = [int(connection) for connection in components[1].split(',')]

    if light not in lights:
        lights[light] = set()
    lights[light].update(connections)

    for connection in connections:
        if connection not in lights:
            lights[connection] = set()
        lights[connection].add(light)


grid = []
corners = set([light for light,conn in lights.items() if len(conn) == 2])
edges = set([light for light,conn in lights.items() if len(conn) == 3])
width = len(edges)//4+2 # math.sqrt(len(lights))

for y in range(width):
    line = []
    for x in range(width):
        if x == 0:
            if y == 0:
                line.append(corners.pop())
                continue
            previous = grid[y-1][0]
        else:
            previous = line[x-1]
        
        for conn in lights[previous]:
            if y == 0 or x == 0:
                if conn not in edges and conn not in corners:
                    continue
            else:
                if conn not in lights[grid[y-1][x]] or conn == grid[y-1][x-1]:
                    continue
            line.append(conn)
            edges.discard(conn)
            corners.discard(conn)
            break
    grid.append(line)

print(grid[width//2][width//2])
