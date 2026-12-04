## ################################## ##
#### ### ### Advent of Code ### ### ####
# www.github.com/TeeJizzm/AdventOfCode #
## ################################## ##

## Day 03

############################
# Imports

import os

import tools.texttolists as tl
from tools.grids import findLocs

from numpy import subtract

############################
# Variables



############################
# Functions

def day03(text):
    print("Day 03 - Foggy Forest")
    
    grid = tl.toGrid(text)
    trees = findLocs(grid, "#")



    count = 0
    rcount = 0

    size = len(grid)

    for tree in trees:
        for i in range(1, size - max(tree)):
            if (tree[0]+i, tree[1]+i) in trees and (tree[0]+i, tree[1]) in trees and (tree[0], tree[1]+i) in trees:
                count += 1
            

    print(count)

    part1 = count

    for tree in trees:
        for tree2 in trees:
            if tree2[0] < tree[0] or tree2[1] <= tree[1] or tree2 == tree:
                continue
            
            
            delta = tuple(subtract(tree2, tree))
            #print(tree, tree2, delta)

            if (tree[0]+delta[1], tree[1]-delta[0]) in trees and\
                (tree2[0]+delta[1], tree2[1]-delta[0]) in trees:
                #print("tree found: ", tree, tree2, (tree[0]+delta[1], tree[1]-delta[0]), (tree2[0]+delta[1], tree2[1]-delta[0]), "d:", delta)
                rcount += 1
            


    part2 = rcount
    
    
    
    return part1, part2

############################
# Run main

if __name__ == "__main__":
    day = "day03/inc" 
    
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

    part1, part2 = day03(text)

    print("Part 1: ", part1)
    print("Part 2: ", part2)
    
########### EOF ############