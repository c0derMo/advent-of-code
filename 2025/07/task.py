def task1(input_lines: list[str]):
    start_pos, splitters = parse_board(input_lines)
    lines = set([(start_pos[0], start_pos[1]+1)])
    splitters_hit: set[tuple[int, int]] = set()

    draw = False

    while len(lines) > 0:
        new_lines: set[tuple[int, int]] = set()
        for line in lines:
            x, y = line
            if draw:
                input_lines[y] = input_lines[y][:x] + "|" + input_lines[y][(x+1):]
            
            y += 1
            if y >= len(input_lines):
                continue

            if (x, y) in splitters:
                new_lines.add((x-1, y))
                new_lines.add((x+1, y))
                splitters_hit.add((x, y))
            else:
                new_lines.add((x, y))
        lines = new_lines
    
    if draw:
        for line in input_lines:
            print(line)
    
    print(len(splitters_hit))

def task2(input_lines: list[str]):
    start_pos, splitters = parse_board(input_lines)
    lines = {
        (start_pos[0], start_pos[1]+1): 1
    }
    timelines = 0

    draw = False

    while len(lines) > 0:
        new_lines: dict[tuple[int, int], int] = {}
        for line in lines:
            x, y = line
            if draw:
                input_lines[y] = input_lines[y][:x] + "|" + input_lines[y][(x+1):]
            
            y += 1
            if y >= len(input_lines):
                timelines += lines[line]
                continue

            if (x, y) in splitters:
                left_line = (x-1, y)
                right_line = (x+1, y)
                if left_line not in new_lines:
                    new_lines[left_line] = lines[line]
                else:
                    new_lines[left_line] += lines[line]
                
                if right_line not in new_lines:
                    new_lines[right_line] = lines[line]
                else:
                    new_lines[right_line] += lines[line]
            else:
                if (x, y) in new_lines:
                    new_lines[(x, y)] += lines[line]
                else:
                    new_lines[(x, y)] = lines[line]
        lines = new_lines

        if draw:
            for line in input_lines:
                print(line)

    print(timelines)

def parse_board(board: list[str]) -> tuple[tuple[int, int], list[tuple[int, int]]]:
    start_pos: tuple[int, int] = (-1, -1)
    splitters: list[tuple[int, int]] = []

    for y in range(len(board)):
        for x in range(len(board[y])):
            if board[y][x] == "S":
                start_pos = (x, y)
            elif board[y][x] == "^":
                splitters.append((x, y))

    return start_pos, splitters