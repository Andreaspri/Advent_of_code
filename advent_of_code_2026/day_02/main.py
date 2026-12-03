
pattern = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
}

def part_1(program):

    pos = 0
    tot_distance = 0

    for i in program:
        distance = (pattern[i] - pos)%6
        pos = (distance + pos)%6

        tot_distance += distance if distance > 0 else 6

    return tot_distance


def part_2(program):
    
    def distance(a, b):
        distance = (b - a)%6
        return distance if distance > 0 else 6 

    program = list("r"+program)

    for c_p in range(len(program)-1):
        best_i = 0
        best_d = 0
        for d_p in range(c_p+1, len(program)):
            d = distance(pattern[program[c_p]], pattern[program[d_p]])
            if d > best_d:
                best_d = d
                best_i = d_p
                if best_d > 5:
                    break
        
        program[c_p+1], program[best_i] = program[best_i], program[c_p+1]

    program.pop(0)

    return part_1(program)
    
    

if __name__=='__main__':
    with open("day_02/data.txt") as f:
        p = f.read().strip()
    
    print("Part 1:", part_1(p))
    print("Part 2:", part_2(p))



