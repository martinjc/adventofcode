from collections import Counter

nums = []

with open('input', 'r') as inputfile:
    for line in inputfile.readlines():
        nums.append((int(line.strip())))

c = Counter(nums)

print(c.most_common(3))
print(c.most_common()[0][0] * c.most_common()[1][0] * c.most_common()[2][0])