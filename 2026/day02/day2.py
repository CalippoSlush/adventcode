from utils import read_input

contents = read_input()
order = ['r','o','y','g','b','v']
def part1(content):
    count = 0
    position = 0
    for c in content:
        count += calculate_distance(c, position)
        position = order.index(c)
    return count


def calculate_distance(next_position, position: int) -> int:
    difference = order.index(next_position) - position
    if difference <= 0:
        difference += 6
    return difference

#returns best index to get
def get_best(position, content):
    distance = [calculate_distance(next_position, position) for next_position in order]
    for i in range(len(distance)):
        best = distance.index(max(distance))
        try :
            return content.index(order[best])
        except ValueError:
            distance[best] = 0
            continue
    return -1

def part2(content):
    content = list(content)
    count = 0
    position = 0
    new_order = []
    for _ in range(len(content)):
        next_position_index = get_best(position, content)
        next_position = content[next_position_index]
        new_order.append(next_position)
        count += calculate_distance(next_position, position)
        position = order.index(next_position)
        content[next_position_index] = ' '
    return count


print("Part 1:", part1(contents))
print("Part 2:", part2(contents))