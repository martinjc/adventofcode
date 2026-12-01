from collections import Counter


with open('input', 'r') as inputfile:
    c = Counter([(int(l)) for l in inputfile.readlines()])

print(c.most_common()[-3:])
print(c.most_common()[-3:][0][0] * c.most_common()[-3:][1][0] * c.most_common()[-3:][2][0])