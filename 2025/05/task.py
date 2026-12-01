def task1(input_lines: list[str]):
    fresh_ranges: list[tuple[int, int]] = []
    num_fresh = 0
    parsing_ranges = True
    for line in input_lines:
        if line == "":
            parsing_ranges = False
            continue
        if parsing_ranges:
            start, end = line.split("-")
            fresh_ranges.append((int(start), int(end)))
        else:
            val = int(line)
            for start, end in fresh_ranges:
                if val >= start and val <= end:
                    num_fresh += 1
                    # print("Is fresh: " + str(val))
                    break
    print(num_fresh)

def task2(input_lines: list[str]):
    fresh_ranges: list[tuple[int, int]] = []
    for line in input_lines:
        if line == "":
            break

        start, end = [int(x) for x in line.split("-")]
        start, end = min(start, end), max(start, end)
        fresh_ranges = add_range(int(start), int(end), fresh_ranges)

    print(len(fresh_ranges))

    s = 0
    for rs, re in fresh_ranges:
        s += len(range(rs, re)) + 1
    
    print(s)

def add_range(start: int, end: int, ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    for r in ranges:
        rs, re = r
        if (start >= rs and start <= re) or (end >= rs and end <= re):
            if start >= rs and start <= re and end >= rs and end <= re:
                print(f"Merging ranges {start}-{end} and {rs}-{re}: fully inclusive")
            elif start >= rs and start <= re:
                print(f"Merging ranges {start}-{end} and {rs}-{re}: start overlapping")
            elif end >= rs and end <= re:
                print(f"Merging ranges {start}-{end} and {rs}-{re}: end overlapping")
            n_rs = min(start, rs, end, re)
            n_re = max(start, rs, end, re)
            print(f"  Resulting range: {n_rs}-{n_re}")
            ranges.remove(r)
            return add_range(n_rs, n_re, ranges)

    ranges.append((start, end))
    return ranges