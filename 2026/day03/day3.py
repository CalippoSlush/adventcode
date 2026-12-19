from math import sqrt
from unittest import result

from utils import read_input

contents = read_input()
grid = [list(row) for row in contents.split("\n")]

def part1(matrix):
    row_len = len(matrix[0])
    row_count = len(matrix)
    vertices = []
    result = 0
    for y in range(row_count):
        for x in range(row_len):
            if matrix[y][x] == "#":
                vertices.append((x,y))
    points = set(vertices)
    for v in vertices:
        x,y = v
        for v2 in vertices:
            x1,y1 = v2
            if x1 - x == y1 - y:
                if x1 > x and y1 > y:
                    if (x1, y) in points and (x, y1) in points:
                        result += 1
    return result

def part2(matrix):
    row_len = len(matrix[0])
    row_count = len(matrix)
    vertices = []
    result = 0
    for y in range(row_count):
        for x in range(row_len):
            if matrix[y][x] == "#":
                vertices.append((x, y))
    points = set(vertices)
    for i in range(len(vertices)):
        x, y = vertices[i]
        for j in range(i,len(vertices)):
            x1, y1 = vertices[j]
            vector = (x1-x,y1-y)
            vector90 = (-vector[1],vector[0])
            if x1 > x or y1 > y:
                c1 = (x - vector90[0], y - vector90[1])
                c2 = (x1 - vector90[0], y1 - vector90[1])
                if c1 in points and c2 in points:
                    if (x, y) == min((x, y), (x1, y1), c1, c2):
                        result += 1
    return result
def calculate_distance(x,y,x1,y1):
    return sqrt((x1-x)**2 + (y1-y)**2)
print(part1(grid))
print(part2(grid))