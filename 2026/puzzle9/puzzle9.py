def read_input(file_path):
    input = open(file_path, 'r').read().strip().splitlines()
    grid = [list(line) for line in input]
    return grid

def print_grid(grid):
    for row in grid:
        print(''.join(row))

def get_base_time(char):
    base_time_map = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }
    return base_time_map.get(char, 0)

def get_print_time(char, i, j):
    if char == '#':
        return 0
    base_time = get_base_time(char)
    position_factor = 1 + i + 1000 * j
    return base_time * position_factor

def check_unique_known(grid, i, j):
    up_connects = ['|', 'L', 'J']
    down_connects = ['|', '7', 'F']
    left_connects = ['-', 'J', '7']
    right_connects = ['-', 'L', 'F']
 
    up_blocks = ['-', '7', 'F', '#']
    down_blocks = ['-', 'L', 'J', '#']
    left_blocks = ['|', 'L', 'F', '#']
    right_blocks = ['|', 'J', '7', '#']
 
    if i == 0 and j == 0:
        return 'F'
    if i == len(grid) - 1 and j == 0:
        return 'L'
    if i == 0 and j == len(grid[0]) - 1:
        return '7'
    if i == len(grid) - 1 and j == len(grid[0]) - 1:
        return 'J'
 
    if i == 0:
        if (grid[i][j-1] in right_blocks) or (grid[i+1][j] in up_connects and grid[i][j+1] in left_connects):
            return 'F'
        if (grid[i][j+1] in left_blocks) or (grid[i+1][j] in up_connects and grid[i][j-1] in right_connects):
            return '7'
        if (grid[i+1][j] in up_blocks) or (grid[i][j-1] in right_connects and grid[i][j+1] in left_connects):
            return '-'
    if j == 0:
        if ((grid[i-1][j] in down_blocks)) or (grid[i+1][j] in up_connects and grid[i][j+1] in left_connects):
            return 'F'
        if ((grid[i+1][j] in up_blocks)) or (grid[i-1][j] in down_connects and grid[i][j+1] in left_connects):
            return 'L'
        if ((grid[i][j+1] in left_blocks)) or (grid[i-1][j] in down_connects and grid[i+1][j] in up_connects):
            return '|'
    if i == len(grid) - 1:
        if (grid[i][j-1] in right_blocks) or (grid[i-1][j] in down_connects and grid[i][j+1] in left_connects):
            return 'L'
        if (grid[i][j+1] in left_blocks) or (grid[i-1][j] in down_connects and grid[i][j-1] in right_connects):
            return 'J'
        if (grid[i-1][j] in down_blocks) or (grid[i][j-1] in right_connects and grid[i][j+1] in left_connects):
            return '-'
    if j == len(grid[0]) - 1:
        if (grid[i-1][j] in down_blocks) or (grid[i+1][j] in up_connects and grid[i][j-1] in right_connects):
            return '7'
        if (grid[i+1][j] in up_blocks) or (grid[i-1][j] in down_connects and grid[i][j-1] in right_connects):
            return 'J'
        if (grid[i][j-1] in right_blocks) or (grid[i-1][j] in down_connects and grid[i+1][j] in up_connects):
            return '|'
 
    if i > 0 and i < len(grid) - 1 and j > 0 and j < len(grid[0]) - 1:
        if ((grid[i-1][j] in down_blocks) and (grid[i][j-1] in right_blocks)) or (grid[i+1][j] in up_connects and grid[i][j+1] in left_connects):
            return 'F'
        if ((grid[i-1][j] in down_blocks) and (grid[i][j+1] in left_blocks)) or (grid[i+1][j] in up_connects and grid[i][j-1] in right_connects):
            return '7'
        if ((grid[i+1][j] in up_blocks) and (grid[i][j-1] in right_blocks)) or (grid[i-1][j] in down_connects and grid[i][j+1] in left_connects):
            return 'L'
        if ((grid[i+1][j] in up_blocks) and (grid[i][j+1] in left_blocks)) or (grid[i-1][j] in down_connects and grid[i][j-1] in right_connects):
            return 'J'
        if ((grid[i][j-1] in right_blocks) and (grid[i][j+1] in left_blocks)) or (grid[i-1][j] in down_connects and grid[i+1][j] in up_connects):
            return '|'
        if ((grid[i-1][j] in down_blocks) and (grid[i+1][j] in up_blocks)) or (grid[i][j-1] in right_connects and grid[i][j+1] in left_connects):
            return '-'
 
    return '.'
 
 
def solve_p1(grid):
    coords_to_check = []
    for coord in [(i, j) for i in range(len(grid)) for j in range(len(grid[0]))]:
        coords_to_check.append(coord)
 
    num_remaining_coords = len(coords_to_check)
    prev_num_remaining_coords = 0
    print_time = 0
 
    while prev_num_remaining_coords != num_remaining_coords:
 
        for coord in coords_to_check:
            i, j = coord
            if grid[i][j] == '#':
                coords_to_check.remove(coord)
                continue
            if grid[i][j] != '.':
                print_time += get_print_time(grid[i][j], i, j)
                coords_to_check.remove(coord)
                continue
            if grid[i][j] == '.':
                replacement = check_unique_known(grid, i, j)
                if replacement != '.':
                    grid[i][j] = replacement
                    print_time += get_print_time(grid[i][j], i, j)
                    coords_to_check.remove(coord)
                    continue
 
        prev_num_remaining_coords = num_remaining_coords
        num_remaining_coords = len(coords_to_check)
 
        # print_grid(grid)
        # print()
    return print_time, grid

def get_viable_input(grid, i, j):
    if grid[i][j] != '.':
        return grid[i][j]
    viable_inputs = {'|', '-', 'F', '7', 'L', 'J'}

    if check_unique_known(grid, i, j) != '.':
        return list(viable_inputs)
    
    up_connects = {'|', 'L', 'J'}
    down_connects = {'|', '7', 'F'}
    left_connects = {'-', 'J', '7'}
    right_connects = {'-', 'L', 'F'}

    up_blocks = {'-', '7', 'F', '#'}
    down_blocks = {'-', 'L', 'J', '#'}
    left_blocks = {'|', 'L', 'F', '#'}
    right_blocks = {'|', 'J', '7', '#'}

    if j != 0:
        if grid[i][j-1] in right_connects:
            viable_inputs = viable_inputs & left_connects
        if grid[i][j-1] in right_blocks:
            viable_inputs = viable_inputs - left_connects
    if i != 0:
        if grid[i-1][j] in down_connects:
            viable_inputs = viable_inputs & up_connects
        if grid[i-1][j] in down_blocks:
            viable_inputs = viable_inputs - up_connects
    if j != len(grid[0]) - 1: 
        if grid[i][j+1] in left_connects:
            viable_inputs = viable_inputs & right_connects
        if grid[i][j+1] in left_blocks:
            viable_inputs = viable_inputs - right_connects
    if i != len(grid) - 1:
        if grid[i+1][j] in up_connects:
            viable_inputs = viable_inputs & down_connects
        if grid[i+1][j] in up_blocks:
            viable_inputs = viable_inputs - down_connects

    if i == 0:
        viable_inputs = viable_inputs - up_connects
    if j == 0:
        viable_inputs = viable_inputs - left_connects
    if i == len(grid) - 1:
        viable_inputs = viable_inputs - down_connects
    if j == len(grid[0]) - 1:
        viable_inputs = viable_inputs - right_connects
    
    return list(viable_inputs)

def check_cycle_length(test_grid, i, j):
    start = (i, j)

    visited = [start]
    
    

def get_fully_connected_grid(grid):
    grid_checks = []

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '.':
                viable_inputs = get_viable_input(grid, i, j)
                # print(i, j, viable_inputs)
                for viable_input in viable_inputs:
                    grid_checks.append((grid, (i,j), viable_input))
    
    while len(grid_checks) != 0:
        test_grid, (i, j), viable_input = grid_checks.pop()
        
        test_grid[i][j] = viable_input
        cycle_length = check_cycle_length(test_grid, i, j)
    
    return None
    

def solve_p2(grid):

    fully_connected_grid = get_fully_connected_grid(grid)

    print_time = 0

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            print_time += get_print_time(grid[i][j], i, j)

    return print_time

def main():
    file_path = 'puzzle9_ex_large.txt'
    grid = read_input(file_path)
    # print_grid(grid)
    # print()

    print_time, updated_grid = solve_p1(grid)
    print_grid(updated_grid)
    # print()
    print(f"Part 1 Answer: {print_time}")
    solve_p2(updated_grid)

    
    

if __name__ == '__main__':
    main()
