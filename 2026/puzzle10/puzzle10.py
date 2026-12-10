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
    section_height, section_width = len(section), len(section[0])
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


def main():
    file_path = 'puzzle10.txt'

    regions = read_input(file_path)

    # print_regions(regions)
    
    print(f'Part 1 answer: {solve_p1(regions)}')
    

if __name__ == '__main__':
    main()