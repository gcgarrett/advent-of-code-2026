# Day 4: Perilous Pier

Solution for Day 4 of the 2026 Advent of Code. Implements a solution to find the minimum number of instructions required for each barcode and then returns the sum of those. Running the `pier` program with no flags will treat each line of the input as an individual barcode. Running the program with the `-c` or `--concat-barcodes` flag will concatenate each line of the input file into one long barcode.

## running
* Python: `python pier.py`
  * optional flag: `-c` or `--concat-barcodes`

## output
Prints the total number of required instructions for the barcode(s) in the supplied `puzzle_input` file. If no flag is set, then each line is treated as an individual barcode, and if the `-c` or `--concat-barcodes` flag is set then each line is concatenated into one barcode
