file = open("input.txt", "r")

lines = file.readlines()

def try_instruction_of_length_i(line, i):
    line = line.strip()
    instruction = list(line[0:i])
    index = 0
    full_line = ""
    while index < len(line):
        if index >= len(full_line):
            full_line += str.join('', instruction)
        if full_line[index] == line[index] or line[index] == '?':
            # this is fine, continue
            index += 1
            continue
        if full_line[index] == '?' and line[index] != '?':
            instruction[index % len(instruction)] = line[index]
            index += 1
        elif full_line[index] != '?' and line[index] != '?':
            # print(f"full_line has a {full_line[index]} in position {index}, but input line has a {line[index]}, this won't work")
            return -1
    # We reached the end, so this must've worked
    # print(f"Found instruction that works: {str.join('', instruction)}, full line: {full_line}")
    return len(instruction)

def find_fewest_instructions_to_print(line):
    for i in range(1, len(line) + 1):
        length = try_instruction_of_length_i(line, i)
        if length > 0:
            # print(f"Found shortest instruction of length {length} for line {line}")
            return length
    return -1

tot = 0
# print("Num lines: ", len(lines))
for line in lines:
    print(f"Finding fewest instructions to print: {line.strip()}")
    res = find_fewest_instructions_to_print(line)
    if res == -1:
        print("FAILED finding fewest instructions to print")
    print(f"Found fewest instructions to print: {res}")
    tot += res

print("Part 1", tot)

part_2_line = ""
for line in lines:
    part_2_line += line.strip()
print(f"Finding fewest instructions to print: {part_2_line.strip()}")
res = find_fewest_instructions_to_print(part_2_line)
print(f"Part 2: {res}")