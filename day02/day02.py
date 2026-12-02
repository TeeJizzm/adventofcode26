## ################################## ##
#### ### ### Advent of Code ### ### ####
# www.github.com/TeeJizzm/AdventOfCode #
## ################################## ##

## Day 02

############################
# Imports

import os

import tools.texttolists as tl

from collections import Counter

############################
# Variables

waypoints = {
    "r" : 1,
    "o" : 2,
    "y" : 3,
    "g" : 4,
    "b" : 5,
    "v" : 6
}
############################
# Functions

def calc_moves(moves):

    pos = waypoints["r"]
    total = 0

    for point in moves:
        move = waypoints[point] - pos
        pos += move
        if move < 1:
            move += 6
        
        total += move

    return total


def day02(text):
    print("Day 02 - Fulminating Farmland")

    part1 = calc_moves(text)

    counts = Counter(text)
    order = ""

    for p in "rvbgyo":
        order += counts[p] * p
    
    part2 = calc_moves(order)
    
    
    
    return part1, part2

############################
# Run main

if __name__ == "__main__":
    day = "day02/inc" 
    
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

    part1, part2 = day02(text)

    print("Part 1: ", part1)
    print("Part 2: ", part2)
    
########### EOF ############