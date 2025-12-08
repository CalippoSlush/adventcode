def calculate_distance(point1, point2):
    x1 = point1[0]
    y1 = point1[1]
    z1 = point1[2]
    x2 = point2[0]
    y2 = point2[1]
    z2 = point2[2]
    return ((x1-x2)**2 + (y1-y2)**2 + (z1-z2)**2) ** 0.5
def part1(input_data,num):
    lines = input_data.split('\n')
    lines_num = []
    for i in lines:
        lines_num.append(i.split(','))
    int_data = [[int(num) for num in sublist] for sublist in lines_num]
    distance_data = []
    for i in range(0, len(int_data)):
        current_num = int_data[i]
        for j in range(i + 1, len(int_data)):
            study_num = int_data[j]
            distance_data.append((current_num, study_num, calculate_distance(current_num, study_num)))
    distance_data.sort(key=lambda x: x[2])
    circuits = []
    for i in range(0, num):
        p1, p2, _ = distance_data[i]
        circuits.append([p1, p2])
        for j in range(0, len(circuits) - 1):
            if p1 in circuits[j] and p2 not in circuits[j]:
                circuits[j].append(p2)
                circuits.pop()
                k = j + 1
                while k < len(circuits):
                    if p2 in circuits[k]:
                        for l in circuits[k]:
                            if l != p2:
                                circuits[j].append(l)
                        circuits.pop(k)
                    k+=1
                break
            if p2 in circuits[j] and p1 not in circuits[j]:
                circuits[j].append(p1)
                circuits.pop()
                k = j + 1
                while k < len(circuits):
                    if p1 in circuits[k]:
                        for l in circuits[k]:
                            if l != p1:
                                circuits[j].append(l)
                        circuits.pop(k)
                    k += 1
                break
            if p1 in circuits[j] and p2 in circuits[j]:
                circuits.pop()
                break
    length_data = []
    for i in circuits:
        length_data.append(len(i))
    sorted_length_data = sorted(length_data, reverse=True)
    total = 1
    amount = 0
    for i in sorted_length_data:
        total *= i
        amount +=1
        if amount == 3:
            break
    return total
def part2(input_data):
    lines = input_data.strip().split('\n')
    lines_num = [i.split(',') for i in lines if i]
    int_data = [[int(num) for num in sublist] for sublist in lines_num]
    distance_data = []
    for i in range(len(int_data)):
        current_num = tuple(int_data[i])
        for j in range(i + 1, len(int_data)):
            study_num = tuple(int_data[j])
            distance_data.append((current_num, study_num, calculate_distance(current_num, study_num)))
    distance_data.sort(key=lambda x: x[2])
    total_points = len(int_data)
    circuits = []
    for p1, p2, _ in distance_data:
        circuits.append([p1, p2])
        for j in range(0, len(circuits) - 1):
            if p1 in circuits[j] and p2 not in circuits[j]:
                circuits[j].append(p2)
                circuits.pop()
                k = j + 1
                while k < len(circuits):
                    if p2 in circuits[k]:
                        for l in circuits[k]:
                            if l != p2:
                                circuits[j].append(l)
                        circuits.pop(k)
                    else:
                        k += 1
                if len(circuits) == 1 and len(circuits[0]) == total_points:
                    return p1[0] * p2[0]
                break
            if p2 in circuits[j] and p1 not in circuits[j]:
                circuits[j].append(p1)
                circuits.pop()
                k = j + 1
                while k < len(circuits):
                    if p1 in circuits[k]:
                        for l in circuits[k]:
                            if l != p1:
                                circuits[j].append(l)
                        circuits.pop(k)
                    else:
                        k += 1
                if len(circuits) == 1 and len(circuits[0]) == total_points:
                    return p1[0] * p2[0]
                break
            if p1 in circuits[j] and p2 in circuits[j]:
                circuits.pop()
                break
    return None
with open('Day8_text_test', 'r') as file:
    test = file.read()
with open('Day8_text', 'r') as file:
    text = file.read()
print("Part 1 Test : ",part1(test,10))
print("Part 1      : ",part1(text,1000))
print("Part 2 Test : ",part2(test))
print("Part 2      : ",part2(text))
