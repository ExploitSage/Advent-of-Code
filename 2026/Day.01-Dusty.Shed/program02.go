package main

import (
	"os"
	"fmt"
	"bufio"
	"log"
	"strconv"
	"slices"
	"maps"
	"cmp"
)

func main() {
	scanner := bufio.NewScanner(os.Stdin)
	counts := map[int]int{}

	for scanner.Scan() {
		line := scanner.Text()
		value, err := strconv.Atoi(line)
		if err != nil {
			log.Fatal(err)
		}

		if _, exists := counts[value]; !exists {
			counts[value] = 0
		}
		counts[value] += 1
	}

	sortedKeys := slices.SortedFunc(maps.Keys(counts), func(a, b int) int {
		return cmp.Compare(counts[a],counts[b])
	})
	
	product := 1
	for _, k := range sortedKeys[:3] {
		product *= k
	}

	fmt.Println(product)
}
