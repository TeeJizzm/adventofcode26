/* ################################## ##
#### ### ### Advent of Code ### ### ####
# www.github.com/TeeJizzm/AdventOfCode #
## ################################## */

// Day 01

// -----------------------------------

package main

// Imports
import (
	// Input/Output
	"fmt"
	"os"

	// String manipulation
	"strings"
	//"strconv"
	// Other required imports
	"sort"
)

/* -----------------------------------
// Functions */

func main() {
	fmt.Println("Day 01 - Dusty Shed")

	// ------------ File -------------

	//*/ - File switch
	file, err := os.ReadFile("day01/inc/ex.txt")
	/*/ //
	file, err := os.ReadFile("day01/inc/in.txt")
	// --- End --- */

	if err != nil {
		fmt.Println(err)
	}

	// Added fix for Windows newline
	text := strings.ReplaceAll(string(file), "\r\n", "\n")
	//fmt.Print(text)

	// ----------- Setup -------------

	lines := strings.Split(text, "\n")

	// map of container id (converted to int) and a frequency count of that id
	freq := make(map[int]int)
	for _, line := range lines {
		var a int
		_, err = fmt.Sscan(line, &a)
		if err != nil {
			panic(err)
		}

		freq[a]++ // frequency count
	}

	//fmt.Println(freq)

	// structure of id and count
	type entry struct {
		id  int
		cnt int
	}

	// create sortable list of the frequency count using the struct
	entries := make([]entry, 0, len(freq))
	for x, y := range freq {
		entries = append(entries, entry{x, y})
	}

	// Sort by count
	sort.Slice(entries, func(i, j int) bool {
		return entries[i].cnt > entries[j].cnt // sort ascending
	})

	var part1 int = 1
	var part2 int = 1

	// calc from 3 most common
	for _, e := range entries[:3] {
		part1 *= e.id
	}

	// calc from 3 least common
	for _, e := range entries[len(entries)-3:] {
		part2 *= e.id
	}

	// ----------- Output ------------

	fmt.Println("Part 1:", part1)
	fmt.Println("Part 2:", part2)
}

// -----------------------------------
