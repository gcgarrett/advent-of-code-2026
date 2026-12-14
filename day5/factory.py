from itertools import product
import logging
import re

logging.basicConfig(level=logging.INFO)

f = open('./puzzle_input')

BUTTONS = f.readline().strip().split(' ')

logging.debug(BUTTONS)

def calculate_number(button_presses):
    number = 0

    for button_press in button_presses:
        operation = button_press[1:-1]
        if match := re.search(r"\*([0-9]+)", operation):
            number *= int(match.group(1))
        elif match := re.search(r"\/([0-9]+)", operation):
            number //= int(match.group(1))
        elif match := re.search(r"([0-9]+)\-\>([0-9]+)", operation):
            number = int(str(number).replace(match.group(1), match.group(2)))
        elif operation == 'oct':
            number = int(format(number, 'o'))
        elif operation == 'bksp':
            number //= 10
        else:
            number = (number * 10) + int(operation)

    return number

def find_set_of_possible_numbers(number_of_button_presses):
    possible_button_presses = list(product(BUTTONS, repeat=number_of_button_presses))
    possible_numbers = set()

    for button_presses in possible_button_presses:
        possible_number = calculate_number(button_presses)
        logging.debug(f'Button presses {button_presses} results in {possible_number}')
        possible_numbers.add(possible_number)
    
    return possible_numbers

sum_of_numbers = 0
all_possible_numbers = set()

for number_of_button_presses in range(0, 4):
    all_possible_numbers |= find_set_of_possible_numbers(number_of_button_presses)

for possible_number in all_possible_numbers:
    logging.debug(f'Possible number: {possible_number}')
    sum_of_numbers += possible_number

logging.info(f'Sum of possible button press numbers: {sum_of_numbers}')
