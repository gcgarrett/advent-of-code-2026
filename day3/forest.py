import getopt
import logging
import sys

logging.basicConfig(level=logging.INFO)

ROTATE_SQUARE = False

# command line arguments
#   -r --rotate-square: counts rotated squares
opts, args = getopt.getopt(sys.argv[1:], 'r', ['rotate-square'])

for opt, arg in opts:
    print(opt)
    if opt in ('-r', '--rotate-square'):
        ROTATE_SQUARE = True

f = open('./puzzle_input')

def create_grid():
    grid = []

    while(True):
        row = f.readline().strip()

        if row == '':
            break

        grid.append(list(row))

    return grid

def has_tree(position):
    return position == '#'

def detect_square_helper(grid, top_left_coord, top_right_coord, bottom_right_coord, bottom_left_coord):
    logging.debug(f'Corners: {top_left_coord}:{top_right_coord}:{bottom_right_coord}:{bottom_left_coord}')
    t_l_x, t_l_y = top_left_coord
    t_r_x, t_r_y = top_right_coord
    b_r_x, b_r_y = bottom_right_coord
    b_l_x, b_l_y = bottom_left_coord

    if has_tree(grid[t_l_y][t_l_x]) \
        and has_tree(grid[t_r_y][t_r_x]) \
        and has_tree(grid[b_r_y][b_r_x]) \
        and has_tree(grid[b_l_y][b_l_x]):
        logging.debug(f'Detected square at {t_l_x}:{t_l_y}')
        return 1

    return 0

def detect_rotated_squares(grid, row_index, col_index, size):
    count = 0
    offset = 0
    index_size = size - 1

    t_l_x = col_index
    t_l_y = row_index
    t_r_x = t_l_x + index_size
    t_r_y = t_l_y
    b_r_x = t_r_x
    b_r_y = t_r_y + index_size
    b_l_x = t_l_x
    b_l_y = t_l_y + index_size

    while(offset < (index_size)):
        t_l_c = (t_l_x + offset, t_l_y)
        t_r_c = (t_r_x, t_r_y + offset)
        b_r_c = (b_r_x - offset, b_r_y)
        b_l_c = (b_l_x, b_l_y - offset)

        count += detect_square_helper(grid, t_l_c, t_r_c, b_r_c, b_l_c)
        offset += 1

    return count

def detect_non_rotated_square(grid, row_index, col_index, size):
    index_size = size - 1

    t_l_x = col_index
    t_l_y = row_index
    t_r_x = t_l_x + index_size
    t_r_y = t_l_y
    b_r_x = t_r_x
    b_r_y = t_r_y + index_size
    b_l_x = t_l_x
    b_l_y = t_l_y + index_size
    t_l_c = (t_l_x, t_l_y)
    t_r_c = (t_r_x, t_r_y)
    b_r_c = (b_r_x, b_r_y)
    b_l_c = (b_l_x, b_l_y)

    return detect_square_helper(grid, t_l_c, t_r_c, b_r_c, b_l_c)

def detect_squares(grid, row_index, col_index, size):
    if ROTATE_SQUARE:
        return detect_rotated_squares(grid, row_index, col_index, size)

    return detect_non_rotated_square(grid, row_index, col_index, size)

def count_squares(grid):
    grid_size = len(grid)
    count = 0

    for row_index, row in enumerate(grid):
        for col_index, col in enumerate(row):
            if has_tree(col) or ROTATE_SQUARE:
                max_size = min((grid_size - row_index), (grid_size - col_index))
                logging.debug(f'Max size is: {max_size}')
                for square_size in range(2, max_size + 1):
                    logging.debug(f'Square size is: {square_size}')
                    count += detect_squares(grid, row_index, col_index, square_size)

    return count


GRID = create_grid()

logging.debug(GRID)

logging.info(count_squares(GRID))
