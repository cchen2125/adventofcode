from copy import deepcopy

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

    # if check_unique_known(grid, i, j) != '.':
    #     print('unique_answer')
    #     return check_unique_known(grid, i, j)
    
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
    if i != 0:
        if grid[i-1][j] in down_connects:
            viable_inputs = viable_inputs & up_connects
    if j != len(grid[0]) - 1: 
        if grid[i][j+1] in left_connects:
            viable_inputs = viable_inputs & right_connects
    if i != len(grid) - 1:
        if grid[i+1][j] in up_connects:
            viable_inputs = viable_inputs & down_connects

    if j != 0:
        if grid[i][j-1] in right_blocks:
            viable_inputs = viable_inputs - left_connects
    if i != 0:
        if grid[i-1][j] in down_blocks:
            viable_inputs = viable_inputs - up_connects
    if j != len(grid[0]) - 1: 
        if grid[i][j+1] in left_blocks:
            viable_inputs = viable_inputs - right_connects
    if i != len(grid) - 1:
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

def empty_traverse(grid, start):
    prev_pos = start
    curr_pos = traverse(grid, prev_pos)

    while grid[curr_pos[0]][curr_pos[1]] != '.':
        next_pos = traverse(grid, curr_pos, prev_pos)
        prev_pos = curr_pos
        curr_pos = next_pos
    
    return curr_pos


def traverse(grid, curr_pos, prev_pos=None):
    curr_input = grid[curr_pos[0]][curr_pos[1]]

    # if curr_input == '.':
    #     return curr_pos

    down = (curr_pos[0]+1, curr_pos[1])
    up = (curr_pos[0]-1, curr_pos[1])
    right = (curr_pos[0], curr_pos[1]+1)
    left = (curr_pos[0], curr_pos[1]-1)

    # if no prev provided, try to pick one that isn't a period
    if prev_pos is None:
        if curr_input == 'F':
            return right if grid[right[0]][right[1]] != '.' else down
        if curr_input == '7':
            return left if grid[left[0]][left[1]] != '.' else down
        if curr_input == 'L':
            return right if grid[right[0]][right[1]] != '.' else up
        if curr_input == 'J':
            return left if grid[left[0]][left[1]] != '.' else up
        if curr_input == '-':
            return  left if grid[left[0]][left[1]] != '.' else right
        if curr_input == '|':
            return up if grid[up[0]][up[1]] != '.' else down
        

    if curr_input == 'F':
        return right if right != prev_pos else down
    if curr_input == '7':
        return left if left != prev_pos else down
    if curr_input == 'L':
        return right if right != prev_pos else up
    if curr_input == 'J':
        return left if left != prev_pos else up
    if curr_input == '-':
        return left if left != prev_pos else right
    if curr_input == '|':
        return up if up != prev_pos else down
    

def check_cycle_length(grid, i, j):
    start = (i, j)
    prev_pos = start
    curr_pos = traverse(grid, start)

    # print(curr_pos)

    if grid[curr_pos[0]][curr_pos[1]] == '.':
        return 0

    length = 1

    while curr_pos != start:
        next_pos = traverse(grid, curr_pos,prev_pos)
        # print(next_pos)
        if grid[next_pos[0]][next_pos[1]] == '.':
            return 0

        length += 1
        prev_pos = curr_pos
        curr_pos = next_pos
    
    return length
    

def get_fully_connected_grid(grid):
    grid_checks = []

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '.':
                viable_inputs = get_viable_input(grid, i, j)
                # print(i, j, viable_inputs)
                for viable_input in viable_inputs:
                    grid_checks.append((deepcopy(grid), (i,j), viable_input))
                break
        else:
            continue
        break
    
    num_spots = 0

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] != '#':
                num_spots += 1
    
    while len(grid_checks) != 0:
    # for i in range(20):
        test_grid, (i, j), viable_input = grid_checks.pop()
        
        test_grid[i][j] = viable_input
        cycle_length = check_cycle_length(test_grid, i, j)

        # print_grid(test_grid)
        # print((i,j), viable_input)
        # print(cycle_length)

        if cycle_length == 0:
            next_pos = empty_traverse(test_grid, (i, j))
            viable_inputs = get_viable_input(test_grid, next_pos[0], next_pos[1])
            # print(next_pos, viable_inputs)
            for viable_input in viable_inputs:
                grid_checks.append((deepcopy(test_grid), next_pos, viable_input))
        
        if cycle_length == num_spots:
            return test_grid

        # if cycle_length == num_spots:
        #     return test_grid
    
    return None
    

def solve_p2(grid):

    fully_connected_grid = get_fully_connected_grid(grid)
    print_grid(fully_connected_grid)

    print_time = 0

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            print_time += get_print_time(fully_connected_grid[i][j], i, j)

    return print_time

def main():
    file_path = 'puzzle9.txt'
    grid = read_input(file_path)
    # print_grid(grid)
    # print()

    print_time, updated_grid = solve_p1(grid)
    print_grid(updated_grid)
    # print()
    print(f"Part 1 Answer: {print_time}")
    print(f"Part 2 Answer: {solve_p2(updated_grid)}")

    
    

if __name__ == '__main__':
    main()
