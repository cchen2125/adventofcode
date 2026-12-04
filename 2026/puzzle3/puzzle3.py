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
    occupied = {
        (row, col)
        for row in range(num_rows)
        for col in range(num_cols)
        if tree_map[row][col] == '#'
    }
    points = sorted(occupied)
    rotated_squares = set()

    for index, (row, col) in enumerate(points):
        for other_index in range(index + 1, len(points)):
            other_row, other_col = points[other_index]
            if other_col < col:
                continue

            row_delta = other_row - row
            col_delta = other_col - col
            corner3 = (row + col_delta, col - row_delta)
            corner4 = (other_row + col_delta, other_col - row_delta)
            if (
                out_of_bounds(corner3, num_rows, num_cols)
                or out_of_bounds(corner4, num_rows, num_cols)
            ):
                continue
            if corner3 in occupied and corner4 in occupied:
                rotated_squares.add(
                    tuple(sorted(((row, col), (other_row, other_col), corner3, corner4)))
                )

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