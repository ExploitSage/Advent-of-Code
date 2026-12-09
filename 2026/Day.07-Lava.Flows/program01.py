from sys import stdin

def parse_location(l: list[str]) -> dict:
    if 'at' in l:
        return {
            'type': 'p',
            'position': tuple([int(v) for v in l[-1].split(',')])
        }
    if 'from' in l:
        return {
            'type': 'r',
            'point': l[-1],
            'delta': tuple([int(v) for v in l[1].split(',')])
        }
    if 'between' in l:
        return {
            'type': 'm',
            'points': [l[2], l[4]]
        }
    return None


locations = {l[0]: parse_location(l[1:]) for line in stdin.read().splitlines() for l in [line.split(' ')]}

known = set()
known_points = dict()
path = ['SHOVEL']
needed = set(path)
search = list(path)

while len(search) > 0:
    name = search.pop(0)
    location = locations[name]

    if location['type'] == 'p':
        if name not in known:
            known_points[name] = location['position']
            known.add(name)
        continue

    if location['type'] == 'r':
        points = [location['point']]
    if location['type'] == 'm':
        points = location['points']

    for point in points:
        path.append(point)
        if point not in known and point not in needed:
            needed.add(point)
            search.append(point)

for name in reversed(path):
    if name in known:
        continue

    location = locations[name]

    if location['type'] == 'r':
        point_location = known_points[location['point']]
        known_points[name] = (point_location[0]+location['delta'][0],point_location[1]+location['delta'][1])
        known.add(name)
    
    if location['type'] == 'm':
        point1_loc = known_points[location['points'][0]]
        point2_loc = known_points[location['points'][1]]
        known_points[name] = ((point1_loc[0]+point2_loc[0])//2,(point1_loc[1]+point2_loc[1])//2)
        known.add(name)

print(f"{known_points['SHOVEL'][0]},{known_points['SHOVEL'][1]}")
