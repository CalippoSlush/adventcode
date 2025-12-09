def calculate_area(point1, point2):
    width = abs(point1[0] - point2[0]) + 1
    height = abs(point1[1] - point2[1]) + 1
    return width * height
def part1(input_data):
    lines = input_data.strip().split('\n')
    vertices = []
    for line in lines:
        parts = line.split(',')
        vertices.append((int(parts[0]), int(parts[1])))
    distance_data = []
    num_vertices = len(vertices)
    for i in range(num_vertices):
        p1 = vertices[i]
        for j in range(i + 1, num_vertices):
            p2 = vertices[j]
            area = calculate_area(p1, p2)
            distance_data.append((p1, p2, area))
    distance_data.sort(key=lambda x: x[2], reverse=True)
    return distance_data[0][2]
def is_point_in_polygon(x, y, vertices):
    inside = False
    n = len(vertices)
    for i in range(n):
        p1x, p1y = vertices[i]
        p2x, p2y = vertices[(i + 1) % n]
        if min(p1y, p2y) < y <= max(p1y, p2y) and x <= max(p1x, p2x):
            inside = not inside
    return inside
def is_on_out_line(x, y, vertices):
    n = len(vertices)
    for i in range(n):
        p1x, p1y = vertices[i]
        p2x, p2y = vertices[(i + 1) % n]
        # Check Vertical
        if p1x == p2x == x:
            if min(p1y, p2y) <= y <= max(p1y, p2y):
                return True
        # Check Horizontal
        elif p1y == p2y == y:
            if min(p1x, p2x) <= x <= max(p1x, p2x):
                return True
    return False
def wall_intersects_rectangle(rx1, rx2, ry1, ry2, vertices):
    n = len(vertices)
    for i in range(len(vertices)):
        px1, py1 = vertices[i]
        px2, py2 = vertices[(i + 1) % n]
        # Vertical Wall
        if px1 == px2:
            if rx1 < px1 < rx2:
                if max(ry1, min(py1, py2)) < min(ry2, max(py1, py2)):
                    return True
        # Horizontal Wall
        elif py1 == py2:
            if ry1 < py1 < ry2:
                if max(rx1, min(px1, px2)) < min(rx2, max(px1, px2)):
                    return True
    return False
def part2(input_data):
    lines = input_data.strip().split('\n')
    vertices = []
    for line in lines:
        parts = line.split(',')
        vertices.append((int(parts[0]), int(parts[1])))
    vertices_set = set(vertices)
    num_vertices = len(vertices)
    distance_data = []
    for i in range(num_vertices):
        p1 = vertices[i]
        for j in range(i + 1, num_vertices):
            p2 = vertices[j]
            area = calculate_area(p1, p2)
            distance_data.append((p1, p2, area))
    distance_data.sort(key=lambda x: x[2], reverse=True)
    for item in distance_data:
        p1, p2, area = item
        px1, px2 = min(p1[0], p2[0]), max(p1[0], p2[0])
        py1, py2 = min(p1[1], p2[1]), max(p1[1], p2[1])
        p3 = (p1[0], p2[1])
        p4 = (p2[0], p1[1])
        m_x = (p1[0] + p2[0]) / 2
        m_y = (p1[1] + p2[1]) / 2
        if wall_intersects_rectangle(px1, px2, py1, py2, vertices):
            continue
        if not is_point_in_polygon(m_x, m_y, vertices):
            continue
        valid_corners = True
        for p in [p3, p4]:
            if p in vertices_set: continue
            if is_on_out_line(p[0], p[1], vertices): continue
            if not is_point_in_polygon(p[0], p[1], vertices):
                valid_corners = False
                break
        if valid_corners:
            return area
    return None
with open('Day9_text', 'r') as file:
    text = file.read()

print("Part 1      : ",part1(text))
print("Part 2      : ",part2(text))