import logging

logging.basicConfig(level=logging.DEBUG)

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
    logging.debug(f'Position has tree? {position == "#"}')
    return position == '#'

def detect_square(grid, row_index, col_index, size):
    logging.debug(f'Testing for square at {row_index}:{col_index} of size {size}')
    index_size = size - 1
    if has_tree(grid[row_index][col_index]) \
        and has_tree(grid[row_index][col_index + index_size]) \
        and has_tree(grid[row_index + index_size][col_index]) \
        and has_tree(grid[row_index + index_size][col_index + index_size]):
        logging.debug(f'Detected square at {row_index}:{col_index} of size {size}')
        return 1

    return 0

def count_squares(grid):
    grid_size = len(grid)
    count = 0

    for row_index, row in enumerate(grid):
        for col_index, col in enumerate(row):
            if has_tree(col):
                logging.debug(f'Found tree at {row_index}:{col_index}')
                max_size = min((grid_size - row_index), (grid_size - col_index))
                logging.debug(f'Max size is: {max_size}')
                for square_size in range(2, max_size + 1):
                    logging.debug(f'Square size is: {square_size}')
                    count += detect_square(grid, row_index, col_index, square_size)

    return count


GRID = create_grid()

logging.debug(GRID)

logging.info(count_squares(GRID))
