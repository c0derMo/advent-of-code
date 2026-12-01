from math import prod


def task1(input_lines: list[str]):
    cols: list[list[int]] = []
    result = 0
    for line in input_lines:
        for (idx, num) in enumerate(line.split()):
            # print(idx)
            # print(num)
            if len(cols) <= idx:
                cols.append([])
            if num == "*":
                result += prod(cols[idx])
            elif num == "+":
                result += sum(cols[idx])
            else:
                cols[idx].append(int(num))
    
    print(result)

def task2(input_lines: list[str]):
    print("Unimplemented")