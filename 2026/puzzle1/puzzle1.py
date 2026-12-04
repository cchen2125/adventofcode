def read_input(file_path):
    input = open(file_path, 'r').read().strip().splitlines()
    id_list = [int(id) for id in input]
    return id_list

def count_occurences(id_list):
    id_counts = {}
    for id in id_list:
        if id not in id_counts:
            id_counts[id] = 0
        id_counts[id] += 1
    return id_counts

def top_n_occurences(id_counts, n):
    sorted_counts = sorted(id_counts.items(), key=lambda x: x[1], reverse=True)
    return [id for id, count in sorted_counts[:n]]

def bottom_n_occurences(id_counts, n):
    sorted_counts = sorted(id_counts.items(), key=lambda x: x[1])
    return [id for id, count in sorted_counts[:n]]

def solve_part1(id_list):
    id_counts = count_occurences(id_list)
    top_ids = top_n_occurences(id_counts, 3)

    multiplied_ids = top_ids[0]

    for id in top_ids[1:]:
        multiplied_ids *= id

    return multiplied_ids

def solve_part2(id_list):
    id_counts = count_occurences(id_list)
    bottom_ids = bottom_n_occurences(id_counts, 3)

    multiplied_ids = bottom_ids[0]

    for id in bottom_ids[1:]:
        multiplied_ids *= id

    return multiplied_ids

def main():
    file_path = 'puzzle1.txt'
    id_list = read_input(file_path)
    result = solve_part1(id_list)
    print(f'Part 1 Answer: {result}')

    result = solve_part2(id_list)
    print(f'Part 2 Answer: {result}')

if __name__ == '__main__':
    main()