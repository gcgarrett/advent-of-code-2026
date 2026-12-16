import getopt
from collections import defaultdict
import logging
import sys

logging.basicConfig(level=logging.DEBUG)

TARGET_LIGHT_ID = 2026

# command line arguments
#   -t --target-light: target light ID
opts, args = getopt.getopt(sys.argv[1:], 't:', ['target='])

for opt, arg in opts:
    if opt in ('-t', '--target'):
        TARGET_LIGHT_ID = str(arg)

logging.debug(f'Target light ID is: {TARGET_LIGHT_ID}')

LIGHT_MAP = defaultdict(list)

f = open('./test_input')

def number_of_connections(light_id):
    return len(LIGHT_MAP[light_id])

def find_corners():
    global LIGHT_MAP

    return [light_id for light_id in LIGHT_MAP.keys() if number_of_connections(light_id) == 2]

def calculate_size(start_id):
    size = 1
    visited = [start_id]
    next_id = LIGHT_MAP[start_id][0]

    while number_of_connections(next_id) > 2:
        logging.debug(f'Checking connections for ID {next_id}: {LIGHT_MAP[next_id]}')
        visited.append(next_id)
        next_id = next((light_id for light_id in LIGHT_MAP[next_id] if light_id not in visited and number_of_connections(light_id) < 4))
        size += 1

    return size

def calculate_distances(queue, distances, visited):
    global LIGHT_MAP
    if len(distances) < 5:
        logging.debug(f'Distance: {len(distances)}; visited: {len(visited)}')
        logging.debug(f'Queue: {len(queue)}')

    distances.append(queue)
    new_queue = set()

    for light_id in queue:
        visited.add(light_id)
        new_queue.update([c for c in LIGHT_MAP[light_id] if c not in visited])

    if not new_queue:
        return distances

    return calculate_distances(new_queue, distances, visited)

def find_middle_light_id(corner_graphs_map):
    first_corner = next(iter(corner_graphs_map))
    logging.debug(f'Max distance: {len(corner_graphs_map[first_corner])}')
    for index in range(0, len(corner_graphs_map[first_corner])):
        distance_sets = []
        for distance_array in list(corner_graphs_map.values()):
            distance_sets.append(distance_array[index])
        common_ids = set.intersection(*distance_sets)

        if common_ids:
            logging.info(f'Middle light ID is: {list(common_ids)[0]}')

def parse_line(line):
    global LIGHT_MAP

    light_id, connections_str = line.split('-')
    connections = connections_str.split(',')

    logging.debug(f'ID: {light_id} and connections: {connections}')

    LIGHT_MAP[light_id].extend(connections)

    for connection in connections:
        LIGHT_MAP[connection].append(light_id)

while(True):
    line = f.readline().strip()

    if line == '':
        break
    
    parse_line(line)

logging.debug(LIGHT_MAP)

# PART 1: Find the middle light ID
corners = find_corners()

for corner in corners:
    logging.debug(f'Corner {corner} connections: {LIGHT_MAP[corner]}')

corner_graphs_map = {}

for corner in corners:
    logging.debug(f'Corner: {corner}')
    queue = set()
    queue.add(corner)
    corner_graphs_map[corner] = calculate_distances(queue, [], set())

find_middle_light_id(corner_graphs_map)

# PART 2: Find the coordinates for the target light ID
start_corner = corners[0]

grid_size = calculate_size(start_corner)
logging.debug(f'Grid size: {grid_size}')

def walk_graph(start_id, prev_row = None, grid = {}, x = 0, y = 0):
    if start_id is None:
        return grid
    logging.debug(f'Start ID: {start_id}')
    row = [start_id]
    grid[start_id] = (x, y)

    start_connections = LIGHT_MAP[start_id]

    if prev_row is None:
        next_id, next_start_id = start_connections

        next_connections = LIGHT_MAP[next_id]

        while len(next_connections) == 3:
            x += 1
            row.append(next_id)
            grid[next_id] = (x, y)
            next_id = next((light_id for light_id in next_connections if light_id not in row and number_of_connections(light_id) < 4))
            next_connections = LIGHT_MAP[next_id]
        
        x += 1
        row.append(next_id)
        grid[next_id] = (x, y)
    else:
        next_id = None
        next_start_id = None

        for connection in start_connections:
            if connection in prev_row:
                continue
            else:
                next_connections = LIGHT_MAP[connection]
                if set.intersection(set(next_connections), set(prev_row)):
                    next_id = connection
                else:
                    next_start_id = connection
        
        next_connections = LIGHT_MAP[next_id]
        test_length = len(next_connections)

        while len(next_connections) == test_length:
            x += 1
            row.append(next_id)
            grid[next_id] = (x, y)
            next_id = next((light_id for light_id in next_connections if light_id not in row and light_id not in prev_row and set.intersection(set(LIGHT_MAP[light_id]), set(prev_row))))
            logging.debug(f'Next ID is: {next_id}')
            next_connections = LIGHT_MAP[next_id]
        
        x += 1
        row.append(next_id)
        grid[next_id] = (x, y)

    y += 1

    logging.debug(f'Next start: {next_start_id}; row: {row}, y: {y}')

    return walk_graph(next_start_id, row, grid, 0, y)

def apply_translation(translation_type, coordinates, max):
    x, y = coordinates

    match translation_type:
        case 1:
            return (max - x, y)
        case 2:
            return (x, max - y)
        case 3:
            return (max - x, max - y)
        case 4:
            return (y, x)
        case 5:
            return (max - y, x)
        case 6:
            return (y, max - x)
        case 7:
            return (max - y, max - x)
        case _:
            return (x, y)

def find_orientation(grid, id_1_target, id_2_target, id_3_target, max):
    id_1_current = grid['1']
    id_2_current = grid['2']
    id_3_current = grid['3']

    for translation_type in range(0, 8):
        id_1_new = apply_translation(translation_type, id_1_current, max)
        id_1_new_x, id_1_new_y = id_1_new
        id_1_target_x, id_1_target_y = id_1_target
        x_offset = id_1_target_x - id_1_new_x
        y_offset = id_1_target_y - id_1_new_y

        id_2_new_x, id_2_new_y = apply_translation(translation_type, id_2_current, max)
        id_3_new_x, id_3_new_y = apply_translation(translation_type, id_3_current, max)

        id_2_compare = (id_2_new_x + x_offset, id_2_new_y + y_offset)
        id_3_compare = (id_3_new_x + x_offset, id_3_new_y + y_offset)

        if id_2_compare == id_2_target and id_3_compare == id_3_target:
            return translation_type, (x_offset, y_offset)

grid = walk_graph(start_corner)
logging.debug(f'Grid:\n{grid}')
translation_type, offset = find_orientation(grid, (47,30), (29,59), (56,35), grid_size)
# test data coordinates
#translation_type, offset = find_orientation(grid, (11,20), (10,22), (12,20), grid_size)
target_id_current = grid[TARGET_LIGHT_ID]
target_id_new_x, target_id_new_y = apply_translation(translation_type, target_id_current, grid_size)
target_id_final = (target_id_new_x + offset[0], target_id_new_y + offset[1])
logging.info(target_id_final)
