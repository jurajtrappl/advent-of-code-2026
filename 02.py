from collections import Counter
from itertools import pairwise

with open("02.in", "r") as f:
    robot_program = "r" + f.readline().strip()

COLORS = "roygbv"
distances = {
    (c1, c2): (j - i - 1) % 6 + 1
    for i, c1 in enumerate(COLORS)
    for j, c2 in enumerate(COLORS)
}

def calculate_distance(program):
    return sum(distances[pair] for pair in pairwise(program))

print(calculate_distance(robot_program))

instructions_counts = Counter(robot_program)
farthest_program = "".join(c * instructions_counts[c] for c in "rvbgyo")

print(calculate_distance(farthest_program))