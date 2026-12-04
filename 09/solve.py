import math

file = open("input.txt", "r")

lines = file.readlines()

corners = []
for line in lines:
    parts = line.split(',')
    x = int(parts[0])
    y = int(parts[1])
    corners.append((x, y))


def calc_area(corner1, corner2):
    rows = abs(corner1[1] - corner2[1])
    cols = abs(corner1[0] - corner2[0])
    return (rows + 1) * (cols + 1)


def part_1():
    max_area = 0
    for i, corner1 in enumerate(corners):
        for j in range(i + 1, len(corners)):
            corner2 = corners[j]
            area = calc_area(corner1, corner2)
            if area > max_area:
                max_area = area
    print("Part 1:", max_area)


part_1()


# Part 2
def print_grid(grid):
    min_x = math.inf
    min_y = math.inf
    max_x = -math.inf
    max_y = -math.inf
    for corner in grid:
        x, y = corner
        if x < min_x:
            min_x = x
        if y < min_y:
            min_y = y
        if x > max_x:
            max_x = x
        if y > max_y:
            max_y = y
    for y in range(min_y, max_y + 1):
        for x in range(min_x, max_x + 1):
            cur = '.'
            if (x, y) in grid:
                cur = grid[(x, y)]
            print(cur + " ", end="")
        print()


def fill_green(start, end, grid):
    print("Filling green between {} and {}".format(start, end))
    grid[start] = '#'
    grid[end] = '#'
    if start[0] == end[0]:
        # points have same x, fill along y
        start_y = start[1] + 1
        end_y = end[1] - 1
        step = 1
        if start_y > end_y:
            step = -1
            start_y -= 2
            end_y += 2
        for i in range(start_y, end_y + step, step):
            grid[(start[0], i)] = 'X'
    elif start[1] == end[1]:
        # points have same y, fill along x
        start_x = start[0] + 1
        end_x = end[0] - 1
        step = 1
        if start_x > end_x:
            step = -1
            start_x -= 2
            end_x += 2
        for i in range(start_x, end_x + step, step):
            grid[(i, start[1])] = 'X'


def part_2():
    grid = {}
    for i, corner1 in enumerate(corners):
        if i < len(corners) - 1:
            fill_green(corners[i], corners[i + 1], grid)
        elif i == len(corners) - 1:
            fill_green(corners[i], corners[0], grid)
    # print_grid(grid)



part_2()
