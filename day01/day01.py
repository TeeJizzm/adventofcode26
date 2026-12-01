## ################################## ##
#### ### ### Advent of Code ### ### ####
# www.github.com/TeeJizzm/AdventOfCode #
## ################################## ##

## Day 01

############################
# Imports

import os

import tools.texttolists as tl

from collections import Counter

############################
# Variables



############################
# Functions


def day01(text):
    print("Day 01 - Dusty Shed")

    
    containers = [int(x) for x in tl.toLines(text)]

    c = Counter(containers)

    counts = c.most_common()

    part1 = counts[0][0] * counts[1][0] * counts[2][0]
    part2 = counts[-1][0] * counts[-2][0] * counts [-3][0]
    
    return part1, part2

############################
# Run main

if __name__ == "__main__":
    day = "day01/inc" 
    
    # Change file
    #######
    file = "ex.txt"
    file = "in.txt"
    #######
    
    # Get absolute filepath of file
    filepath = os.path.join(os.getcwd(), day, file)
    
    # Open file, clean up memory after
    with open(filepath, "r") as file:
        
        text = file.read() # Read data

    part1, part2 = day01(text)

    print("Part 1: ", part1)
    print("Part 2: ", part2)
    
########### EOF ############