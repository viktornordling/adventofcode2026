import math
from collections import Counter

file = open("easy.txt", "r")
lines = file.readlines()

nums = []

for line in lines:
    nums.append(int(line))

counts = Counter(nums)

counts_reverse_sorted = sorted(counts, key=lambda x: counts.get(x), reverse=True)
part1 = math.prod(counts_reverse_sorted[0:3])
print("Part 1:", part1)

counts_sorted = sorted(counts, key=lambda x: counts.get(x))
part2 = math.prod(counts_sorted[0:3])
print("Part 2:", part2)