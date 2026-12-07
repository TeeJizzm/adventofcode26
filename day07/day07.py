## ################################## ##
#### ### ### Advent of Code ### ### ####
# www.github.com/TeeJizzm/AdventOfCode #
## ################################## ##

## Day 07

############################
# Imports

import os

import tools.texttolists as tl

# Annoyingly needed to fix rounding
from fractions import Fraction as frac 

############################
# Variables

locations = {}

worddict = {}

############################
# Functions

def findXY(loc):

    global worrddict

    if loc in locations.keys(): # memory
        return locations[loc]
    
    elif worddict[loc][0] == "at":

        x, y = worddict[loc][-1].split(",")
        
        locations.update({loc: (int(x), int(y))})

        return int(x), int(y)

    elif worddict[loc][0] == "between":

        x1, y1 = findXY(worddict[loc][-3])
        x2, y2 = findXY(worddict[loc][-1])

        locations.update({loc: (frac(x1), frac(y1))})
        locations.update({loc: (frac(x2), frac(y2))})
        
        return frac((x1 + x2)/2), frac((y1 + y2)/2)

    else: # dx,dy from LOC

        dx, dy = worddict[loc][0].split(",")
        x2, y2 = findXY(worddict[loc][-1])
        
        x = frac(x2) + frac(dx)
        y = frac(y2) + frac(dy)

        locations.update({loc: (x, y)})

        return x, y

    return -1, -1
    





def day07(text):
    print("Day 07 - Lava Flows")
    
    global worddict
    worddict = {line[0]: line[2:] for line in tl.toTupleList(text, item=" ")}


    # fill known locations
    for line in worddict:
        if line[0] == "at":
            x, y = line[-1].split(",")
            locations.update({line[0]: (int(x), int(y))})


    part1 = findXY('SHOVEL')

    part2 = ""
    
    
    
    return part1, part2

############################
# Run main

if __name__ == "__main__":
    day = "day07/inc" 
    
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

    part1, part2 = day07(text)

    print("Part 1: ", part1)
    print("Part 2: ", part2)
    
########### EOF ############