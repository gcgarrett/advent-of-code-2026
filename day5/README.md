# Day 5: Rhythmic Factory

Solution for Day 5 of the 2026 Advent of Code. Implements a solution to sum the number of possible values for the microwave buttons. Running `factory` with no flags will take a brute force approach, leveraging the `itertools.product` method to generate all possible combinations of a maximum of 3 button presses and then calculates the value for each combination and sums it. Running the program with the `-c` or `--compiling` flag will allow for more button presses, but limit the displayed value to only 4 digits. A BFS approach is used here, with branches being pruned if the value produced has already been seen.

## running
* Python: `python factory.py`
  * optional flag: `-c` or `--compiling`

## output
Prints the sum of the possible numbers produced by the button set defined in `puzzle_input` file. If no flag is set, then only sets of a maximum of 3 button presses are calculated, and if the `-c` or `--compiling` flag is set then the possible numbers are limited to 4 digits.
