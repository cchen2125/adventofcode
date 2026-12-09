import math

def read_input(file_path):
    input = open(file_path, 'r').read().strip().splitlines()

    password_info = {}
    for line in input:
        key, value = line.split(': ')
        try: 
            value = int(value)
        except:
            pass
        password_info[key] = value
    
    return password_info

def extend_seed(seed, length):
    iteration = 0
    while len(seed) < length:
        seed += seed[iteration:2*iteration+1][::-1]
        iteration += 1
    return seed

def solve_p1(password_info):
    extended_seed = extend_seed(password_info['Seed'], password_info['Password start'] + password_info['Password length'] - len(password_info['Seed']))
    # print(extended_seed)
    # print(len(extended_seed))
    return extended_seed[password_info['Password start']-1:password_info['Password start']-1+password_info['Password length']]

def solve_p2(password_info, start_extra):
    # minimum length of the full string that would be needed to get the password
    total_req_length = int(start_extra + password_info['Password start'] + password_info['Password length'] - len(password_info['Seed']))

    # number of iterations to get to the full string length
    n = math.floor(-0.5 + 0.5 * (1+8*total_req_length)**0.5) +1
    full_extended_length = (n)*(n+1)//2 + len(password_info['Seed'])
    # print(n)
    # print(total_req_length)
    # print(full_extended_length)

    # the last n characters are from index n:2n+1, get a string of that length and index for what would have been the end of the full string
    short_req_length = 2*n+1 + len(password_info['Seed'])
    extended_seed = extend_seed(password_info['Seed'], short_req_length)
    # print(extended_seed)

    full_extended_end = extended_seed[n-1:2*n-1][::-1]
    # print(full_extended_end)

    # index for the password
    start_idx_from_end = -1*(full_extended_length - (start_extra + password_info['Password start']))-1
    # print(start_idx_from_end)
    return full_extended_end[start_idx_from_end:start_idx_from_end + password_info['Password length']]

def main():
    file_path = 'puzzle8.txt'
    password_info = read_input(file_path)

    print(password_info)
    print(f'Part 1 answer: {solve_p1(password_info)}')
    
    # start_extra = 0
    start_extra = 100000000000000
    print(f'Part 2 answer: {solve_p2(password_info, start_extra)}')


    





if __name__ == "__main__":
    main()