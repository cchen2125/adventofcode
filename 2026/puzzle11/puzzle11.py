INF = 10**40


def read_input(file_path):
    input = open(file_path, 'r').read().strip().splitlines()
    return input


def apply_instruction(instruction, acc):
    split_instruction = instruction.split()

    if 'if' in split_instruction:
        condition = split_instruction[-2]
        condition_val = split_instruction[-1]

        if (condition == '>') and (acc <= int(condition_val)):
            return acc
        if (condition == '<') and (acc >= int(condition_val)):
            return acc

    val1 = split_instruction[2]
    val2 = split_instruction[4]

    operation = split_instruction[3]

    if val1 == 'acc':
        val1 = acc
        val2 = int(val2)
    else:
        val2 = acc
        val1 = int(val1)

    if operation == '+':
        return val1 + val2
    if operation == '-':
        return val1 - val2


def reverse_instruction(instruction, output_val):
    split_instruction = instruction.split()

    val1 = split_instruction[2]
    val2 = split_instruction[4]
    operation = split_instruction[3]

    if val1 == 'acc':
        if operation == '+':
            potential_input = output_val - int(val2)
        else:
            potential_input = output_val + int(val2)
    else:
        if operation == '+':
            potential_input = output_val - int(val1)
        else:
            potential_input = int(val1) - output_val

    if 'if' not in split_instruction:
        return {potential_input}

    condition = split_instruction[-2]
    condition_val = int(split_instruction[-1])

    if condition == '<':
        holds = lambda x: x < condition_val
    else:  # '>'
        holds = lambda x: x > condition_val

    result = set()
    if not holds(output_val):      # instruction was skipped
        result.add(output_val)
    if holds(potential_input):     # instruction ran
        result.add(potential_input)
    return result

def solve_p1(instructions, target):
    acc = target

    for instruction in instructions:
        acc = apply_instruction(instruction, acc)
        # print(instruction)
        # print(acc)
    return acc


def solve_p2_suboptimal(instructions, target):
    # start with the target as the final acc value.
    # in reverse order, find the possible values needed as input to that instruction to get the desired output.
    # apply the next instruction on all the possible values.
    # return the possible initial acc values that could lead to the target after applying all instructions in reverse.
    acc = target

    # reverse_instructions = instructions[::-1]

    output_vals = {acc}

    for i in range(len(instructions) - 1, -1, -1):
        # print(i)
        new_output_vals = set()
        # print(instruction)
        for val in output_vals:
            new_output_vals.update(reverse_instruction(instructions[i], val))
        output_vals = new_output_vals
        # print(new_output_vals)
    print()
    # print(set(output_vals))

    return len(output_vals)


def parse_instruction(instruction):
    split_instruction = instruction.split()
    val1 = split_instruction[2]
    val2 = split_instruction[4]
    operation = split_instruction[3]
    condition = None
    condition_val = None
    if 'if' in split_instruction:
        condition = split_instruction[-2]
        condition_val = split_instruction[-1]
    return val1, val2, operation, condition, condition_val

def transform_ranges(range_counts, val1, val2, operation):
    if val1 == 'acc':
        if operation == '+':
            return [(low + int(val2), high + int(val2), output) for low, high, output in range_counts]
        if operation == '-':
            return [(low - int(val2), high - int(val2), output) for low, high, output in range_counts]
    else:
        if operation == '+':
            return [(low + int(val1), high + int(val1), output) for low, high, output in range_counts]
        if operation == '-':
            return [(int(val1) - high, int(val1) - low, output) for low, high, output in range_counts]

def combine(range_counts):
    # overlay possibly-overlapping ranges: sum the counts wherever they overlap
    points = set()
    for low, high, output in range_counts:
        points.add(low)
        points.add(high + 1)
    points = sorted(points)

    combined = []
    for start, next_start in zip(points, points[1:]):
        end = next_start - 1
        total = sum(output for low, high, output in range_counts if low <= start and end <= high)
        if total > 0:
            if combined and combined[-1][1] == start - 1 and combined[-1][2] == total:
                combined[-1] = (combined[-1][0], end, total)  # merge with equal neighbor
            else:
                combined.append((start, end, total))
    return combined

def counts_update(range_counts, val1, val2, operation, condition, condition_val):

    if condition is None:
        return combine(transform_ranges(range_counts, val1, val2, operation))

    condition_val = int(condition_val)
    if condition == '<':
        cond_low, cond_high = -INF, condition_val - 1
    else:
        cond_low, cond_high = condition_val + 1, INF

    inside = []   # parts where the condition holds (instruction runs)
    outside = []  # parts where it doesn't (instruction skipped)
    for low, high, output in range_counts:
        in_low, in_high = max(low, cond_low), min(high, cond_high)
        if in_low <= in_high:
            inside.append((in_low, in_high, output))
        if low < cond_low:
            outside.append((low, min(high, cond_low - 1), output))
        if high > cond_high:
            outside.append((max(low, cond_high + 1), high, output))

    moved = transform_ranges(inside, val1, val2, operation)
    return combine(moved + outside)

def solve_p2(instructions, target):
    range_counts = [(-INF, INF, 1)]

    for line in instructions:
        val1, val2, operation, condition, condition_val = parse_instruction(line)

        range_counts = counts_update(range_counts, val1, val2, operation, condition, condition_val)

    # print(range_counts)
    for count in range_counts:
        low, high, output = count
        if low <= target <= high:
            return output


def main():
    file_path = 'puzzle11.txt'
    instructions = read_input(file_path)
    # print(instructions)

    target = 2026

    print(solve_p1(instructions, target))
    # print(solve_p2_suboptimal(instructions, 2026))
    print(solve_p2(instructions, target))


if __name__ == "__main__":
    main()