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
        if operation == '-':
            potential_input = output_val + int(val2)
    if val2 == 'acc':
        if operation == '+':
            potential_input = output_val - int(val1)
        if operation == '-':
            potential_input = int(val1) - output_val

    if 'if' in split_instruction:
        condition = split_instruction[-2]
        condition_val = split_instruction[-1]

        if (condition == '>') and (potential_input < int(condition_val)):
            return {output_val}
        if (condition == '<') and (potential_input > int(condition_val)):
            return {output_val}

        if (condition == '>') and (output_val <= int(condition_val)):
            return {potential_input, output_val}
        if (condition == '<') and (output_val >= int(condition_val)):
            return {potential_input, output_val}

    return {potential_input}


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


def counts_update(range_counts, val1, val2, operation, condition, condition_val):

    # if condition is None:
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


def solve_p2(instructions, target):
    range_counts = [(-INF, INF, 1)]

    for line in instructions:
        val1, val2, operation, condition, condition_val = parse_instruction(line)

        range_counts = counts_update(range_counts, val1, val2, operation, condition, condition_val)

    print(range_counts)
    for count in range_counts:
        low, high, output = count
        if low <= target <= high:
            return output


def main():
    file_path = 'puzzle11_example.txt'
    instructions = read_input(file_path)
    # print(instructions)

    target = 2026

    print(solve_p1(instructions, target))
    print(solve_p2(instructions, target))


if __name__ == "__main__":
    main()