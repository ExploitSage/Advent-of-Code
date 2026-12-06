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
last_start = None

for y in range(width):
    line = []
    if last_start == None:
        line.append(corners.pop())
    else:
        for conn in lights[last_start]:
            if conn not in edges and conn not in corners:
                continue
            line.append(conn)
            edges.discard(conn)
            corners.discard(conn)
            break
    
    for x in range(1,width):
        for conn in lights[line[x-1]]:
            if y == 0:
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
    last_start = line[0]

print(grid[width//2][width//2])

# Part 2

anchors = {
    1: (47,30),
    2: (29,59),
    3: (56,35)
}

deltas = {
    2: (anchors[2][0]-anchors[1][0], anchors[2][1]-anchors[1][1]),
    3: (anchors[3][0]-anchors[2][0], anchors[3][1]-anchors[2][1]),
    1: (anchors[1][0]-anchors[3][0], anchors[1][1]-anchors[3][1]),
}

origin = (0,0)

for i in range(8):
    pos = None
    for y in range(width):
        for x in range(width):
            if grid[y][x] == 1:
                pos = (x,y)
                break
        if pos != None:
            break
    
    pos2 = (pos[0]+deltas[2][0],pos[1]+deltas[2][1])
    pos3 = (pos2[0]+deltas[3][0],pos2[1]+deltas[3][1])
    pos1 = (pos3[0]+deltas[1][0],pos3[1]+deltas[1][1])
    
    try:
        if grid[pos2[1]][pos2[0]] == 2 \
          and grid[pos3[1]][pos3[0]] == 3 \
          and grid[pos1[1]][pos1[0]] == 1:
            origin = (anchors[1][0]-pos[0], anchors[1][1]-pos[1])
            break
    except IndexError:
        # Out of Bound, clearly not solution
        pass
    
    if i%2 == 0:
        grid = list(reversed(grid))
    else:
        grid = [list(reversed(row)) for row in grid]
    
    if i == 3: # Halfway there... Woah... Living on Prayer...
        grid = [list(i) for i in zip(*grid)]

for y in range(width):
    for x in range(width):
        if grid[y][x] == 2026:
            print(f"{x+origin[0]},{y+origin[1]}")
            exit()
