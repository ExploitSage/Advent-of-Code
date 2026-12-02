from sys import stdin
from math import prod
from collections import Counter

values = [int(line) for line in stdin.read().splitlines()]
sorted_counts = [k for k,v in Counter(values).most_common()]
print(prod(sorted_counts[:3]))
print(prod(sorted_counts[-3:]))