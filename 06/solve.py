file = open("input.txt", "r")

lines = file.readlines()
total = 0
all_nums = []
all_nums_as_strs = {}
row = 0
# for line in lines[:-1]:
#     nums = []
#     print(f"Handling line: {line}")
#     col = 0
#     for num in line.strip().split(" "):
#         if not num.isdigit():
#             continue
#         print(f"Handling num: {num}")
#         nums.append(int(num))
#         all_nums_as_strs[(row, col)] = num
#         col += 1
#     all_nums.append(nums)
#     row += 1
#
# last_line = lines[-1]
# syms = last_line.split(" ")
# all_syms = []
# for sym in syms:
#     if sym == '*':
#         all_syms.append(sym)
#     elif sym == '+':
#         all_syms.append(sym)
#
rows = len(lines) - 1
cols = 0
for line in lines:
    cols = max(cols, len(line))
#
# for col in range(0, cols):
#     op = all_syms[col]
#     print(f"Op = {op}")
#     sum = 0
#     prod = 1
#     if op == '+':
#         for nums in all_nums:
#             sum += nums[col]
#     elif op == '*':
#         for nums in all_nums:
#             prod *= nums[col]
#     print(f"Sum: {sum}")
#     print(f"Product: {prod}")
#     if op == '*':
#         total += prod
#     else:
#         total += sum

print(f"Day 1: {total}")


def read_nums(col):
    res = []
    longest = 0
    num_strs = []
    for row in range(0, rows):
        num_strs.append(all_nums_as_strs[(row, col)])
    for num in num_strs:
        longest = max(longest, len(str(num)))

    idx = longest - 1
    while idx >= 0:
        loc = []
        for num_str in num_strs:
            if len(num_str) > idx:
                dig = num_str[idx]
                print(f"appending num: {dig}")
                loc.append(dig)
        print(f"Loc: {loc}")
        ll = str.join('', loc)
        res.append(int(ll))
        idx -= 1
    return res


# total = 0
#
#
# for col in range(0, cols):
#     op = all_syms[col]
#     print(f"Op = {op}")
#     sum = 0
#     prod = 1
#     nums_in_col = []
#     for nums in all_nums:
#         nums_in_col.append(nums[col])
#     print(f"nums_in_col: {nums_in_col}")
#     nums_to_use = read_nums(col)
#     print(f"nums_to_use: {nums_to_use} op_to_use = {op}")
#     if op == '+':
#         for num in nums_to_use:
#             sum += num
#     elif op == '*':
#         for num in nums_to_use:
#             prod *= num
#     print(f"Sum: {sum}")
#     print(f"Product: {prod}")
#     if op == '*':
#         total += prod
#     else:
#         total += sum

# print(f"Day 2: {total}")

# lines = file.readlines()
data = {}
row = 0
for line in lines:
    col = 0
    for char in line:
        data[(row, col)] = char
        col += 1
    row += 1

symbol = '_'


def get_cell(row, col):
    return data[(row, col)]


def col_empty(col, data):
    for row in range(0, rows):
        if data[(row, col)] != ' ':
            return False
    return True


total = 0
nums = []
num_str = ''
symbol = '-'
for col in range(0, cols - 1):
    if num_str.strip() != '':
        nums.append(int(num_str))
    num_str = ''
    if symbol == '-' and data[(rows, col)] != ' ':
        symbol = data[(rows, col)]

    if col_empty(col, data):
        print(f"performing maths on nums {nums} and symbol {symbol}")
        if symbol == '*':
            prod = 1
            for num in nums:
                prod *= num
            total += prod
        if symbol == '+':
            summ = 0
            for num in nums:
                summ += num
            total += summ
        symbol = '-'
        nums = []
        continue
    for row in range(0, rows):
        num_str += data[(row, col)]

print(f"Day 2: {total}")
