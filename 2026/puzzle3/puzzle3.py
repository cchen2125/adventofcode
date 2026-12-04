def read_input(file_path):
    input = open(file_path, 'r').read().strip().splitlines()
    tree_map = [list(line) for line in input]
    return tree_map

def check_square(tree_map, row, col):
    num_rows = len(tree_map)
    num_cols = len(tree_map[0])

    count = 0

    for i in range(row+1, num_rows):
        if col + (i - row) >= num_cols:
            break
        if tree_map[i][col] == '.':
            continue
        if tree_map[i][col] == '#' and tree_map[row][col+(i - row)] == '#' and tree_map[i][col+(i - row)] == '#':
            count += 1
    return count

def count_squares(tree_map):
    num_rows = len(tree_map)
    num_cols = len(tree_map[0])

    count = 0

    for row in range(num_rows - 1):
        for col in range(num_cols - 1):
            if tree_map[row][col] == '#':
                count += check_square(tree_map, row, col)

    return count

def count_rotated_squares(tree_map):
    num_rows = len(tree_map)
    num_cols = len(tree_map[0])

    rotated_squares = set()

    for row in range(num_rows):
        for col in range(num_cols):
            for i in range(row, num_rows):
                for j in range(col, num_cols):
                    if row == i and col == j:
                        continue
                    
                    corner3 = ((row + (j-col)), (col - (i-row)))
                    corner4 = ((i + (j-col)), (j - (i-row)))
                    if out_of_bounds(corner3, num_rows, num_cols) or out_of_bounds(corner4, num_rows, num_cols):
                        continue
                    if tree_map[row][col] == '#' and tree_map[i][j] == '#' and tree_map[corner3[0]][corner3[1]] == '#' and tree_map[corner4[0]][corner4[1]] == '#':
                        rotated_squares.add(tuple(sorted(((row, col), (i, j), (corner3[0], corner3[1]), (corner4[0], corner4[1])))))

    return len(rotated_squares)

def out_of_bounds(corner, num_rows, num_cols):
    row, col = corner
    return row < 0 or row >= num_rows or col < 0 or col >= num_cols

def main():
    file_path = 'puzzle3.txt'

    tree_map = read_input(file_path)
    square_count = count_squares(tree_map)
    print(f'Part 1 Answer: {square_count}')

    rotated_square_count = count_rotated_squares(tree_map)
    print(f'Part 2 Answer: {rotated_square_count}')

if __name__ == "__main__":
    main()