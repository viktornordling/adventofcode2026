import math
from collections import deque

file = open("input.txt", "r")
lines = file.readlines()

adj = {}

for line in lines:
    parts = line.split('-')
    left = int(parts[0])
    right_parts = [int(x) for x in parts[1].split(',')]
    if left not in adj:
        adj[left] = set()
    for right in right_parts:
        adj[left].add(right)
        if right not in adj:
            adj[right] = set()
        adj[right].add(left)

all_nodes = set()
for key, value in adj.items():
    all_nodes.add(key)
    for v in value:
        all_nodes.add(v)

side = int(math.sqrt(len(all_nodes)))
print(f"Square is of size: {side}")

def bfs_shortest_distance(start, target):
    # Track visited nodes to prevent infinite loops in cyclic graphs
    visited = {start}
    # Queue stores tuples of (current_node, current_distance)
    queue = deque([(start, 0)])

    while queue:
        node, dist = queue.popleft()

        # First time we reach the target is guaranteed to be the shortest distance
        if node == target:
            return dist

        for neighbor in adj.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))

    return -1


def bfs_shortest_distance_with_path(start, target):
    # Track visited nodes to prevent infinite loops in cyclic graphs
    visited = {start}
    # Queue stores tuples of (current_node, current_distance)
    queue = deque([(start, 0, [])])

    while queue:
        node, dist, path = queue.popleft()

        # First time we reach the target is guaranteed to be the shortest distance
        if node == target:
            return dist, path

        for neighbor in adj.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1, path + [neighbor]))

    return -1


def find_dist(src, goal):
    dist = bfs_shortest_distance(src, goal)
    print(f"Distance from {src} to {goal} is {dist}")
    return dist


corners = list(filter(lambda x: len(adj[x]) == 2, adj.keys()))
top_left = corners[0]
same_side_corners = list(filter(lambda x: x != top_left and find_dist(top_left, x) == side - 1, corners))
print(f"Corners: {corners}")
print(f"Same side corners: {same_side_corners}")
sorted_adj = sorted(adj.items(), key=lambda x: x[0])
print(sorted_adj)

print("\n********* Printing matrix *********")
cur = top_left
goal = same_side_corners[0]
explored = set()
lines_printed = 0
line = 0

middle_line = []

node_to_pos = {}

for i in range(side):
    dist, path = bfs_shortest_distance_with_path(cur, goal)
    # print(cur, end=' ')
    items = [cur] + path
    print("".join(f"{str(item):<8}" for item in items))
    for index, item in enumerate(items):
        node_to_pos[item] = (index, line)
    if line == side // 2:
        middle_line = items
    lines_printed += 1
    # print(f"Length of path is {len(path)}")
    explored.add(cur)
    for node in path:
        explored.add(node)
    print()
    if i < side - 1:
        rem = list(filter(lambda x: x not in explored, adj[cur]))
        # print(f"rem from cur is {rem}")
        cur = list(filter(lambda x: x not in explored, adj[cur]))[0]
        remgoal = list(filter(lambda x: x not in explored, adj[goal]))
        # print(f"rem from cur is {remgoal}")
        goal = list(filter(lambda x: x not in explored, adj[goal]))[0]
    line += 1
print(f"Printed {lines_printed} lines, saw {len(explored)} nodes. Total nodes = {len(all_nodes)}. Max node is {max(all_nodes)}")
print(f"Middle line: {middle_line}")
print(f"Part 1: {middle_line[len(middle_line) // 2]}")

print(f"node_to_pos: {node_to_pos}")

node_1_pos = (11, 20)
node_2_pos = (10, 22)
node_3_pos = (12, 20)
pos_to_print = 7

rnode_1_pos = (47, 30)
rnode_2_pos = (29, 59)
rnode_3_pos = (56, 35)
rpos_to_print = 2026


def pin_and_print_pos(node_1_pos, node_2_pos, node_3_pos, pos_to_print):
    real_node_1_pos = node_to_pos[1]
    xoffset = node_1_pos[0] - real_node_1_pos[0]
    yoffset = node_1_pos[1] - real_node_1_pos[1]
    for node, pos in node_to_pos.items():
        node_to_pos[node] = pos[0] + xoffset, pos[1] + yoffset
    print(f"Node 1 is at: {node_to_pos[1]}")
    print(f"Node 2 is at: {node_to_pos[2]}")
    print(f"Node 3 is at: {node_to_pos[3]}")
    print(f"Node {pos_to_print} is at: {node_to_pos[pos_to_print]}")


# pin_and_print_pos(node_1_pos, node_2_pos, node_3_pos, 7)
pin_and_print_pos(rnode_1_pos, rnode_2_pos, rnode_3_pos, 2026)
