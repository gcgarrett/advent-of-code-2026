from enum import Enum
import logging
import re

logging.basicConfig(level=logging.INFO)

f = open('./puzzle_input')

LOCATION_INSTRUCTIONS = {}

class Instruction_Operator(Enum):
    AT = 1
    BETWEEN = 2
    FROM = 3
    UNKNOWN = 4

class Instruction:
    operator = None
    parameters = []

    def __init__(self, instruction):
        at_match = re.fullmatch(r"at (\d+,\d+)", instruction)
        between_match = re.fullmatch(r"between ([A-Z]+) and ([A-Z]+)", instruction)
        from_match = re.fullmatch(r"([+-]\d+,[+-]\d+) from ([A-Z]+)", instruction)

        if at_match:
            self.operator = Instruction_Operator.AT
            coordinates = tuple(map(int, at_match.group(1).split(',')))
            self.parameters = [coordinates]
        elif between_match:
            self.operator = Instruction_Operator.BETWEEN
            self.parameters = [between_match.group(1), between_match.group(2)]
        elif from_match:
            self.operator = Instruction_Operator.FROM
            coordinates = tuple(map(int, from_match.group(1).split(',')))
            self.parameters = [from_match.group(2), coordinates]
        else:
            self.operator = Instruction_Operator.UNKNOWN

    def __str__(self):
        return f'{self.operator}: {self.parameters}'

def find_location(location):
    logging.debug(f'Finding location {location}')
    instruction = LOCATION_INSTRUCTIONS[location]

    match instruction.operator:
        case Instruction_Operator.AT:
            logging.debug(f'At {instruction.parameters[0]}')
            return instruction.parameters[0]
        case Instruction_Operator.BETWEEN:
            location_a, location_b = instruction.parameters
            logging.debug(f'Between {location_a}, {location_b}')
            location_a_x, location_a_y = find_location(location_a)
            location_b_x, location_b_y = find_location(location_b)
            return (
                (location_a_x + location_b_x) // 2,
                (location_a_y + location_b_y) // 2)
        case Instruction_Operator.FROM:
            from_location, difference = instruction.parameters
            logging.debug(f'From {from_location}: {difference}')
            from_location_x, from_location_y = find_location(from_location)
            difference_x, difference_y = difference
            return (from_location_x + difference_x, from_location_y + difference_y)
        case _:
            raise

def parse_line(line):
    location, instruction = line.split(' is ')
    LOCATION_INSTRUCTIONS[location] = Instruction(instruction)

while(True):
    line = f.readline().strip()

    if line == '':
        break

    parse_line(line)

for location, instructions in LOCATION_INSTRUCTIONS.items():
    logging.debug(f'{location} -> {instructions}')

target_location = find_location('SHOVEL')

logging.info(f'SHOVEL is at: {target_location[0]},{target_location[1]}')
