def part1(input, size):
    input = input.replace("\n", "")
    input = list(input)
    check = 0
    for i in range(len(input)):
        total = 0
        if input[i]== "@":
            if i % size == 0:
                index_check = [-size, -size + 1, 1, size, size + 1]
            elif i % size == size - 1:
                index_check = [-size - 1, -size, -1, size - 1, size]
            else:
                index_check = [-size - 1, -size, -size + 1, -1, 1, size - 1, size, size + 1]
            for j in index_check:
                ID = i + j
                if ID < 0 or ID >= len(input):
                    continue
                if input[ID] == "@":
                    total += 1
            if total < 4:
                check += 1
    return check

def find_removes(input, size):
    remove =[]
    for i in range(len(input)):
        total = 0
        if input[i] == "@":
            if i % size == 0:
                index_check = [-size, -size + 1, 1, size, size + 1]
            elif i % size == size - 1:
                index_check = [-size - 1, -size, -1, size - 1, size]
            else:
                index_check = [-size - 1, -size, -size + 1, -1, 1, size - 1, size, size + 1]
            for j in index_check:
                ID = i + j
                if ID < 0 or ID >= len(input):
                    continue
                if input[ID] == "@":
                    total += 1
            if total < 4:

                remove.append(i)
    return remove
def removed(input, index):
    for i in index:
        input[i]= "."
    return input
def part2(input, size):
    input = input.replace("\n", "")
    input = list(input)
    can_rem = find_removes(input, size)
    total = 0
    while len(can_rem)>0:
        can_rem = find_removes(input, size)
        total+= len(can_rem)
        input = removed(input, can_rem)
    return total
def recursive_part2(input, size):
    can_rem = find_removes(input, size)
    if len(can_rem)==0:
        return 0
    return len(can_rem)+recursive_part2(removed(input, can_rem), size)

with open('Day4_text_test', 'r') as file:
    test = file.read()
with open('input.txt', 'r') as file:
    text = file.read()
print("Part 1 Test : ",part1(test,10))
print("Part 1      : ",part1(text,135))
print("Part 2 Test : ",part2(test,10))
print("Part 2      : ",part2(text,135))
content1 = test.replace("\n", "")
content1= list(content1)
content2 = text.replace("\n", "")
content2= list(content2)
print("Recursive Part 2 Test : ",recursive_part2(content1,10))
print("Recursive Part 2      : ",recursive_part2(content2,135))

