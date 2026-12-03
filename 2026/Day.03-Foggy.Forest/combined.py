from sys import stdin

aoc_input = stdin.read().splitlines()
trees = [(x,y) for y, row in enumerate(aoc_input) for x,column in enumerate(row) if column == "#"]
forest = [[True if column == "#" else False for column in row] for row in aoc_input]
height = len(aoc_input[0])

squares1 = 0
squares2 = 0
for idx, tree in enumerate(trees):
    for tree2 in trees[idx+1:]:
        dx = tree2[0]-tree[0]
        dy = tree2[1]-tree[1]

        tree3 = (tree[0]-dy, tree[1]+dx)
        tree4 = (tree[0]+dx-dy, tree[1]+dx+dy)
        
        if tree[0] >= tree2[0] or tree[1] > tree2[1] \
          or 0 > tree3[0] or tree3[0] > tree[0] \
          or tree[1] > tree3[1] or tree3[1] >= height \
          or tree3[0] >= tree4[0] or tree4[0] > tree2[0] \
          or tree3[1] > tree4[1] or tree4[1] >= height:
            continue
        
        if forest[tree3[1]][tree3[0]] and forest[tree4[1]][tree4[0]]:
            if tree2[1] == tree[1]:
                squares1 += 1
            squares2 += 1
print(squares1)
print(squares2)
