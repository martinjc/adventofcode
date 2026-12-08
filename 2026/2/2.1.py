CHARS = 'roygbv'
POS = 0
MOVES = 0
with open('input', 'r') as inputfile:
    inputline = inputfile.readline()

inputs = [*inputline.strip()]

print(inputs)

for i in inputs:
    loc = CHARS.find(i)
    if(loc == POS):
        MOVES += 6
    elif(loc > POS):
        MOVES += loc - POS
    else:
        MOVES += 6 - POS + loc
    print(i, loc, POS, MOVES)
    POS = loc

print(MOVES)