def read_input(file_path):
    input = open(file_path, 'r').read().strip().splitlines()
    
    return input

def print_grid(grid):
    for row in grid:
        print(''.join(str(row).strip('[]')))

def get_light_connections(input):
    lights = {}
    for line in input:
        id, connected_lights = int(line.split('-')[0]), [int(light) for light in line.split('-')[1].split(',')]
        if id in lights:
            lights[id]= lights[id] + connected_lights
        else:
            lights[id] = connected_lights
        
        for light in connected_lights:
            if light in lights:
                lights[light].append(id)
            else:
                lights[light] = [id]
        
    return lights

def find_middle(lights):
    # iteratively remove connections from the outside (those with less than 4 connections) until there's just one left, which must be the middle
    fully_connected = list(lights.keys())
    remove_list = []

    lights_copy = {
        light_id: connections.copy()
        for light_id, connections in lights.items()
    }

    while len(fully_connected) > 1:
        
        for light_id in fully_connected:
            for connected_light in lights_copy[light_id]:
                if connected_light not in fully_connected:
                    lights_copy[light_id].remove(connected_light)
            if len(lights_copy[light_id]) != 4:
                remove_list.append(light_id)

        for light_id in remove_list:
            fully_connected.remove(light_id)
        
        remove_list = []
    
    return fully_connected[0]

def build_grid(lights):
    num_lights = len(lights.keys())
    grid_dim = int(num_lights ** 0.5)
    grid = [[0 for i in range(grid_dim)] for i in range(grid_dim)]

    for light_id in lights.keys():
        if len(lights[light_id]) == 2:
            corner = light_id
            break

    grid[0][0] = corner

    prev_light = None
    curr_light = corner

    for i in range(1, grid_dim):
        connections = lights[curr_light]
        
        for next_light in connections:
            if next_light == prev_light:
                continue
            if (len(lights[next_light]) == 3) and i != grid_dim-1:
                break
            if (len(lights[next_light]) == 2) and i == grid_dim-1:
                break
        
        grid[0][i] = next_light

        prev_light = curr_light
        curr_light = next_light
        
    # print_grid(grid)
    for row in range(1, grid_dim):
        for col in range(0, grid_dim):
            above_neighbor = grid[row-1][col]

            if col != 0:
                left_neighbor = grid[row][col-1]

                # print(above_neighbor, left_neighbor)

                common_neighbors = list(set(lights[above_neighbor]) & set(lights[left_neighbor]))
                common_neighbors.remove(grid[row-1][col-1])

                grid[row][col] = common_neighbors[0]
            elif row == 1 and col == 0:
                grid[row][col] = list(set(lights[above_neighbor]) - {grid[row-1][col+1]})[0]
            elif col == 0:
                candidates = lights[above_neighbor]
                candidates.remove(grid[row-2][col])
                
                for candidate in candidates:
                    if len(lights[candidate]) <= 3:
                        grid[row][col] = candidate
                        break
            # print_grid(grid)

    return grid

def find_target_coord(grid, target, known_pos):
    known_grid_pos = {}

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == target:
                target_grid_pos = (i, j)
            if grid[i][j] in list(known_pos.keys()):
                known_grid_pos[grid[i][j]] = (i, j)

    x_scale = (known_pos[1][0] - known_pos[2][0])/(known_grid_pos[1][0] - known_grid_pos[2][0])
    y_scale = (known_pos[1][1] - known_pos[2][1])/(known_grid_pos[1][1] - known_grid_pos[2][1])

    target_x = known_pos[1][0] - x_scale * (known_grid_pos[1][0] - target_grid_pos[0])
    target_y = known_pos[1][1] - y_scale * (known_grid_pos[1][1] - target_grid_pos[1])
    
    return (target_x, target_y)


def main():
    # file_path = 'puzzle6_example.txt'
    # known_pos = {
    #     1: (11, 20),
    #     2: (10, 22),
    #     3: (12, 20)
    # }
    # target=7

    file_path = 'puzzle6.txt'
    known_pos = {
        1: (47,30),
        2: (29,59),
        3: (56,35)
    }
    target = 2026

    input = read_input(file_path)
    lights = get_light_connections(input)

    middle = find_middle(lights)
    print(f'Part 1 Answer: {middle}')

    grid = build_grid(lights)
    print(f'Part 2 Answer: {find_target_coord(grid, target, known_pos)}')

if __name__ == "__main__":
    main()