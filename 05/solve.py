import itertools

line = open('input.txt', 'r').read()
possible_nums = set()
buttons = line.strip().split(' ')
start_nums = []
button_functions = {}


def replace(x, source, dest):
    xstr = str(x)
    repl = xstr.replace(f"{source}", f"{dest}")
    return int(repl)


def backspace(x):
    xstr = str(x)
    if len(xstr) == 1:
        return 0
    else:
        return int(xstr[0:-1])

def to_oct(x):
    return int(str(oct(x))[2:])


def multiply(x, multiplier):
    return x * multiplier


def press_number(x, num):
    print("current display:", x, " pressing:", num)
    if x == 0:
        return num
    return int(str(x) + f"{num}")


for button in buttons:
    instr = button[1:-1]
    # print(instr)
    if instr.isnumeric():
        num = int(instr)
        start_nums.append(num)
        func = lambda x, num=num: press_number(x, num)
        button_functions[instr] = func
    elif instr[0] == '*':
        multiplier = int(instr[1:])
        # print(f"creating multiplier function for multiplier {multiplier}")
        func = lambda x, multiplier=multiplier: multiply(x, multiplier)
        button_functions[instr] = func
    elif instr[0] == '/':
        divider = int(instr[1:])
        func = lambda x, divider=divider: x // divider
        button_functions[instr] = func
    elif instr.count("->") > 0:
        source = int(instr[0])
        dest = int(instr[-1])
        func = lambda x, source=source, dest=dest: replace(x, source, dest)
        button_functions[instr] = func
    elif instr == 'oct':
        func = lambda x: to_oct(x)
        button_functions[instr] = func
    elif instr == 'bksp':
        func = lambda x: backspace(x)
        button_functions[instr] = func

all_nums = set()
perms = itertools.product(button_functions.items(), repeat=3)

for perm in perms:
    cur_num = 0
    for func_name, func in perm:
        print(f"Current number is {cur_num}, func is {func_name}")
        cur_num = func(cur_num)
        print(f"New number is {cur_num}")
        all_nums.add(cur_num)
    print("Done")
sorted_nums = sorted(all_nums)
print(sorted_nums)

print("Part 1,", sum(sorted_nums))

stack_to_try = []
nums_seen = set()
num_and_func_tried = set()
for func_name, func in button_functions.items():
    stack_to_try.append((func, 0))
    num_and_func_tried.add((0, func_name))

nums_seen.add(0)
while len(stack_to_try) > 0:
    func, num = stack_to_try.pop()
    new_num = func(num)
    print(f"New number is {new_num}, stack size is {len(stack_to_try)}, num_seen is {len(nums_seen)}")
    if new_num < 10000:
        nums_seen.add(new_num)
        for func_name, func in button_functions.items():
            if (new_num, func_name) not in num_and_func_tried:
                stack_to_try.append((func, new_num))
                num_and_func_tried.add((new_num, func_name))

print("Part 2", sum(nums_seen))