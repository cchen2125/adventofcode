
def read_input(file_path, pos_map):
    input = open(file_path, 'r').read().strip()
    split_input = [pos_map[char] for char in input]
    return split_input

def get_pos_map(keys):
    pos_map = {key: i + 1 for i, key in enumerate(keys)}
    return pos_map

def calc_steps(split_input, max_pos):
    total_steps = 0
    curr_pos = 1

    for pos in split_input:
        if pos == curr_pos:
            total_steps += max_pos
        elif pos > curr_pos:
            total_steps += pos - curr_pos
        else:
            total_steps += max_pos - (curr_pos - pos)
        
        curr_pos = pos

    return total_steps

def count_key_totals(split_input, keys):
    key_totals = {key: 0 for key in keys}
    for pos in split_input:
        key = keys[pos - 1]
        key_totals[key] += 1
    return key_totals

def calc_rearranged_steps(split_input, max_pos, keys):
    key_totals = count_key_totals(split_input, keys)

    total_steps = 0
    curr_pos = 1

    num_start_pos = key_totals[keys[0]]
    total_steps += num_start_pos * max_pos

    for i in range(max_pos, 1, -1):
        key = keys[i-1]
        num_key_pos = key_totals[key]
        if num_key_pos == 0:
            continue
        
        if curr_pos == 1:
            total_steps += i - curr_pos
        else:
            total_steps += (max_pos - curr_pos) + i
        
        total_steps += (num_key_pos - 1) * max_pos

        curr_pos = i
    
    return total_steps


def main():
    start_pos = 1

    keys = ['r', 'o', 'y', 'g', 'b', 'v']

    pos_map = get_pos_map(keys)
    max_pos = len(keys)
    split_input = read_input('puzzle2.txt', pos_map)
    
    steps = calc_steps(split_input, max_pos)
    print(f'Part 1 Answer: {steps}')

    rearranged_steps = calc_rearranged_steps(split_input, max_pos, keys)
    print(f'Part 2 Answer: {rearranged_steps}')

if __name__ == "__main__":
    main()