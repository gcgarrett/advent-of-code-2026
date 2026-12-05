# Day 3: Foggy Forest

Solution for Day 3 of the 2026 Advent of Code. Implements a solution to count the number of squares in the provided map. Running the `forest` program with no flags will return the number of squares where trees occur at the corners. Running the `forest` program with the `-r` or `--rotate-square` flag will count all of the rotated squares as well. This solution for counting the rotated squares is not performant, but did eventually find the right solution.

## running
* Python: `python forest.py`
  * optional flag: `-r` or `--rotate-square`

## output
Prints the number of squares for the given map where a square is defined as having 4 trees, one at each corner if no flags are set, and then the number of rotated squares if the `-r` or `--rotate-square` flag is set
