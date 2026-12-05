from collections import Counter
from math import prod

with open("01.in", "r") as f:
    ids = [int(id) for id, _ in Counter(f.read().split()).most_common()]

print(prod(ids[:3]))
print(prod(ids[-3:]))