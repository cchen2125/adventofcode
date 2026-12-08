def read_input(file_path):
    input = open(file_path, 'r').read().strip().splitlines()
    
    return input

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
    fully_connected = list(lights.keys())
    remove_list = []

    lights_copy = lights.copy()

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
        
        # print(len(fully_connected))
    
    return fully_connected
        

def main():
    file_path = 'puzzle6.txt'
    input = read_input(file_path)
    lights = get_light_connections(input)
    
    print(f'Part 1 Answer: {find_middle(lights)[0]}')

if __name__ == "__main__":
    main()