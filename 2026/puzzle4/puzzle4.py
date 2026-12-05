def read_input(file_path):
    input = open(file_path, 'r').read().strip().splitlines()
    return input

def count_instructions(barcodes):
    count = 0
    for barcode in barcodes:
        count += fewest_instructions(barcode)
    return count

def fewest_instructions(barcode):
    barcode_list = list(barcode.strip('?'))

    if len(set(barcode_list) - {'?'}) <= 1:
        return 1

    for group_size in range(2, len(barcode_list)):
        if check_valid_group_size(barcode_list, group_size):
            return group_size
    return len(barcode_list)

def check_valid_group_size(barcode_list, group_size):
    for idx, letter in enumerate(barcode_list[:group_size]):
        placeholder = None
        for i in range(idx, len(barcode_list), group_size):
            if barcode_list[i] == '?':
                continue
            
            if letter == '?':
                if placeholder is None:
                    placeholder = barcode_list[i]
                    continue
                if barcode_list[i] != placeholder:
                    return False
                continue

            if barcode_list[i] != letter:
                return False
    return True


def main():
    file_path = 'puzzle4.txt'
    barcodes = read_input(file_path)
    instruction_count = count_instructions(barcodes)
    print(f'Part 1 Answer: {instruction_count}')

    combined_barcode = ''.join(barcodes)
    fewest_instructions_count = fewest_instructions(combined_barcode)
    print(f'Part 2 Answer: {fewest_instructions_count}')
if __name__ == "__main__":
    main()