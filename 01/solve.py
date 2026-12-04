from collections import Counter

file = open("input.txt", "r")
lines = file.readlines()

nums = []

for line in lines:
    nums.append(int(line))

counts = Counter(nums)
counts_sorted = sorted(counts, key=lambda x: counts.get(x))
product = 1
iterations = 0
max_iters = 3
for item in counts_sorted:
    print(item)
    iterations += 1
    product *= item
    if iterations >= max_iters:
        break
# print(items[0], items[1], items[2])

print("Part 1:", product)
