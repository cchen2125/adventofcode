from collections import deque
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

def get_fully_connected_grid_optimized(grid):
    shapes = ('|', '-', 'F', '7', 'L', 'J')
    # A shape bit marks one possible tile in a cell's domain.
    shape_bits = {shape: 1 << i for i, shape in enumerate(shapes)}
    all_shapes = (1 << len(shapes)) - 1
    # One bit per direction; each shape's mask marks the sides it connects.
    up, right, down, left = 1, 2, 4, 8
    openings = {
        '|': up | down, '-': left | right, 'F': right | down,
        '7': left | down, 'L': up | right, 'J': up | left,
    }
    # Each tuple gives the grid step, this cell's side, and the neighbor's matching side.
    directions = (
        (-1, 0, up, down), (0, 1, right, left),
        (1, 0, down, up), (0, -1, left, right),
    )
    # For each direction, this mask identifies shapes that have an opening there.
    shapes_with_opening = {
        direction: sum(
            shape_bits[s] for s in shapes if openings[s] & direction
        )
        for direction in (up, right, down, left)
    }

    positions = [
        (i, j) for i in range(len(grid)) for j in range(len(grid[0]))
        if grid[i][j] != '#'
    ]
    if not positions:
        return None
    indices = {pos: index for index, pos in enumerate(positions)}
    # A loop alternates checkerboard colors, so each color must have equal cells.
    checkerboard_counts = [
        sum((i + j) % 2 == color for i, j in positions)
        for color in (0, 1)
    ]
    if checkerboard_counts[0] != checkerboard_counts[1]:
        return None

    # Each domain is a bitmask of shapes allowed at that cell; fixed tiles start with one choice.
    domains = []
    for i, j in positions:
        tile = grid[i][j]
        domain = shape_bits.get(tile, all_shapes) if tile == '.' or tile in shapes else 0
        if not domain:
            raise ValueError(f"Unexpected tile {tile!r} at {(i, j)}")
        for di, dj, opening, _ in directions:
            neighbor = (i + di, j + dj)
            if neighbor not in indices:
                domain &= all_shapes ^ shapes_with_opening[opening]
        if not domain:
            return None
        domains.append(domain)

    # Store each neighboring open-cell pair once, with masks for matching openings.
    # incident lets propagation quickly find the other edges touching a changed cell.
    edges = []
    incident = [[] for _ in positions]
    for index, (i, j) in enumerate(positions):
        for di, dj, opening, opposite in directions:
            neighbor = indices.get((i + di, j + dj))
            if neighbor is not None and neighbor > index:
                edge = len(edges)
                edges.append((
                    index, neighbor,
                    shapes_with_opening[opening],
                    shapes_with_opening[opposite],
                ))
                incident[index].append(edge)
                incident[neighbor].append(edge)

    trail = []

    def propagate(seed):
        # Keep neighboring cells' domains consistent: an edge is open at both ends or neither.
        queue = deque(seed)
        queued = set(seed)
        while queue:
            edge = queue.popleft()
            queued.remove(edge)
            a, b, open_a, open_b = edges[edge]
            old_a, old_b = domains[a], domains[b]
            new_a = (old_a & open_a if old_b & open_b else 0) | (
                old_a & (all_shapes ^ open_a) if old_b & (all_shapes ^ open_b) else 0
            )
            new_b = (old_b & open_b if old_a & open_a else 0) | (
                old_b & (all_shapes ^ open_b) if old_a & (all_shapes ^ open_a) else 0
            )
            if not new_a or not new_b:
                return False
            for cell, old, new in ((a, old_a, new_a), (b, old_b, new_b)):
                if new != old:
                    trail.append((cell, old))
                    domains[cell] = new
                    for other in incident[cell]:
                        if other != edge and other not in queued:
                            queue.append(other)
                            queued.add(other)
        return True

    def possible():
        # Prune if any cell has fewer than two possible links, or the open cells disconnect.
        links = [[] for _ in positions]
        forced = [[] for _ in positions]
        for a, b, open_a, open_b in edges:
            da, db = domains[a], domains[b]
            if da & open_a and db & open_b:
                links[a].append(b)
                links[b].append(a)
            if not da & (all_shapes ^ open_a) and not db & (all_shapes ^ open_b):
                forced[a].append(b)
                forced[b].append(a)
        if any(len(neighbors) < 2 for neighbors in links):
            return False

        seen = {0}
        queue = deque([0])
        while queue:
            for neighbor in links[queue.popleft()]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    queue.append(neighbor)
        if len(seen) != len(positions):
            return False

        seen.clear()
        for start in range(len(positions)):
            if start in seen:
                continue
            component, queue = [], deque([start])
            seen.add(start)
            while queue:
                cell = queue.popleft()
                component.append(cell)
                for neighbor in forced[cell]:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        queue.append(neighbor)
            # A fully forced smaller loop can never connect to the remaining cells.
            if len(component) < len(positions) and all(len(forced[cell]) == 2 for cell in component):
                return False
        return True

    if not propagate(range(len(edges))) or not possible():
        return None

    frames = []
    while True:
        undecided = [i for i, domain in enumerate(domains) if domain & (domain - 1)]
        if not undecided:
            result = [row[:] for row in grid]
            for index, (i, j) in enumerate(positions):
                result[i][j] = shapes[domains[index].bit_length() - 1]
            return result

        # Branch on the most constrained cell to expose contradictions early.
        cell = min(undecided, key=lambda i: bin(domains[i]).count('1'))
        choices = [shape_bits[s] for s in shapes if domains[cell] & shape_bits[s]]
        frames.append([cell, choices, 0, len(trail)])
        while frames:
            cell, choices, next_choice, mark = frames[-1]
            # Undo the previous trial before trying the next shape.
            while len(trail) > mark:
                changed, old = trail.pop()
                domains[changed] = old
            if next_choice == len(choices):
                frames.pop()
                continue
            frames[-1][2] += 1
            trail.append((cell, domains[cell]))
            domains[cell] = choices[next_choice]
            if propagate(incident[cell]) and possible():
                break
        else:
            return None
    

def solve_p2(grid):

    fully_connected_grid = get_fully_connected_grid_optimized(grid)
    if fully_connected_grid is None:
        raise ValueError("No single loop can include every non-wall cell")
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
