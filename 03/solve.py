file = open("input.txt", "r")

lines = file.readlines()
total = 0

cells = {}
rows = len(lines)
cols = len(lines[0]) - 1

print(f"rows: {rows}")
print(f"cols: {cols}")

for y in range(rows):
    line = lines[y]
    for x in range(cols):
        cur = line[x]
        cells[(x, y)] = cur

tree_positions = set()
for pos, value in cells.items():
    if value == '#':
        tree_positions.add(pos)

print(tree_positions)

def get_cell(x, y):
    if x < 0 or x >= cols or y < 0 or y >= rows:
        return '.'
    return cells[(x, y)]


def print_cells(rows, cols):
    for y in range(rows):
        for x in range(cols):
            cur = cells[(x, y)]
            print(cur + " ", end="")
        print()


def find_above_below(x, y, up_left, up_right, down_left, down_right):
    ul = get_cell(x - 1, y - 1).lower()
    ur = get_cell(x + 1, y - 1).lower()
    dl = get_cell(x - 1, y + 1).lower()
    dr = get_cell(x + 1, y + 1).lower()
    if up_left == ul and up_right == ur and down_left == dl and down_right == dr:
        return 1
    return 0

def find_squares_from(x, y):
    squares = 0
    for inc in range(1, cols - x):
        if y + inc >= rows:
            break
        if get_cell(x + inc, y) == '#' and get_cell(x, y + inc) == '#' and get_cell(x + inc, y + inc) == '#':
            squares += 1
    return squares

def find_squares():
    tot_squares = 0
    for x in range(cols):
        for y in range(rows):
            if cells[(x, y)] == '#':
                tot_squares += find_squares_from(x, y)
    print(f"Part 1: {tot_squares}")

def find_squares_with_rotation():
    """
    for each tree, look at all other trees and find the x and y offset
    # then look for 3 other trees at offsets where x and y are flipped.
    # if we find those, we have found a square
    """
    found_squares = set()
    for tree1 in tree_positions:
        for tree2 in tree_positions:
            if tree1 == tree2:
                continue
            square = find_square_from_pair(tree1, tree2)
            if square and square not in found_squares:
                found_squares.add(square)
    print(f"Part 2: {len(found_squares)}")

def find_square_from_pair(tree1, tree2):
    xdiff = abs(tree1[0] - tree2[0])
    ydiff = abs(tree1[1] - tree2[1])
    # starting from the top tree in this square, we should find another
    # tree at (tree1.x + xdiff, tree1.y + ydiff) => tree2
    #         (tree1.x - ydiff, tree1.y + xdiff) => tree3
    #         (tree3.x + xdiff, tree3.y + ydiff) => tree4
    tree2 = (tree1[0] + xdiff, tree1[1] + ydiff)
    tree3 = (tree1[0] - ydiff, tree1[1] + xdiff)
    tree4 = (tree3[0] + xdiff, tree3[1] + ydiff)
    if tree2 in tree_positions and tree3 in tree_positions and tree4 in tree_positions:
        # print(f"Found tree in positions: {tree1}, {tree2}, {tree3}, {tree4}")
        trees = [tree1, tree2, tree3, tree4]
        return str(sorted(trees))
    return None


find_squares_with_rotation()

# def find_toilet_paper_around(x, y):
#     if cells[(x, y)] != "@":
#         return 5
#     dirs = [(-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (-1, -1), (-1, 1), (1, -1)]
#
#     toilet_papers_found = 0
#     for dir in dirs:
#         pos = (x + dir[0], y + dir[1])
#         cur_char = get_cell(pos[0], pos[1])
#         if cur_char == "@":
#             toilet_papers_found += 1
#     return toilet_papers_found

# print_cells(rows, cols)

# possible = 0
# for y in range(rows):
#     line = lines[y]
#     for x in range(cols):
#         current = get_cell(x, y)
#         papers = find_toilet_paper_around(x, y)
#         if papers < 4:
#             possible += 1
#
# print("Part 1: ", possible)
#
# total_removed = 0
#
#
# def remove_all_removable():
#     removable = []
#     for y in range(rows):
#         for x in range(cols):
#             papers = find_toilet_paper_around(x, y)
#             if papers < 4:
#                 removable.append((x, y))
#     print("removable: ", removable, " num = ", len(removable))
#     for rem in removable:
#         cells[(rem[0], rem[1])] = "."
#     return len(removable)
#
#
# can_remove = True
#
# while can_remove:
#     num_removed = remove_all_removable()
#     print("removed: ", num_removed)
#     total_removed += num_removed
#     if num_removed == 0:
#         can_remove = False
#
# print("Part 2: ", total_removed)
