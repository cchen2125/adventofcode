from collections import deque
from heapq import heappop, heappush

def read_input(file_path):
    input = open(file_path, 'r').read()
    regions = [[[char for char in line] for line in region.split('\n')] for region in input.split('\n\n')]
        
    return regions

def print_region(region):
    for i in range(len(region)):
        print(''.join(region[i]))
    print()

def print_regions(regions):
    for region in regions:
        print_region(region)

def count_robots(region):
    num_robots = 0
    for char in region[1]:
        if char == '@':
            num_robots += 1
    
    return num_robots

def get_shortest_path(section):
    
    paths = [[(1, 1)]]

    completed_paths = []
    
    while len(paths) != 0:
        path = paths.pop()

        last_node_i, last_node_j = path[-1]

        neighbors = [(last_node_i, last_node_j-1), (last_node_i, last_node_j+1), (last_node_i+1, last_node_j), (last_node_i-1, last_node_j)]

        for neighbor in neighbors:
            neighbor_i, neighbor_j = neighbor

            if section[neighbor_i][neighbor_j] == '#' or neighbor in path:
                continue
            if section[neighbor_i][neighbor_j] == 'S':
                completed_paths.append(path + [neighbor])
            else:
                paths.append(path + [neighbor])

    min_length = len(completed_paths[0])
    for path in completed_paths:
        if len(path) < min_length:
            min_length = len(path)
    return min_length - 1

def solve_p1(regions):
    path_prod = 1    
    for region in regions:
        num_robots = count_robots(region)
        border_idx = [idx for idx in range(0, len(region[0]), len(region[0])//num_robots)]
        
        total_path_length=0

        for i in range(num_robots):
            section = [line[border_idx[i]:border_idx[i+1]+1] for line in region]
            # print_region(section)
            path_length = get_shortest_path(section)
            # print(path_length)
            total_path_length += path_length
        path_prod *= total_path_length
    
    return path_prod

def check_all_shelter(region, pos):
    for bot_pos in pos:
        if region[bot_pos[0]][bot_pos[1]] != 'S':
            return False
    return True

def bfs_dist_from_shelter(section, shift):
    section_height, section_width = len(section), len(section[0])
    shelter_pos = (section_height-2, section_width-2+shift)
    distances = {shelter_pos: 0}
    queue = deque([shelter_pos])

    while queue:
        row, col = queue.popleft()

        for next_pos in (
            (row - 1, col),
            (row + 1, col),
            (row, col - 1),
            (row, col + 1),
        ):
            r, c = next_pos
            if (section[r][c-shift] != '#' and next_pos not in distances):
                distances[next_pos] = distances[(row, col)] + 1
                queue.append(next_pos)

    return distances

def get_broadcast_mode_path(region):
    # print_region(region)
    
    num_robots = count_robots(region)
    border_idx = [idx for idx in range(0, len(region[0]), len(region[0])//num_robots)]

    start = tuple([(1, idx+1) for idx in border_idx[:-1]])
    global_visited = {start}

    distance_maps = []

    for i in range(num_robots):
        section = [line[border_idx[i]:border_idx[i+1]+1] for line in region]

        distance_maps.append(bfs_dist_from_shelter(section, border_idx[i]))

    # print(distance_maps)

    start_h = max(distance_maps[i][bot_pos] for i, bot_pos in enumerate(start))
    states = [(start_h, 0, start)]

    # completed_paths = []

    best_dist = {start: 0}

    while len(states) != 0:
        _, dist, last_pos = heappop(states)

        if dist != best_dist.get(last_pos):
            continue

        # check if all in shelter:
        if check_all_shelter(region, last_pos):
            return dist
        
        h = max(distance_maps[i][bot_pos] for i, bot_pos in enumerate(last_pos))

        next_states = []

        # try moving right
        updated_pos = []
        for bot_pos in last_pos:
            if region[bot_pos[0]][bot_pos[1]+1] != '#':
                updated_pos.append((bot_pos[0], bot_pos[1]+1))
            else:
                updated_pos.append(bot_pos)
        next_states.append(tuple(updated_pos))

        # try moving left
        updated_pos = []
        for bot_pos in last_pos:
            if region[bot_pos[0]][bot_pos[1]-1] != '#':
                updated_pos.append((bot_pos[0], bot_pos[1]-1))
            else:
                updated_pos.append(bot_pos)
        next_states.append(tuple(updated_pos))

        # try moving up
        updated_pos = []
        for bot_pos in last_pos:
            if region[bot_pos[0]-1][bot_pos[1]] != '#':
                updated_pos.append((bot_pos[0]-1, bot_pos[1]))
            else:
                updated_pos.append(bot_pos)
        next_states.append(tuple(updated_pos))

        # try moving down
        updated_pos = []
        for bot_pos in last_pos:
            if region[bot_pos[0]+1][bot_pos[1]] != '#':
                updated_pos.append((bot_pos[0]+1, bot_pos[1]))
            else:
                updated_pos.append(bot_pos)
        next_states.append(tuple(updated_pos))

        for next_state in next_states:
            next_dist = dist + 1

            if next_dist < best_dist.get(next_state, float("inf")):
                best_dist[next_state] = next_dist
                next_h = max(distance_maps[i][bot_pos] for i, bot_pos in enumerate(next_state))
                heappush(states, (next_dist + next_h, next_dist, next_state))
    
def solve_p2(regions):
    path_prod = 1
    for region in regions:

        path_length = get_broadcast_mode_path(region)
        # print(path_length)

        path_prod *= path_length
    
    return path_prod

def main():
    file_path = 'puzzle10.txt'

    regions = read_input(file_path)

    # print_regions(regions)
    
    print(f'Part 1 answer: {solve_p1(regions)}')
    print(f'Part 2 answer: {solve_p2(regions)}')
    

if __name__ == '__main__':
    main()