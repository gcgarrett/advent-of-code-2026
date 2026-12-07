import getopt
import logging
import sys

logging.basicConfig(level=logging.INFO)

CONCAT_BARCODES = False

# command line arguments
#   -c --concat-barcodes: concatenates the barcodes into a single one
opts, args = getopt.getopt(sys.argv[1:], 'c', ['concat-barcodes'])

for opt, arg in opts:
    print(opt)
    if opt in ('-c', '--concat-barcodes'):
        CONCAT_BARCODES = True

f = open('./puzzle_input')

def find_number_of_unique_colors(barcode):
    unique_colors = set(barcode)
    unique_colors.discard('?')
    logging.debug(f'Set of unique colors: {unique_colors}')
    return len(unique_colors)

def chunks_match(chunks, chunk_len):
    target_chunk = ['?'] * chunk_len

    for chunk in chunks:
        for index, color in enumerate(chunk):
            if (color == '?'):
                continue
            elif (target_chunk[index] == '?'):
                target_chunk[index] = color
            elif (target_chunk[index] != color):
                return False
            logging.debug(f'Updated target chunk: {target_chunk}')

    return True

def find_min_instructions(barcode, line_no):
    number_of_unique_colors = find_number_of_unique_colors(barcode)

    if (number_of_unique_colors < 2):
        logging.info(f'[{line_no}] Min instructions for {barcode} is 1')
        return 1

    barcode_list = list(barcode)

    for instruction_length in range(number_of_unique_colors, len(barcode) + 1):
        chunks = [barcode_list[i:i + instruction_length] for i in range(0, len(barcode_list), instruction_length)]
        logging.debug(chunks)
        if (chunks_match(chunks, instruction_length)):
            logging.info(f'[{line_no}] Min instructions for {barcode} is {instruction_length}')
            return instruction_length

    logging.info(f'[{line_no}] Min instructions for {barcode} is 0')
    return 0

barcodes = []
concatenated_barcode = ''

while(True):
    line = f.readline().strip()

    if line == '':
        break

    if CONCAT_BARCODES:
        concatenated_barcode += line
    else:
        barcodes.append(line)

if CONCAT_BARCODES:
    barcodes = [concatenated_barcode]

total_required_instructions = 0

for line_no, barcode in enumerate(barcodes):
    total_required_instructions += find_min_instructions(barcode, line_no)

logging.info(f'Total required instructions: {total_required_instructions}')
