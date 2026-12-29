import re

from numpy.core.defchararray import startswith

file = open("input.txt", "r")
lines = file.readlines()

instructions = {}

known = {}


def between(apos, bpos):
    # print("Finding middle between {} and {}".format(apos, bpos))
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
    # print(f"Result = {result}")
    return result


def resolve_between(a, b, c):
    # print("Resolving between for {}, {} and {}".format(a, b, c))
    a_in_known = a in known
    b_in_known = b in known
    c_in_known = c in known
    unknowns = [kk for kk in [a_in_known, b_in_known, c_in_known] if kk]
    if len(known) > 100 and len(unknowns) >= 2:
        for lin in lines:
            lin = lin.strip()
            # If we have a rule that tells us how far the two unknown are from each other, we can figure out
            # where they are, because we have 1 known
            # unknowns = [a, b]
            if " from " in lin:
                line_parts = lin.strip().split(" ")
                la = get_var(line_parts[0])
                rest = lin.split(" is ")[1]
                offset = rest.split("from")[0].strip()
                offsets = [
                    int(x[1:]) if startswith(x, "+") else int(x[1:]) * -1
                    for x in offset.split(",")
                ]
                lb = get_var(rest.split("from")[1].strip())
                if (la == unknowns[0] and lb == unknowns[1]) or (la == unknowns[1] and lb == unknowns[0]):
                    print("can we?", lin)

    # print(a, b, c, a_in_known, b_in_known, c_in_known)
    if a_in_known and b_in_known and c_in_known:
        return
    if a in known and b in known:
        known_a = known[a]
        known_b = known[b]
        # print(f"a and b are known: {known_a}, {known_b}")
        xdiff = abs(known_a[0] - known_b[0])
        ydiff = abs(known_a[1] - known_b[1])
        if known_a[0] < known_b[0]:
            c_x = known_b[0] + xdiff
        else:
            c_x = known_b[0] - xdiff
        if known_a[1] < known_b[1]:
            c_y = known_b[1] + ydiff
        else:
            c_y = known_b[1] - ydiff
        # print(f"c is at: ({c_x},{c_y})")
        known[c] = (c_x, c_y)
    elif b in known and c in known:
        known_b = known[b]
        known_c = known[c]
        # print(f"b and c are known: {known_b}, {known_c}")
        xdiff = abs(known_b[0] - known_c[0])
        ydiff = abs(known_b[1] - known_c[1])
        if known_b[0] < known_c[0]:
            a_x = known_b[0] - xdiff
        else:
            a_x = known_b[0] + xdiff
        if known_b[1] < known_c[1]:
            a_y = known_b[1] - ydiff
        else:
            a_y = known_b[1] + ydiff
        # print(f"a is at: ({a_x},{a_y})")
        known[a] = (a_x, a_y)
    elif a in known and c in known:
        # print("a and c are known")
        b_x, b_y = between(known[a], known[c])
        # print(f"b is at: ({b_x},{b_y})")
        known[b] = (b_x, b_y)
    else:
        # print(f"neither {a} nor {b} nor {c} are known")
        pass


def resolve(instruction):
    # print("Resolving", instruction)
    line_parts = instruction.strip().split(" ")
    a = get_var(line_parts[0])
    if "between" in instruction:
        rest = instruction.split(" between ")[1]
        b, c = rest.split(" and ")
        b = get_var(b)
        c = get_var(c)
        resolve_between(b, a, c)
        if a in known:
            for lin in lines:
                lin = lin.strip()
                if "between" in lin:
                    linparts = lin.split(" ")
                    a2 = get_var(linparts[0])
                    lrest = lin.split(" between ")[1]
                    b2, c2 = lrest.split(" and ")
                    b2 = get_var(b2)
                    c2 = get_var(c2)
                    if a == b2 and c == a2:
                        print("CAAAAAAAAAAN WEEEEEEEEEEEEEEEEEE")
                    elif b == a2 and a == c2:
                        print("CAAAAAAAAAAN WEEEEEEEEEEEEEEEEEE")

    elif "is at" in instruction:
        rest = instruction.split(" is at ")[1]
        parts = rest.split(",")
        result = int(parts[0]), int(parts[1])
        known[a] = result
    elif " from " in instruction:
        rest = instruction.split(" is ")[1]
        offset = rest.split("from")[0].strip()
        offsets = [int(x[1:]) if startswith(x, '+') else int(x[1:])*-1 for x in offset.split(",")]
        b = get_var(rest.split("from")[1].strip())
        aknown = a in known
        bknown = b in known
        # if a in known and b in known:
        #     print("disweknowdis")
        if b in known:
            # print(f"{b} is known")
            b_x, b_y = known[b]
            a_x = b_x + offsets[0]
            a_y = b_y + offsets[1]
            known[a] = (a_x, a_y)
        elif a in known and b not in known:
            # print(f"{a} is known")
            a_x, a_y = known[a]
            b_x = a_x - offsets[0]
            b_y = a_y - offsets[1]
            known[b] = (b_x, b_y)
    else:
        raise Exception(f"Invalid instruction: {instruction}")



var_lookup = {}


def get_var(var):
    if var not in var_lookup:
        return var
    looked_up = var_lookup[var]
    while looked_up in var_lookup:
        before = looked_up
        looked_up = var_lookup[looked_up]
        if looked_up == before:
            print("weird")
            print(f"fuck")
    # for key, value in var_lookup.items():
    #     if value == looked_up:
    #         print(f"{var} maps to {looked_up} but {key} also maps to {value}")
    return looked_up


def add_to_lookup(a, b):
    if a == b:
        return
    if a in var_lookup:
        print(f"{a} is already in lookup")
    var_lookup[a] = b


def condense_lines(lines_to_condense):
    print(f"condensing {len(lines_to_condense)} lines")
    # lines_to_remove = set()
    for idx1, line1 in enumerate(lines_to_condense):
        line1 = line1.strip()
        line_parts = line1.strip().split(" ")
        line1_a = get_var(line_parts[0])
        for line2 in lines_to_condense[idx1:]:
            line2 = line2.strip()
            if line1 == line2:
                continue
            if " from " in line1 and " from " in line2:
                rest = line1.split(" is ")[1]
                offset = rest.split("from")[0].strip()
                line1_offsets = [
                    int(x[1:]) if startswith(x, "+") else int(x[1:]) * -1
                    for x in offset.split(",")
                ]
                line1_b = get_var(rest.split("from")[1].strip())

                line_parts = line2.strip().split(" ")
                line2_a = get_var(line_parts[0])
                rest = line2.split(" is ")[1]
                offset = rest.split("from")[0].strip()
                line2_offsets = [
                    int(x[1:]) if startswith(x, "+") else int(x[1:]) * -1
                    for x in offset.split(",")
                ]
                line2_b = get_var(rest.split("from")[1].strip())
                if line1_offsets == line2_offsets:
                    if line1_a == line2_a:
                        if line2_b == "VPDP" or line1_b == "VPDP":
                            print(f"adding VPDP to lookup")
                            print(f" {line2_b} -> {line1_b}")
                        if line2_b in var_lookup:
                            print(f"{line2_b} is already in lookup, pointing to {var_lookup[line2_b]}")
                        add_to_lookup(line2_b, line1_b)
                        # lines_to_remove.add(line2)
                    elif line1_b == line2_b:
                        if line2_a == "VPDP" or line1_a == "VPDP":
                            print(f"adding VPDP to lookup")
                            print(f" {line2_a} -> {line1_a}")
                        if line2_a in var_lookup:
                            print(f"{line2_a} is already in lookup, pointing to {var_lookup[line2_a]}")
                        add_to_lookup(line2_a, line1_a)
                        # var_lookup[line2_a] = line1_a
                        # lines_to_remove.add(line2)
            elif "between" in line1 and "between" in line2:
                line2_parts = line2.strip().split(" ")
                line2_a = get_var(line2_parts[0])
                rest1 = line1.split(" between ")[1]
                b1, c1 = rest1.split(" and ")
                b1 = get_var(b1)
                c1 = get_var(c1)
                rest2 = line2.split(" between ")[1]
                b2, c2 = rest2.split(" and ")
                b2 = get_var(b2)
                c2 = get_var(c2)
                if line1_a == line2_a:
                    if b1 == b2 and c1 != c2:
                        # print(f"line1 = {line1}, line2 = {line2} and b1 == b2, c1 and c2 must be the same")
                        add_to_lookup(c2, c1)
                        # lines_to_remove.add(line2)
                    elif c1 == c2 and b1 != b2:
                        # print(f"line1 = {line1}, line2 = {line2} and c1 == c2, b1 and b2 must be the same")
                        add_to_lookup(b2, b1)
                        # lines_to_remove.add(line2)
                    elif b1 == c2 and b2 != c1:
                        add_to_lookup(c1, b2)
                    elif c1 == b2 and b1 != c2:
                        add_to_lookup(b1, c2)
                elif line1_a != line2_a and b1 == b2 and c1 == c2:
                    add_to_lookup(line2_a, line1_a)
                    # lines_to_remove.add(line2)
                elif line1_a != line2_a and b1 == c2 and c1 == b2:
                    add_to_lookup(line2_a, line1_a)
                    # lines_to_remove.add(line2)


    # new_lines = []
    # for line in lines_to_condense:
    #     line = line.strip()
    #     # print(f"Checking if line {line} is in lines_to_remove")
    #     if line not in lines_to_remove:
    #         new_lines.append(line)
    # print(f"Removed {len(lines_to_remove)} lines, now have {len(new_lines)} lines")
    return lines


cur_lines = lines
for i in range(2):
    cur_lines = condense_lines(cur_lines)
    print(f"var_lookup: {len(var_lookup)}")


for key, value in var_lookup.items():
    if key == "CBRWQ" or value == "CBRWQ":
        print(f"Fucking thought so.")
print("blaaa")
print(var_lookup)
print("end blaaa")


for i in range(15):
    for line in lines:
        resolve(line.strip())
    print(f"Known values: {len(known)}")
    if "SHOVEL" in known:
        print(f"SHOVEL is at {known['SHOVEL']}")
    if "X" in known:
        print(f"X is at {known['X']}!!!!!!!!!!")
#
# for line in lines:
#     if "QSJF" in line:
#         print(f"QSJF is at {line}")
#     resolve(line.strip())
#
# interesting = ['QH', 'CBRWQ']
interesting = ['QVPN', 'WG', 'KBDBDN', 'HWTJG', 'PCVM', 'JPCD', 'TTKQHH', 'DJCND', 'FBPD', 'DQCFR', 'DSC', 'DQCFR', 'JVHRMB', 'SRQ', 'GHBF']
for intr in interesting:
    intrvar = get_var(intr)
    if intrvar in known:
        print(f"{intr} (or {intrvar}) is known: {known[intrvar]}")
    # else:
for key, value in var_lookup.items():
    if key == 'DQCFR' or value == 'DQCFR':
        print(f"key is {key}, value is {value}")
    elif key == 'SRQ' or value == 'SRQ':
        print(f"key is {key}, value is {value}")
print(f"get_var('CBRWQ') = {get_var('CBRWQ')}")
print(f"get_var('QH') = {get_var('QH')}")
print(f"kkkkkkkkk")

