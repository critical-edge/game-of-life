## Log 1: remove comments and spare newlines
- Bytes: 9,191 -> 9,110 (-81)
- What: deleted comments and blank lines that were only there for readability.
- Why it's shorter: they don't affect what the program does, but they're bytes in the file.
- Cost: none
- Output: same seed, same output.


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
- Output: same

### Dead end: grid = [grid[i][j]=True for (i,j) in coordinates]
- Failed: syntax error. Assignment is a statement and a comprehension needs
  an expression. It also builds a new list instead of editing one.
- Instead: used the for loop method

## Log3: removed another redundant else statement
- Bytes: 1,448 -> 1,381 (-67)
- Why: due to the grid list already by default containing false this allowed me to remove an else statement that handled dead cells
- Output: same


## Log4: simplified the rule checking
- Bytes: 1,381 -> 1,318 (-63)
- Why: using an 'or' operation allowed me to get rid of another elseif statement
- Output: same

## Log 5: rule tweaks and simplifying the neighbour count
- Bytes: 1318 -> TBD (TBD)
- Why: combined or removed redundant conditions in the rule check, and replaced the nested counting loops with sum() over a generator that has several for clauses.
- Idea source: I used an LLM for research and found that sum() can take multiple for loops inside it. I rewrote it in my own form.
- How the cell itself is excluded: ___
- Output checked: TBD

### Dead end: skipping the cell itself with a range step
- Tried: removing the check for the cell itself with
      for x in range(-1,2):
          for y in range(-1,2,2):
- Failed: a step of 2 gives only -1 and 1 for y, so the whole centre column of the 3x3 block was never checked. That dropped two real neighbours as well as the cell itself.
- Caught by: comparing the output with the readable version.
- Learned: a step in range skips values, so it can't be used to skip one offset. sum() over a generator replaced the nested loops instead.
Log 5: 1318 -> 968 (-350). Output same. Fill in the rest tomorrow.