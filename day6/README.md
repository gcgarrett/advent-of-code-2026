# Day 6: Obscured Airfield

Solution for Day 6 of the 2026 Advent of Code. For part 1, implements a solution to find the middle light ID using a method that calculates the distances of every light from each of the corner lights and determines which light is equidistant from all 4. This value is then printed to the console. For part 2, walks the graph of light connections to create a grid, where the starting corner is coordinate 0,0, and then assigning a coordinate to each of the lights once they are visited. Then the correct symmetrical operation and offset is determined based on the 3 hard-coded coordinates for lights 1, 2, and 3. Then is then applied to light 2026 and the value is printed to the console. The target light for part 2 can be controlled using the `-t` or `--target` flag, passing in a new value.

## running
* Python: `python airfield.py`
  * optional flag: `-t` or `--target`

## output
Prints the ID of the middle light and the coordinates of the target light to the console
