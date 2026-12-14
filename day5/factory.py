import getopt
from itertools import product
import logging
import re
import sys

logging.basicConfig(level=logging.INFO)

COMPILING = False

# command line arguments
#   -c --compiling: allows for additional button presses when compiling
opts, args = getopt.getopt(sys.argv[1:], 'c', ['compiling'])

for opt, arg in opts:
    print(opt)
    if opt in ('-c', '--compiling'):
        COMPILING = True

if COMPILING:
    sys.setrecursionlimit(10000)

f = open('./puzzle_input')

BUTTONS = f.readline().strip().split(' ')

logging.debug(BUTTONS)

VISITED = set()

def apply_operation(value, operation):
    if match := re.search(r"\*([0-9]+)", operation):
        value *= int(match.group(1))
    elif match := re.search(r"\/([0-9]+)", operation):
        value //= int(match.group(1))
    elif match := re.search(r"([0-9]+)\-\>([0-9]+)", operation):
        value = int(str(value).replace(match.group(1), match.group(2)))
    elif operation == 'oct':
        value = int(format(value, 'o'))
    elif operation == 'bksp':
        value //= 10
    else:
        value = (value * 10) + int(operation)

    return value

def calculate_number(button_presses):
    number = 0

    for button_press in button_presses:
        operation = button_press[1:-1]
        number = apply_operation(number, operation)

    return number

def find_set_of_possible_numbers(number_of_button_presses):
    global VISITED
    possible_button_presses = list(product(BUTTONS, repeat=number_of_button_presses))
    possible_numbers = set()

    for button_presses in possible_button_presses:
        possible_number = calculate_number(button_presses)
        logging.debug(f'Button presses {button_presses} results in {possible_number}')
        possible_numbers.add(possible_number)
    
    VISITED |= possible_numbers

def sum_all_possible_four_digit_numbers_helper(value, button_press):
    global VISITED
    operation = button_press[1:-1]
    new_value = apply_operation(value, operation)

    if new_value in VISITED:
        return 0
    elif new_value >= 10000:
        return 0
    else:
        logging.debug(f'New value is: {new_value}')
        VISITED.add(new_value)
    
    return new_value + sum(sum_all_possible_four_digit_numbers_helper(new_value, button_press) for button_press in BUTTONS)

def sum_all_possible_four_digit_numbers():
    global VISITED
    start_val = 0
    VISITED.add(start_val)

    return sum(sum_all_possible_four_digit_numbers_helper(start_val, button_press) for button_press in BUTTONS)

sum_of_numbers = 0

if COMPILING:
    sum_of_numbers = sum_all_possible_four_digit_numbers()
else:
    for number_of_button_presses in range(0, 4):
        find_set_of_possible_numbers(number_of_button_presses)

    for possible_number in VISITED:
        logging.debug(f'Possible number: {possible_number}')
        sum_of_numbers += possible_number

logging.info(f'Sum of possible button press numbers: {sum_of_numbers}')
