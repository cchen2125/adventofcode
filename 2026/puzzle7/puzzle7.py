def read_input(file_path):
    input = open(file_path, 'r').read().strip().splitlines()

    return input

def process_locations(instructions):
    known_locations = {}
    between_locations = {}
    boundary_locations = {}
    relative_locations = {}
    all_locations = set()

    for line in instructions:
        split_line = line.split(' ')
        all_locations.add(split_line[0])
        
        if split_line[2] == 'at':
            coords = split_line[-1].split(',')
            known_locations[split_line[0]] = (int(coords[0]), int(coords[1]))
        elif split_line[2] == 'between':
            all_locations.add(split_line[3])
            all_locations.add(split_line[5])
            between_locations[split_line[0]] = (split_line[3], split_line[5])
            boundary_locations[split_line[3]] = (split_line[0], split_line[5])
            boundary_locations[split_line[5]] = (split_line[0], split_line[3])
        else:
            all_locations.add(split_line[-1])
            dist = split_line[2].replace('+', '').split(',')
            relative_locations[split_line[0]] = (int(dist[0]), int(dist[1]), split_line[-1])

    return known_locations, between_locations, relative_locations, boundary_locations, all_locations

def find_location(loc_name, known_locations, between_locations, relative_locations, boundary_locations):
    
    if loc_name in known_locations:
        return known_locations[loc_name], known_locations
    
    if loc_name in between_locations:
        p1, known_locations = find_location(between_locations[loc_name][0], known_locations, between_locations, relative_locations, boundary_locations)
        p2, known_locations = find_location(between_locations[loc_name][1], known_locations, between_locations, relative_locations, boundary_locations)
        known_locations[loc_name] = ((p1[0] + p2[0]) // 2, (p1[1] + p2[1]) // 2)
        return known_locations[loc_name], known_locations

    if loc_name in relative_locations:
        dist_x, dist_y, target_loc = relative_locations[loc_name]
        target_pos, known_locations = find_location(target_loc, known_locations, between_locations, relative_locations, boundary_locations)
        known_locations[loc_name] = (target_pos[0] + dist_x, target_pos[1] + dist_y)
        return known_locations[loc_name], known_locations

    if loc_name in boundary_locations:
        middle_loc, other_boundary_loc = boundary_locations[loc_name]
        middle_pos, known_locations = find_location(middle_loc, known_locations, between_locations, relative_locations, boundary_locations)
        other_boundary_pos, known_locations = find_location(other_boundary_loc, known_locations, between_locations, relative_locations, boundary_locations)
        known_locations[loc_name] = (2 * middle_pos[0] - other_boundary_pos[0], 2 * middle_pos[1] - other_boundary_pos[1])
        return known_locations[loc_name], known_locations

    return None, known_locations

def main():
    file_path = 'puzzle8.txt'
    instructions = read_input(file_path)
    known_locations, between_locations, relative_locations, boundary_locations, all_locations = process_locations(instructions)
    # non_key_locations = all_locations - set(known_locations.keys()) - set(between_locations.keys()) - set(relative_locations.keys()) - set(boundary_locations.keys())
    # print(f'Non-key locations: {non_key_locations}')
    # print(len(all_locations))
    # print(len(non_key_locations))

    shovel_location, updated_known_locations = find_location('SHOVEL', known_locations, between_locations, relative_locations, boundary_locations)

    print(f'Part 1 Answer: {shovel_location}')

    # x_location = find_location('X', updated_known_locations, between_locations, relative_locations, boundary_locations)[0]
    # print(f'Part 2 Answer: {x_location}')

if __name__ == "__main__":
    main()