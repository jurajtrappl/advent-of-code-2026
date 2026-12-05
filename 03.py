from itertools import combinations

with open("03.in", "r") as f:
    forest = [line.strip() for line in f.readlines()]
    
TREE = "#"
R, C = len(forest), len(forest[0])

trees = [
    (r, c)
    for r, row in enumerate(forest)
    for c, ch in enumerate(row)
    if ch == TREE
]
tree_set = set(trees)

squares, rotated_squares = 0, 0
for ((r1,c1), (r2,c2)) in combinations(trees, 2):
    dr, dc = r2 - r1, c2 - c1
    if (r1 + dc, c1 - dr) in tree_set and (r2 + dc, c2 - dr) in tree_set:
        rotated_squares += 1
        if dr == 0:
            squares += 1

print(squares)
print(rotated_squares // 2)