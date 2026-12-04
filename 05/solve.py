from collections import deque
from functools import cmp_to_key

lines = open('input.txt', 'r').read()
parts = lines.split("\n\n")
print(len(parts))


def ingredient_in_range(ingredient, rang):
    return rang[0] <= ingredient <= rang[1]


def ranges_overlap(range1, range2):
    # Make range1 have a lower start than range2
    if range2[0] <= range1[0]:
        temp = range1
        range1 = range2
        range2 = temp
    elif range1[0] == range2[0]:
        # If range 1 and 2 have the same starting point, they overlap
        return True
    if range1[1] >= range2[0]:
        # If the end point for range 1 is >= the start point for range 2, they overlap
        return True
    return False


def merge_ranges(range1, range2):
    # Make range1 have a lower start than range2
    if range2[0] <= range1[0]:
        temp = range1
        range1 = range2
        range2 = temp
    new_range = (range1[0], max(range1[1], range2[1]))
    return new_range


range_part = parts[0].split("\n")
ranges = []
for line in range_part:
    range_parts = line.split("-")
    ranges.append((int(range_parts[0]), int(range_parts[1])))

print(ranges)

total = 0

ingredient_part = parts[1].split("\n")
for line in ingredient_part:
    ingr = int(line)
    for rang in ranges:
        if ingredient_in_range(ingr, rang):
            total += 1
            break

print(f"Part 1: {total}")

any_ranges_merged = True
merged_ranges = ranges
while any_ranges_merged:
    any_ranges_merged = False
    new_ranges = []
    merged_idxs = set()
    for idx, rang in enumerate(merged_ranges):
        print(f"range 1 = {rang}, idx = {idx}")
        if idx in merged_idxs:
            continue
        this_range_merged = False
        idx2 = idx + 1
        while idx2 < len(merged_ranges):
            range2 = merged_ranges[idx2]
            idx2 += 1
            if idx2 in merged_idxs:
                continue
            print("range 2 = ", range2)
            if ranges_overlap(rang, range2):
                print(f"Range {rang} overlaps with {range2}, merging..")
                merged = merge_ranges(rang, range2)
                print(f"Merged = {merged}")
                new_ranges.append(merged)
                any_ranges_merged = True
                this_range_merged = True
                merged_idxs.add(idx)
                merged_idxs.add(idx2 - 1)
                break
        if not this_range_merged and idx not in merged_idxs:
            print(f"Adding {rang} to new ranges")
            if rang[1] == 18:
                print("bullshit")
            new_ranges.append(rang)
    if any_ranges_merged:
        merged_ranges = new_ranges

print(f"Merged ranges: {merged_ranges}")
total = 0
for rang in merged_ranges:
    size = rang[1] - rang[0] + 1
    print(f"size of range {rang} = {size}")
    total += size

print(f"Part 2: {total}")
