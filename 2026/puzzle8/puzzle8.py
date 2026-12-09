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
    return extended_seed[password_info['Password start']-1:password_info['Password start']-1+password_info['Password length']]

def main():
    file_path = 'puzzle8.txt'
    password_info = read_input(file_path)

    print(password_info)
    # print(extend_seed('abcde', 68))
    print(solve_p1(password_info))

if __name__ == "__main__":
    main()