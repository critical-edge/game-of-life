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
- Bytes: 1318 -> 1066 (-252)
- Why: combined or removed redundant conditions in the rule check, and replaced the nested counting loops with sum() over a generator that has several for clauses.
- Idea source: I used an LLM for research and found that sum() can take multiple for loops inside it. I rewrote it in my own form.
- How the cell itself is excluded: i used an if statement but put it inside the sum function
- Output: same

### Dead end: skipping the cell itself with a range step
- Tried: removing the check for the cell itself with
      for x in range(-1,2):
          for y in range(-1,2,2):
- Failed: a step of 2 gives only -1 and 1 for y, so the whole centre column of the 3x3 block was never checked. That dropped two real neighbours as well as the cell itself.
- Caught by: comparing the output with the readable version.
- Learned: a step in range skips values, so it can't be used to skip one offset. sum() over a generator replaced the nested loops instead.

## Log 6: simplify the display loop
- Bytes: 1066 -> 968 (-98)
- Why: replaced the display loops with join() over a generator expression, which builds each row in one expression and removes the `line` variable.
- Idea source: GeekforGeeks when i was looking for a sum() equivalent for strings
- Output checked: same

## Log 7: dead-cell padding, simpler self-exclusion
- Bytes: 968 -> 922 (-46)
- Why:
  - Padding: surrounded the board with a border of cells that stay dead, so neighbour lookups never leave the grid and the bounds check is gone.
  - Self-exclusion: replaced `(x, y) != (0, 0)` with `x or y`, which is false only when both offsets are 0.
- Idea source: both suggested by an LLM when I asked where bytes could be saved. I looked each up, understood it, and implemented it myself.
- Output: same

## Log 8: simplify the rule
- **Bytes:** 922 -> 897 (-25)
- **Why:** with 3 neighbours a cell is alive whether or not it was alive before. With 2 it keeps its current state. With anything else it is dead. So the cell's own state only matters in the 2-neighbour case, and the rule needs fewer conditions.

| Neighbours | Next state |
|------------|------------|
| 3 | alive (whether it was alive or dead) |
| 2 | same as its current state |
| anything else | dead |

- **Output:** same

## Log 9: remove sample_list
- **Bytes:** 897 -> 746 (-151)
- **Why:** sample_list only stored coordinates that were then used to set the live cells. I now set each cell on the grid directly as its coordinates are generated, which removes the list and the loop that read it.
- **Why it's safe:** the random draws happen in the same order as before, so the starting board is identical for the same seed.
- **Output:** same

## Log 10: for loop for the generations, extra spaces removed
- **Bytes:** 746 -> 717 (-29)
  - for loop in place of the while loop: 746 -> 738 (-8)
  - extra spaces removed: 738 -> 717 (-21)
- **Why:** a `for _ in range` loop removed the counter variable and its increment step. Removing spaces that don't change what the program does saves a byte each.
- **Output:** same

## Log 11: import and variable name shrinking
- **Bytes:** 717 -> 650 (-67)
- **Why:** imported the random functions so the module name isn't repeated at each use, and shortened the variable names, which are used many times.
- **Output:** same

## Log 12: hard-coded the seed in both files, smaller indents
- **Bytes:** 650 -> 495 (-155)
- **Why:** the seed is now a fixed value in both files, so there is no input call or prompt text to pay for. Each indent level now costs one character instead of four.
- **Cost:** to try another seed, edit the `seed(...)` value in both files. My senior confirmed hard-coding was fine.
- **Output:** same

## Log 13: ints for cells, tuple offsets
- **Bytes:** 495 -> 473 (-22)
- **Why:** replaced `False` and `True` with `0` and `1`. In Python `0` behaves like `False` and `1` like `True` (booleans are actually integers), so the cells still work in `if` tests, sums and subtraction, and the algorithm didn't change. Also replaced `range(-1,2)` with a literal tuple of the three offsets, which is shorter.
- **Why not earlier:** in Log 2, `False` saved more bytes than `0` because of the else I could remove, and I didn't yet know `0` and `1` behave like booleans. With the later structure, the ints work and are shorter.
- **Output:** same

## Log 14: semicolons, one-line bodies and variable aliasing
- **Bytes:** 473 -> 421 (-52)
- **Why:**
  - Semicolons let me put several simple statements on one line, and a loop or `if` body can sit on the same line as its header. That removes the newlines and the indentation of the lines I merged. Each semicolon costs one byte, but the newline and indent it replaces cost more.
  - Variable aliasing: `range` became `r` and `randint` became `R`. This pays off when a function is called many times, because the short name saves characters on every use, and the cost is one assignment. It only breaks even once the name is used often enough.
  - Renamed `count` to `c`, for the same reason.
- **Idea source:** the code golfing documentation.
- **Output:** same
- **Cost** the golfed code is 1.3x faster