## ################################## ##
#### ### ### Advent of Code ### ### ####
# www.github.com/TeeJizzm/AdventOfCode #
## ################################## ##

## Day 05

############################
# Imports

import os

import re

import tools.texttolists as tl

from itertools import product # not combinations or permutations

############################
# Variables





############################
# Functions


def process(btn, val):

    newval = 0

    if btn == "oct":
        newval = int(oct(val)[2:]) # save octal representation as new int
    
    elif btn == "bksp":
        if len(str(val)) == 1:
            newval = 0 # value cannot fall below 0
        else:
            newval = int(str(val)[:-1]) # delete smallest digit

    elif btn.__contains__("->"):
        a, b = re.findall(r"\d", btn)
        newval = int(re.sub(str(a), str(b), str(val))) # convert values

    elif btn.__contains__("/"):
        newval = val // int(btn[1:]) # floor divide

    elif btn.__contains__("*"):
        newval = val * int(btn[1:]) # multiply

    else:
        if val == 0:
            newval = int(btn) # add new value
        else:
            newval = int(str(val) + btn) # append value


    if len((str(newval))) > 4:
        return val # value too high, does nothing

    return newval

def getDistinctNums(buttons):
    dist = set()
    dist.add(0)

    # 1 button
    for button in buttons:
        dist.add(process(button, 0))

    for b in product(buttons, repeat=2):
        dist.add(process(b[0], process(b[1], 0)))


    for b in product(buttons, repeat=3):
        dist.add(process(b[0], process(b[1], process(b[2], 0))))

    return dist

def getDist2(buttons):
    done = False

    nums = set()
    nums.add(0)

    while done == False:
        n = nums.copy()
        for v in n:
             for b in buttons:
                nums.add(process(b, v))
        
        if nums == n:
            done = True

    return nums


def day05(text):
    print("Day 05 - *NAME*")
    
    buttons = re.findall(r"\[(.*?)\]", text)
    #print(buttons)

    distinct = getDistinctNums(buttons)
    dist2 = getDist2(buttons)
    #print(distinct)

    part1 = sum(distinct)
    
    part2 = sum(dist2)
    
    return part1, part2

############################
# Run main

if __name__ == "__main__":
    day = "day05/inc" 
    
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

    part1, part2 = day05(text)

    print("Part 1: ", part1)
    print("Part 2: ", part2)
    
########### EOF ############