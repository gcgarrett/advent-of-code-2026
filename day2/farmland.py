import logging

logging.basicConfig(level=logging.INFO)

WAYPOINTS = ['r', 'o', 'y', 'g', 'b', 'v']

f = open('./puzzle_input')

program = f.readline()

total_distance = 0

def distance_to_waypoint(start, waypoint):
    logging.info(f'Looking for next waypoint {waypoint}')
    distance = 1
    next_waypoint_index = (start + distance) % len(WAYPOINTS)
    next_waypoint = WAYPOINTS[next_waypoint_index]

    while(next_waypoint is not waypoint):
        logging.debug(f'Next waypoint: {next_waypoint}')
        distance += 1
        next_waypoint_index = (start + distance) % len(WAYPOINTS)
        next_waypoint = WAYPOINTS[next_waypoint_index]
    
    return distance

for waypoint in program:
    total_distance += distance_to_waypoint(total_distance, waypoint)

logging.info(f'Total distance: {total_distance}')
