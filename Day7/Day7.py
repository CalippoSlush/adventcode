def part1(input):
    lines = input.split('\n')
    S_position = lines[0].find('S')
    lines[1] = lines[1][:S_position] + "|" + lines[1][S_position+1:]
    total = 0
    for i in range(len(lines)):
        lines[i] = list(lines[i])
    for line in range(2,len(lines)):
        for i in range(len(lines[line])):
            previous = lines[line-1][i]
            current = lines[line][i]
            if  previous ==  "|":
                if current == ".":
                    lines[line][i] = "|"
                elif current == "^":
                    lines[line][i-1]="|"
                    lines[line][i+1]="|"
                    total+=1
    return total
def part2(input):
    lines = input.split('\n')
    S_position = lines[0].find('S')
    tuple_lines = []
    tuple_line = []
    for i in range(len(lines)):
        lines[i] = list(lines[i])
        for j in lines[i]:
            tuple_line.append((j,0))
        tuple_lines.append(tuple_line)
        tuple_line = []
    tuple_lines[1][S_position]=("|",1)
    for line in range(2, len(tuple_lines)):
        for i in range(len(tuple_lines[line])):
            current_char = tuple_lines[line][i][0]
            total_incoming = 0

            parent_char, parent_count = tuple_lines[line - 1][i]
            if parent_char in ["|"]:
                total_incoming += parent_count

            if i > 0:
                left_char, left_count = tuple_lines[line - 1][i - 1]
                if left_char == "^":
                    total_incoming += left_count

            if i < len(tuple_lines[line]) - 1:
                right_char, right_count = tuple_lines[line - 1][i + 1]
                if right_char == "^":
                    total_incoming += right_count

            if total_incoming > 0:
                if current_char == ".":
                    current_char = "|"
                tuple_lines[line][i] = (current_char, total_incoming)
    sum = 0
    for i in tuple_lines[-1]:
        sum += i[1]
    return sum
with open('Day7_text_test', 'r') as file:
    test = file.read()
with open('Day7_text', 'r') as file:
    text = file.read()
print("Part 1 Test : ",part1(test))
print("Part 1      : ",part1(text))
print("Part 2 Test : ",part2(test))
print("Part 2      : ",part2(text))

