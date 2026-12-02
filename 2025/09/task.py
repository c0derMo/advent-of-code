def make_points(lines: list[str]) -> list[tuple[int, int]]:
    points: list[tuple[int, int]] = []
    for l in lines:
        coords = l.split(",")
        points.append((int(coords[0]),int(coords[1])))
    return points

def get_point_distance(point_one: tuple[int, int], point_two: tuple[int, int]) -> int:
    x_diff = abs(point_one[0] - point_two[0])
    y_diff = abs(point_one[1] - point_two[1])
    return x_diff + y_diff

def calc_square_size(point_one: tuple[int, int], point_two: tuple[int, int]) -> int:
    x_diff = abs(point_one[0] - point_two[0]) + 1
    y_diff = abs(point_one[1] - point_two[1]) + 1
    return x_diff * y_diff

def task1(input_lines: list[str]):
    points = make_points(input_lines)

    points_with_biggest_distance: tuple[int, tuple[int, int], tuple[int, int]] = (0, points[0], points[0])

    for idx, point_one in enumerate(points):
        for point_two in points[idx+1:]:
            if get_point_distance(point_one, point_two) > points_with_biggest_distance[0]:
                points_with_biggest_distance = (get_point_distance(point_one, point_two), point_one, point_two)
    
    print(calc_square_size(points_with_biggest_distance[1], points_with_biggest_distance[2]))

def task2(input_lines: list[str]):
    print("Unimplemented")