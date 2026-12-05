from sys import stdin

def parse_button(b: str):
    if 'bksp' in b:
        return lambda v: int(str(v)[:-1]) if v > 9 else 0
    elif 'oct' in b:
        return lambda v: int(f"{v:o}")
    elif '->' in b:
        return lambda v: int(str(v).replace(b[1], b[4]))
    elif '/' in b:
        return lambda v: v//int(b[2])
    elif '*' in b:
        return lambda v: v*int(b[2])
    else:
        return lambda v: int(str(v)+b[1])

buttons = [parse_button(button) for button in stdin.read().splitlines()[0].split(' ')]


values = set()

for button1 in buttons:
    for button2 in buttons:
        for button3 in buttons:
            values.add(button3(button2(button1(0))))
print(sum(values))


values = set()
search = [0]

while len(search) > 0:
    start_value = search.pop()
    for button in buttons:
        new_value = button(start_value)
        if new_value > 9999 or new_value in values:
            continue
        values.add(new_value)
        search.append(new_value)
print(sum(values))
