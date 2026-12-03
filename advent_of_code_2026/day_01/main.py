import math


def part_1(data):
    ids = {}

    for i in data:
        ids[i] = ids.get(i,0) + 1

    return math.prod([i[0] for i in sorted(ids.items(),key=lambda x: x[1], reverse=True)[:3]])


def part_2(data):
    ids = {}

    for i in data:
        ids[i] = ids.get(i,0) + 1

    return math.prod([i[0] for i in sorted(ids.items(),key=lambda x: x[1], reverse=False)[:3]])


if __name__=='__main__':
    with open("day_01/data.txt") as f:
        data = [int(i) for i in f.readlines()]
    print("Part 1:", part_1(data))
    print("Part 2:", part_2(data))