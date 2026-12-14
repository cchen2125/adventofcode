from collections import deque
from heapq import heappop, heappush
from copy import deepcopy

def read_input(file_path):
    input = open(file_path, 'r').read().strip().split('\n\n')

    recursive_maps = {}
    mundane_maps = {}
    
    for i in range(0, len(input), 3):
        room_name = input[i][-3]

        recursive_map = input[i+1]
        mundane_map = input[i+2]

        recursive_maps[room_name] = [[char for char in line] for line in recursive_map.split('\n')]
        mundane_maps[room_name] = [[char for char in line] for line in mundane_map.split('\n')]

    return recursive_maps, mundane_maps

def print_grid(grid):
    for row in grid:
        print(''.join(row))

def mundane_shortest_path(mundane_map, start_edge, end_edge):
    # print_grid(mundane_map)
    # print()
    height, width = len(mundane_map), len(mundane_map[0])

    if start_edge == 'left':
        start = (height // 2, 0)
    elif start_edge == 'right':
        start = (height // 2, width - 1)
    elif start_edge == 'top':
        start = (0, width // 2)
    else:
        start = (height - 1, width // 2)
    
    visited = [start]
    travel_queue = deque([(start, 0)])

    while len(travel_queue) != 0:
        (r,c), dist = travel_queue.popleft()
        
        if c == width - 1 and end_edge == 'right':
            return dist
        if c == 0 and end_edge == 'left':
            return dist
        if r == 0 and end_edge == 'top':
            return dist
        if r == height - 1 and end_edge == 'bottom':
            return dist

        # move right
        if c < width -1:
            if mundane_map[r][c+1] != '#' and (r, c+1) not in visited:
                visited.append((r, c+1))
                travel_queue.append(((r, c+1), dist+1))
        
        # move left
        if c > 0:
            if mundane_map[r][c-1] != '#' and (r, c-1) not in visited:
                visited.append((r, c-1))
                travel_queue.append(((r, c-1), dist+1))
        
        # move up
        if r > 0:
            if mundane_map[r-1][c] != '#' and (r-1, c) not in visited:
                visited.append((r-1, c))
                travel_queue.append(((r-1, c), dist+1))
        
        # move down
        if r < height - 1:
            if mundane_map[r+1][c] != '#' and (r+1, c) not in visited:
                visited.append((r+1, c))
                travel_queue.append(((r+1, c), dist+1))

def recursive_shortest_path(recursive_map, start_edge, end_edge, unit_path_dists):
    height, width = len(recursive_map), len(recursive_map[0])

    if start_edge == 'left':
        start = (height // 2, 0)
    elif start_edge == 'right':
        start = (height // 2, width - 1)
    elif start_edge == 'top':
        start = (0, width // 2)
    else:
        start = (height - 1, width // 2)
    
    # in queue, need to keep track of where we are, what direction we came from, and how many steps to get there
    # organize the queue by distance traveled (shortest distances are checked next first)
    states = [(0, start, start_edge)]

    # separately have a dict of visited spots and shortest distance so far to get there
    visited = {start: 0}

    while len(states) != 0:
        dist, (r,c), start_edge = heappop(states)
        room = recursive_map[r][c]

        # print((r,c), start_edge)

        # when we reach the end, add the final edge to edge for exiting the board
        if c == width - 1 and end_edge == 'right' and (start_edge, end_edge) in unit_path_dists[room].keys():
            return dist + unit_path_dists[room][(start_edge, end_edge)]
        if c == 0 and end_edge == 'left' and (start_edge, end_edge) in unit_path_dists[room].keys():
            return dist + unit_path_dists[room][(start_edge, end_edge)]
        if r == 0 and end_edge == 'top' and (start_edge, end_edge) in unit_path_dists[room].keys():
            return dist + unit_path_dists[room][(start_edge, end_edge)]
        if r == height - 1 and end_edge == 'bottom' and (start_edge, end_edge) in unit_path_dists[room].keys():
            return dist + unit_path_dists[room][(start_edge, end_edge)]
    
        # add a new spot to the queue if we haven't visited yet, or if the new way to get there is faster
        # update the distance by adding precalculated steps from edge to edge +1
        if c < width - 1 and start_edge != 'right' and (start_edge, 'right') in unit_path_dists[room].keys():
            updated_dist = dist + unit_path_dists[room][(start_edge, 'right')] + 1
            next_room = recursive_map[r][c+1]
            if (r, c+1) not in visited.keys():
                visited[next_room] = updated_dist
                heappush(states, (updated_dist, (r, c+1), 'left'))
            elif visited[next_room] > updated_dist:
                visited[next_room] = updated_dist
                heappush(states, (updated_dist, (r, c+1), 'left'))
        
        if c > 0 and start_edge != 'left' and (start_edge, 'left') in unit_path_dists[room].keys():
            updated_dist = dist + unit_path_dists[room][(start_edge, 'left')] + 1
            next_room = recursive_map[r][c-1]
            if (r, c-1) not in visited.keys():
                visited[next_room] = updated_dist
                heappush(states, (updated_dist, (r, c-1), 'right'))
            elif visited[next_room] > updated_dist:
                visited[next_room] = updated_dist
                heappush(states, (updated_dist, (r, c-1), 'right'))
        
        if r > 0 and start_edge != 'top' and (start_edge, 'top') in unit_path_dists[room].keys():
            updated_dist = dist + unit_path_dists[room][(start_edge, 'top')] + 1
            next_room = recursive_map[r-1][c]
            if (r-1, c) not in visited.keys():
                visited[next_room] = updated_dist
                heappush(states, (updated_dist, (r-1, c), 'bottom'))
            elif visited[next_room] > updated_dist:
                visited[next_room] = updated_dist
                heappush(states, (updated_dist, (r-1, c), 'bottom'))

        if r < height - 1 and start_edge != 'bottom' and (start_edge, 'bottom') in unit_path_dists[room].keys():
            updated_dist = dist + unit_path_dists[room][(start_edge, 'bottom')] + 1
            next_room = recursive_map[r+1][c]
            if (r+1, c) not in visited.keys():
                visited[next_room] = updated_dist
                heappush(states, (updated_dist, (r+1, c), 'top'))
            elif visited[next_room] > updated_dist:
                visited[next_room] = updated_dist
                heappush(states, (updated_dist, (r+1, c), 'top'))



def solve_p1(recursive_maps, mundane_maps, num_recur=8):
    # for each mundane map, find the shortest path from edge to edge
    edges = ['left', 'right', 'top', 'bottom']
    edge_combos = []
    for i in range(len(edges)):
        for j in range(i+1, len(edges)):
            edge_combos.append((edges[i], edges[j]))
    
    mundane_path_dists = {}
    
    for room in mundane_maps.keys():
        mundane_path_dists[room] = {}
        for edge_combo in edge_combos:
            path_length = mundane_shortest_path(mundane_maps[room], edge_combo[0], edge_combo[1])
            
            if path_length is not None:
                mundane_path_dists[room][edge_combo] = path_length
                mundane_path_dists[room][(edge_combo[1], edge_combo[0])] = path_length

    # print(mundane_path_dists)
    # print()

    unit_path_dists = deepcopy(mundane_path_dists)

    # for each recursive map, find the shortest path from edge to edge
    # repeat this 8 times
    for i in range(num_recur+1):
        recursive_path_dists = {}
        for room in recursive_maps.keys():
            recursive_path_dists[room] = {}
            for edge_combo in edge_combos:
                # print(room, edge_combo)
                path_length = recursive_shortest_path(recursive_maps[room], edge_combo[0], edge_combo[1], unit_path_dists)
                
                if path_length is not None:
                    recursive_path_dists[room][edge_combo] = path_length
                    recursive_path_dists[room][(edge_combo[1], edge_combo[0])] = path_length

        unit_path_dists = deepcopy(recursive_path_dists)

    # print(recursive_path_dists)
    return recursive_path_dists['T'][('left', 'right')]
    

def main():
    file_path = 'puzzle12.txt'
    recursive_maps, mundane_maps = read_input(file_path)
    # print(recursive_maps)
    # print(mundane_maps)
    # for room in recursive_maps.keys():
    #     print(room)
    #     print_grid(recursive_maps[room])
    #     print()

    print(solve_p1(recursive_maps, mundane_maps))

if __name__ == "__main__":
    main()