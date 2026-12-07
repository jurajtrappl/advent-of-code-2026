from collections import defaultdict, deque

FIXED = { "1": (47, 30), "2": (29, 59), "3": (56, 35) }
TARGET = "2026"

with open("06.in", "r") as f:
    edges = [line.strip() for line in f.readlines()]

graph = defaultdict(list)
for edge in edges:
    node, neighbours = edge.split("-")
    for neighbour in neighbours.split(","):
        graph[node].append(neighbour)
        graph[neighbour].append(node)

def bfs(start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph[node]:
            if neighbour not in dist:
                dist[neighbour] = dist[node] + 1
                queue.append(neighbour)
    return dist

# corners are vertices with exactly 2 edges
corners = [node for node in graph.keys() if len(graph[node]) == 2]
distances = [bfs(corner) for corner in corners]
# middle is the point which is equidistant from corners
middle = [node for node in graph if len({dist[node] for dist in distances}) == 1]
print(middle)

# previous part gave us distances from corners to all nodes
# based on the distance from two adjacent corners we can calculate a position of a light in the grid
# there are 4 * 2 (diagonal one doesnt count) options of how to choose adjacent vertices as corners
# we are given 3 fixed positions of lights and that is sufficient to find which orientation of grid we have

# lets assume that A and B are the top left and the top right corners, respectively
# let dA be the distance from a light to A, dB be the distance from a light to B
# the distance from A to B is n - 1 and from the triangle inequality we know that dA + dB >= n - 1

# if we imagine a tuple of (dA, dB) for each light in a grid
# row position calculation can be derived from the following
# dA = row + column (we move by row down, by column to the right)
# dB = row + (n - 1) - column (we move by row up, by (n - 1) - column to the right)
# dA + dB = (n - 1) + 2 * row
# row = (dA + dB - (n - 1)) // 2

# now we know the row, dB can give us column now
# column = (n - 1) + row - dB

def position(node, a, b):
    da, db = distances[a][node], distances[b][node]
    side = distances[a][b]
    row = (da + db - side) // 2
    col = side + row - db
    return row, col

distances = {corner: bfs(corner) for corner in corners}
for a in corners:
    side = min(distances[a][corner] for corner in corners if corner != a)
    for b in corners:
        if distances[a][b] != side:
            continue
        offsets = set()
        for node, (x, y) in FIXED.items():
            row, column = position(node, a, b)
            offsets.add((x - row, y - column))
        if len(offsets) == 1:
            dx, dy = offsets.pop()
            row, column = position(TARGET, a, b)
            print(f"{row + dx},{column + dy}")
