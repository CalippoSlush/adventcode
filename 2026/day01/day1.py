from utils import read_input

contents = read_input()
numbers = [int(x) for x in contents.split()]

def part1(nums):
    freq = [0] * 1000
    for n in nums:
        freq[n] += 1
    most = []
    for i in range(3):
        most.append(freq.index(max(freq)))
        freq[freq.index(max(freq))] = 0
    result = 1
    for x in most:
        result *= x
    return result

def part2(nums):
    freq = [0] * 1000
    for n in nums:
        freq[n] += 1
    most = []
    while len(most) != 3:
        count = min(freq)
        if count == 0:
            freq[freq.index(count)] = 999
            continue
        most.append(freq.index(count))
        freq[freq.index(count)] = 999
    result = 1
    for x in most:
        result *= x
    return result


freq_map = part1(numbers)
print("Part 1 (frequency map):", freq_map)
print("Part 2 (similarity score):", part2(numbers))
