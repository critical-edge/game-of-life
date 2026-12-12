## Log 1: remove comments and spare newlines
- Bytes: 9,191 -> 9,110 (-81)
- What: deleted comments and blank lines that were only there for readability.
- Why it's shorter: they don't affect what the program does, but they're bytes in the file.
- Cost: none
- Output checked: same seed, same output.


## Log 2: build the grids at runtime, start cells as False
- Bytes: 9,110 -> 1,448 (-7662)
- What: replaced the two hand-typed grid lists with comprehensions, and
  started the cells as False.
- Why: the source holds the recipe for the list, not every element.
  Starting everything dead also let me drop an else branch, since I only
  need to set the alive cells.
- Options: start cells as 0 (1567 bytes) or False (1448 bytes), a
  difference of 119. I expected False to win, and it did. The else removal
  doesn't work with 0, so the two choices weren't independent.
- Chose: False
- Cost: golfed was 7.726 ms faster medianly

Dead end: grid = [grid[i][j]=True for (i,j) in coordinates]
- Failed: syntax error. Assignment is a statement and a comprehension needs
  an expression. It also builds a new list instead of editing one.
- Instead: used the for loop method

## Log3: removed another reductant else statement
- Bytes: 1,448 -> 1,381 (-67)
- Why: due to the grid list already by default containing false this allowed me to remove an else statement that handled dead cells
- Output: same


## Log4: simplified the rule checking
- Bytes: 1,381 -> 1,318 (-63)
- Why: using an 'or' operation allowed me to get rid of another elseif statement
- Output: same