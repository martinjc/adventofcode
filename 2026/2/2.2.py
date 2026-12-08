
CHARS = 'roygbv'
POS = 0
MOVES = 0
with open('input', 'r') as inputfile:
    inputline = inputfile.readline()

inputs = [*inputline.strip()]

print(inputs)

def get_distance(current, next):
    current_pos = CHARS.find(current)
    next_pos = CHARS.find(next)
    if current_pos == next_pos:
        return 6
    elif next_pos > current_pos:
        return next_pos - current_pos
    else:
        return 6 - current_pos + next_pos

start_char = 'r' 
reordered = 'r'
start_pos = CHARS.find('r')
inputs.remove('r')

while(len(inputs) > 0):
    max_distance = 0
    for i in inputs:
        distance = get_distance(start_char, i)
        if distance > max_distance:
            max_distance = distance
            max_char = i
    
    start_char = max_char
    inputs.remove(max_char)
    reordered += max_char
    print(max_char, max_distance, MOVES)

print(reordered)

for i in [*reordered]:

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