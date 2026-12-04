## ################################## ##
#### ### ### Advent of Code ### ### ####
# www.github.com/TeeJizzm/AdventOfCode #
## ################################## ##

## Day 04

############################
# Imports

import os

import tools.texttolists as tl

import itertools as it

############################
# Variables



############################
# Functions

def numGroups(line):
    n = len(line) # worst case
    print()


    for g in range(1, n):
        valid = True
        for i in range(g):
            group = [x for x in set(line[i::g]) if not x == "?"]
            print(group, len(group))
            if len(group) > 1:
                valid = False
                break
        if valid:
            print(g)
            return g

        

    # special case, all unique, groups = n
    return n


def day04(text):
    print("Day 04 - Perilous Pier")
    
    lines = tl.toLines(text)

    part1 = 0
    biglist = []

    for line in lines:
        biglist.extend(line)
        print()
        print(line)

        part1 += numGroups(line)

    

    part2 = numGroups(biglist)
    
    
    
    return part1, part2

############################
# Run main

if __name__ == "__main__":
    day = "day04/inc" 
    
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

    part1, part2 = day04(text)

    print("Part 1: ", part1)
    print("Part 2: ", part2)
    
########### EOF ############