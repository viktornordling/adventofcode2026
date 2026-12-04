from collections import Counter

file = open("input.txt", "r")

lines = file.readlines()
line = lines[0]

total_steps = 0
cur_pos = 0
colors = "roygbv"

def steps_from_current_position_to_next(cur_pos, color):
    steps = 1
    cur = cur_pos + 1
    while colors[cur % 6] != color:
        # print(f"Current color = {colors[cur % 6]}, looking for {color}")
        steps += 1
        cur = cur + 1
    return steps

for color in line:
    print(f"Current color = {color}")
    steps = steps_from_current_position_to_next(cur_pos, color)
    total_steps += steps
    cur_pos = cur_pos + steps

print(f"Part 1: {total_steps}")

# Takes current position and returns the optimal color to use (the one that requires the most steps),
# but only if moves has > 0 instructions left of that color.
def find_optimal_color_to_use(cur_pos, moves):
    # print(f"Current pos = {cur_pos}")
    cur_col = colors[cur_pos % 6]
    found = False
    while not found:
        # print(f"Available moves for color {cur_col} = {moves[cur_col]}")
        if moves[cur_col] > 0:
            return cur_col
        else:
            # print(f"No available moves for color {cur_col} = {moves[cur_col]}")
            cur_index = colors.index(cur_col)
            cur_col = colors[(cur_index - 1) % 6]
            # print(f"cur_index = {cur_index}, new cur_col = {cur_col}")
    return None


line = sorted(line)
counts = Counter(line)
moves = len(line)
cur_moves = 0
cur_pos = 0
total_steps = 0
while cur_moves < moves:
    color_to_use = find_optimal_color_to_use(cur_pos, counts)
    print(f"Using color = {color_to_use}")
    counts[color_to_use] -= 1
    steps = steps_from_current_position_to_next(cur_pos, color_to_use)
    total_steps += steps
    cur_pos = cur_pos + steps
    cur_moves += 1

print(f"Part 2: {total_steps}")