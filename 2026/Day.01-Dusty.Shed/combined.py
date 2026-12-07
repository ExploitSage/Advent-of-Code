from sys import stdin
from math import prod

counts = dict()

for line in stdin:
    if line.strip() != "":
        value = int(line.strip())
        if value not in counts:
            counts[value] = 0
        counts[value] += 1

keys = sorted(counts, key=counts.get, reverse=True)

print(prod(keys[:3]))
print(prod(keys[-3:]))
