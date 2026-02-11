start = 50
zero_count = 0

# load the input data from input
with open('input', 'r') as file:
    data = file.read()
    # loop through each line in the input data
    for line in data.splitlines():
        # process each line (for example, print it)
        print(line)
        direction = line[0]
        distance = int(line[1:])
        if direction == 'L':
            start -= distance
            zero_count += (distance // 100)-1
        elif direction == 'R':
            start += distance
            zero_count += (distance // 100)-1
        # wrap around if out of bounds
        if start < 0:
            start += 100
            zero_count += 1
        elif start >= 100:
            start -= 100
            zero_count += 1

        print(start)
        if start == 0:
            zero_count += 1

print("zero count:", zero_count)