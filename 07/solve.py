import math
import random

from numpy.core.defchararray import startswith

file = open("input.txt", "r")

instructions = {}

def between(apos, bpos):
    print("Finding middle between {} and {}".format(apos, bpos))
    xdiff = abs(apos[0] - bpos[0])
    ydiff = abs(apos[1] - bpos[1])
    if apos[0] < bpos[0]:
        midx = apos[0] + xdiff // 2
    else:
        midx = bpos[0] + xdiff // 2
    if apos[1] < bpos[1]:
        midy = apos[1] + ydiff // 2
    else:
        midy = bpos[1] + ydiff // 2
    result = midx, midy
    print(f"Result = {result}")
    return result

deps = {}

def find_deps(node, line):
    instruction = line
    if node not in deps:
        deps[node] = set()
    print("Instruction", instruction)
    if "between" in instruction:
        rest = instruction.split(" between ")[1]
        a, b = rest.split(" and ")
        if a not in deps:
            deps[a] = set()
        if b not in deps:
            deps[b] = set()
        deps[a].add(node)
        deps[b].add(node)
    elif "is at" in instruction:
        return
    elif " from " in instruction:
        rest = instruction.split(" is ")[1]
        off_node = rest.split("from")[1].strip()
        if off_node not in deps:
            deps[off_node] = set()
        deps[off_node].add(node)
    else:
        raise Exception(f"Invalid instruction: {instruction}")

known_pos = {}
evaluating = set()

def eval(node):
    print("Evaluating", node)
    evaluating.add(node)
    if node in known_pos:
        return known_pos[node]
    if node not in instructions:
        print(f"{node} not in instructions, deps are {deps[node]}. currently evaluating: {evaluating}")
        rdeps = list(deps[node])
        random.shuffle(rdeps)
        for dep in rdeps:
            if dep not in evaluating:
                result = eval(dep)
                if dep in evaluating:
                    evaluating.remove(dep)
                if result != "UNKNOWN":
                    known_pos[dep] = result
    if node in known_pos:
        return known_pos[node]
    if node not in instructions:
        return "UNKNOWN"
    instruction_list = instructions[node]
    random.shuffle(instruction_list)
    instruction = instruction_list[0]
    print("Instruction", instruction)
    if "between" in instruction:
        rest = instruction.split(" between ")[1]
        a, b = rest.split(" and ")
        apos = eval(a)
        bpos = eval(b)
        if apos != "UNKNOWN":
            known_pos[a] = apos
        if bpos != "UNKNOWN":
            known_pos[b] = bpos
        if apos == "UNKNOWN" or bpos == "UNKNOWN":
            return "UNKNOWN"
        result = between(apos, bpos)
        print(f"node {node} is at {result}")
        if result != "UNKNOWN":
            known_pos[node] = result
        evaluating.remove(node)
        return result
    elif "is at" in instruction:
        rest = instruction.split(" is at ")[1]
        parts = rest.split(",")
        result = int(parts[0]), int(parts[1])
        if result != "UNKNOWN":
            known_pos[node] = result
        print(f"node {node} is at {result}")
        evaluating.remove(node)
        return result
    elif " from " in instruction:
        rest = instruction.split(" is ")[1]
        offset = rest.split("from")[0].strip()
        offsets = [int(x[1:]) if startswith(x, '+') else int(x[1:])*-1 for x in offset.split(",")]
        off_node = rest.split("from")[1].strip()
        if off_node not in evaluating:
            off_node_pos = eval(off_node)
            if off_node_pos != "UNKNOWN":
                known_pos[off_node] = off_node_pos
            if off_node_pos == "UNKNOWN":
                return "UNKNOWN"
            print(f"node {off_node} is at {off_node_pos}")
            result = off_node_pos[0] + offsets[0], off_node_pos[1] + offsets[1]
            if result != "UNKNOWN":
                known_pos[node] = result
            print(f"node {node} is at {result}")
            if node in evaluating:
                evaluating.remove(node)
            return result
        else:
            return "UNKNOWN"
    else:
        raise Exception(f"Invalid instruction: {instruction}")

lines = file.readlines()
things = []
for line in lines:
    line_parts = line.strip().split(" ")
    left = line_parts[0]
    things.append(left)
    if left not in instructions:
        instructions[left] = []
    instructions[left].append(line.strip())
    if " from " in line:
        rest = line.split(" is ")[1]
        offset = rest.split("from")[0].strip()
        roffset = offset.replace('+', '$')
        roffset = roffset.replace("-", "+")
        roffset = roffset.replace("$", "-")
        off_node = rest.split("from")[1].strip()
        reverse_from = f"{off_node} is {roffset} from {left}"
        print(f"reverse from: {reverse_from}")
        if off_node not in instructions:
            instructions[off_node] = []
        instructions[off_node].append(reverse_from)
    find_deps(left, line.strip())

pos = eval("SHOVEL")
print("Part 1:", pos)

unknown = things
next = []
print(f"num unknown = {len(unknown)}")

# print(f"deps for FVJ = {deps["FVJ"]}")
# print(eval("PWP"))
#
while len(unknown) > 0:
    cur = unknown.pop()
    pos = eval(cur)
    if pos == "UNKNOWN":
        next.append(cur)
    elif cur == "X":
        print("DONE!", pos)
        break
    else:
        known_pos[cur] = pos
    if len(unknown) == 0:
        print(f"number of known = {len(known_pos)}")
        while len(next) > 0:
            unknown.append(next.pop())
        random.shuffle(unknown)
        print(f"num unknown = {len(unknown)}")
        print("fitta")
        evaluating = set()
