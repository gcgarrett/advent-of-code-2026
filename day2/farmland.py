import getopt
import logging
import sys

logging.basicConfig(level=logging.INFO)

WAYPOINTS = ['r', 'o', 'y', 'g', 'b', 'v']
# Weights for reordering the program to maximize travel distance
WEIGHTS = {
    'r': 6,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}
MAXIMIZE_DISTANCE = False

# command line arguments
#   -m --maximize-distance: maximizes the distance traveled by the robot
opts, args = getopt.getopt(sys.argv[1:], 'm', ['maximize-distance'])

for opt, arg in opts:
    print(opt)
    if opt in ('-m', '--maximize-distance'):
        MAXIMIZE_DISTANCE = True

f = open('./puzzle_input')

program = f.readline()

# If we are maximizing the distance the robot travels, we need to reorder the
# program so the robot goes to the next most distant waypoint.
if MAXIMIZE_DISTANCE:
    program = sorted(program, key=lambda waypoint: WEIGHTS[waypoint], reverse=True)
    logging.debug(f'New program: {program}')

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
