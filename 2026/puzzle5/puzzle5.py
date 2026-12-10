def read_input(file_path):
    input = open(file_path, 'r').read().strip()
    return input.split(' ')

def octal(val):
    remainders = []
    if val == 0:
        return 0
    while val != 0:
        remainders.insert(0, str(val % 8))
        val = val // 8

    return int(''.join(remainders))

def apply_button(button, val):
    button = button.strip('[]')
    if button.isdigit():
        if val == 0:
            val = int(button)
        else:
            str_val = str(val) + button
            val = int(str_val)
    if button.startswith('*'):
        multiplier = int(button.strip('*'))
        val *= multiplier
    if button.startswith('/'):
        divisor = int(button.strip('/'))
        val = val // divisor
    if '->' in button:
        og_num, replace_num = button[0], button[-1]
        str_val = str(val).replace(og_num, replace_num)
        val = int(str_val)
    if button == 'bksp':
        str_val = str(val)[:-1]
        if str_val == '':
            val = 0
        else:
            val = int(str_val)
    if button == 'oct':
        val = octal(val)
    return val

def solve_part1(buttons):
    reachable_set = {0}

    for button1 in buttons:
        for button2 in buttons:
            for button3 in buttons:
                start_val = 0
                val = apply_button(button1, start_val)
                reachable_set.add(val)
                val = apply_button(button2, val)
                reachable_set.add(val)
                val = apply_button(button3, val)
                reachable_set.add(val)
    
    return sum(reachable_set)

def solve_part2(buttons):
    reachable_set = {0}

    root_vals_to_check = [0]

    while len(root_vals_to_check) > 0:
        root_val = root_vals_to_check.pop()

        for button in buttons:
            new_val = apply_button(button, root_val)

            if new_val > 9999:
                continue
            if new_val not in reachable_set:
                reachable_set.add(new_val)
                root_vals_to_check.append(new_val)
    
    return sum(reachable_set)

def main():
    file_path = 'puzzle5.txt'
    buttons = read_input(file_path)
    part1_answer = solve_part1(buttons)
    # print(octal(123))
    print(f'Part 1 Answer: {part1_answer}')
    print(f'Part 2 Answer: {solve_part2(buttons)}')


if __name__ == "__main__":
    main()