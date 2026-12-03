from sys import stdin

aoc_input = stdin.read().splitlines()
trees = [(x,y) for y, row in enumerate(aoc_input) for x,column in enumerate(row) if column == "#"]

squares = 0
for idx, tree in enumerate(trees):
    for tree2 in trees[idx+1:]:
        if tree2[1] != tree[1]:
            break
        
        dx = tree2[0]-tree[0]
        dy = tree2[1]-tree[1]

        tree3 = (tree[0]+dy, tree[1]+dx)
        tree4 = (tree[0]+dx, tree[1]+dx)
        
        if tree3 in trees and tree4 in trees:
            squares += 1
print(squares)
