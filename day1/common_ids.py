from collections import defaultdict
from functools import reduce
import getopt
import logging
import sys

logging.basicConfig(level=logging.INFO)

MOST_COMMON_IDS = False

# command line arguments
#   -m --most-common-ids: returns the multiplication of the 3 most common ids
opts, args = getopt.getopt(sys.argv[1:], 'm', ['most-common-ids'])

for opt, arg in opts:
    print(opt)
    if opt in ('-m', '--most-common-ids'):
        MOST_COMMON_IDS = True

f = open('./puzzle_input')

id_counts = defaultdict(int)

while(True):
    line = f.readline()

    if line == '':
        break

    current_id = int(line)
    logging.debug(f'Current ID: {current_id}')
    id_counts[current_id] += 1

sorted_id_counts = sorted(id_counts.items(), key=lambda item: item[1], reverse=MOST_COMMON_IDS)
logging.debug(f'Sorted ID counts: {sorted_id_counts}')
top_3_ids = list(map(lambda item: item[0], sorted_id_counts[:3]))
logging.debug(f'Top 3 IDs: {top_3_ids}')
solution = reduce(lambda acc, curr: acc * curr, top_3_ids, 1)
logging.info(f'Solution: {solution}')
