def get_sorted_frequencies(numbers: list[int]) -> list[tuple[int, int]]:
    frequencies: dict[int, int] = {}
    for n in numbers:
        if n not in frequencies:
            frequencies[n] = 0

        frequencies[n] += 1
    
    sorted_freqs = [(i[1], i[0]) for i in frequencies.items()]
    sorted_freqs.sort(key=lambda x: x[0], reverse=True)
    return sorted_freqs

def task1(input_lines: list[str]):
    sorted_freqs = get_sorted_frequencies([int(x) for x in input_lines])

    one = sorted_freqs[0][1]
    two = sorted_freqs[1][1]
    three = sorted_freqs[2][1]

    print(one)
    print(two)
    print(three)

    print(one * two * three)

def task2(input_lines: list[str]):
    sorted_freqs = get_sorted_frequencies([int(x) for x in input_lines])

    one = sorted_freqs[-1][1]
    two = sorted_freqs[-2][1]
    three = sorted_freqs[-3][1]

    print(one)
    print(two)
    print(three)

    print(one * two * three)