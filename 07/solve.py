from functools import cache

file = open("input.txt", "r")


class TreeNode:
    def __init__(self, pos, left=None, right=None):
        self.pos = pos
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode(value={self.pos})"


lines = file.readlines()

total = 0
cells = {}
nodes = {}
rows = len(lines)
cols = len(lines[0]) - 1

start = None

for y in range(rows):
    line = lines[y]
    for x in range(cols):
        curc = line[x]
        cells[(x, y)] = curc
        if curc == 'S':
            start = (x, y)


beam_stack = []
beam_stack.append(start)


def print_cells():
    for y in range(rows):
        for x in range(cols):
            cur = cells[(x, y)]
            print(cur, end="")
        print()


def get_cell(x, y):
    res = cells.get((x, y), '-')
    return res


root_node = None
splits = 0
beam_set = set()
while beam_stack:
    cur = beam_stack.pop()
    # print(f"cur = {cur}, rows = {rows}, cols = {cols}")
    while cur[0] < rows and get_cell(cur[0], cur[1] + 1) == '.':
        cur = (cur[0], cur[1] + 1)
        cells[cur] = '|'
    if get_cell(cur[0], cur[1] + 1) == '^':
        if root_node is None:
            root_pos = (cur[0], cur[1] + 1)
            root_node = TreeNode(root_pos)
        new1 = (cur[0] + 1, cur[1] + 1)
        new2 = (cur[0] - 1, cur[1] + 1)
        if new1 not in beam_set:
            beam_stack.append(new1)
            beam_set.add(new1)
        if new2 not in beam_set:
            beam_stack.append(new2)
            beam_set.add(new2)
        splits += 1
    # print_cells()
    # print(f"splits = {splits}")

print("Part 1:", splits)


@cache
def count_paths_in_binary_tree(root):
    if root is None:
        return 1
    return count_paths_in_binary_tree(root.left) + count_paths_in_binary_tree(root.right)


@cache
def build_tree_recursive(node: TreeNode, is_left):
    beam_pos = node.pos
    if is_left:
        cur = (beam_pos[0] - 1, beam_pos[1])
    else:
        cur = (beam_pos[0] + 1, beam_pos[1])
    while cur[0] < rows and get_cell(cur[0], cur[1]) == '.' or cur[0] < rows and get_cell(cur[0], cur[1]) == '|':
        cur = (cur[0], cur[1] + 1)
    if get_cell(cur[0], cur[1]) == '^':
        next_beam_pos = cur
        if next_beam_pos in nodes:
            next_node = nodes[next_beam_pos]
        else:
            next_node = TreeNode(next_beam_pos)
            nodes[next_beam_pos] = next_node
        if is_left:
            node.left = next_node
        else:
            node.right = next_node
        build_tree_recursive(next_node, True)
        build_tree_recursive(next_node, False)


build_tree_recursive(root_node, True)
build_tree_recursive(root_node, False)
print(f"root->left = {root_node.left}")
print(f"root->right = {root_node.right}")

# test_root = nodes[(4, 8)]
paths = count_paths_in_binary_tree(root_node)
print("Part 2:", paths)
