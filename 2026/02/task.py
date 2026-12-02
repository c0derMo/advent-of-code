waypoints = "roygbv"

def task1(input_lines: list[str]):
    program = input_lines[0]
    dist = 0
    current_point = "r"
    for step in program:
        added_dist = waypoints.index(step) - waypoints.index(current_point)
        if added_dist <= 0:
            added_dist += len(waypoints)
        # print(f"Walking {added_dist} for {step}")
        dist += added_dist
        current_point = step
    
    print(dist)

def task2(input_lines: list[str]):
    program = input_lines[0]
    occurances: dict[str, int] = {
        "r": 0,
        "o": 0,
        "y": 0,
        "g": 0,
        "b": 0,
        "v": 0
    }
    for step in program:
        # if step not in occurances:
        #     occurances[step] = 0
        occurances[step] += 1

    dist = occurances["r"] * len(waypoints) + \
        occurances["v"] * len(waypoints) - 1 + \
        occurances["b"] * len(waypoints) - 1 + \
        occurances["g"] * len(waypoints) - 1 + \
        occurances["y"] * len(waypoints) - 1 + \
        occurances["o"] * len(waypoints) - 1

    print(dist)