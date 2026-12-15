# Game of Life – Code Golf Development Log

## Log 1: Removing comments and unnecessary newlines
- **Bytes:** 9,191 → 9,110 (-81)
- **What:** Deleted comments and blank lines that were only there for readability.
- **Why:** They don't affect what the program does, but they still occupy bytes in the file.
- **Cost:** None.
- **Output:** Same seed, same output.

### Dead end: Assigning values inside a list comprehension
- **Tried:** `grid = [grid[i][j]=True for (i,j) in coordinates]`
- **Failed:** Syntax error. Assignment is a statement, whereas a comprehension requires an expression. It would also create a new list rather than modify the existing grid.
- **Instead:** Used a regular `for` loop to modify the grid directly.

## Log 2: Building grids at runtime and starting cells as False
- **Bytes:** 9,110 → 1,448 (-7,662)
- **What:** Replaced the two hand-written grid lists with list comprehensions and started all cells as `False`.
- **Why:** The source code only needs to contain the instructions for creating the grid, rather than every individual element. Starting all cells as dead also allowed me to remove an `else` branch, since I only needed to set the live cells.
- **Options:** Starting cells as `0` produced 1,567 bytes, while `False` produced 1,448 bytes. I expected `False` to be shorter, and it was. The removal of the `else` branch did not work with `0`, so these two choices weren't independent.
- **Chose:** `False`.
- **Cost:** The golfed version was 7.726 ms faster by median execution time.
- **Output:** Same.

## Log 3: Removing another redundant else statement
- **Bytes:** 1,448 → 1,381 (-67)
- **Why:** Since the grid already contained `False` by default, I could remove another `else` statement that explicitly handled dead cells.
- **Output:** Same.

## Log 4: Simplifying the rule checking
- **Bytes:** 1,381 → 1,318 (-63)
- **Why:** Using an `or` operation allowed me to remove another `elif` statement and combine conditions.
- **Output:** Same.

## Log 5: Rule tweaks and simplifying the neighbour count
- **Bytes:** 1,318 → 1,066 (-252)
- **Why:** Combined or removed redundant conditions in the rule check and replaced the nested neighbour-counting loops with `sum()` over a generator expression containing multiple `for` clauses.
- **Idea source:** I used an LLM for research and discovered that `sum()` can take a generator expression with multiple `for` clauses. I then rewrote the logic in my own form.
- **How the cell itself is excluded:** In this version, I used an `if` statement inside the `sum()` expression.
- **Output:** Same.

### Dead end: Skipping the cell itself with a range step
- **Tried:** Removing the check for the cell itself using:
  ```python
  for x in range(-1,2):
      for y in range(-1,2,2):
  ```
- **Failed:** A step of 2 gives only `-1` and `1` for `y`. This means the entire centre column of the 3×3 block was skipped, dropping two actual neighbours along with the cell itself.
- **Caught by:** Comparing the output with the readable version.
- **Learned:** A step in `range()` skips values, so it cannot be used to skip just one offset. The generator expression with `sum()` replaced the nested loops instead.

## Log 6: Simplifying the display loop
- **Bytes:** 1,066 → 968 (-98)
- **Why:** Replaced the display loops with `join()` over a generator expression. This builds each row in one expression and removes the need for a separate `line` variable.
- **Idea source:** GeeksforGeeks, while looking for a `sum()` equivalent for strings.
- **Output:** Checked and unchanged.

## Log 7: Dead-cell padding and simpler self-exclusion
- **Bytes:** 968 → 922 (-46)
- **Why:**
  - **Padding:** Surrounded the board with a border of permanently dead cells. This ensures that neighbour lookups never go outside the grid, removing the need for boundary checks.
  - **Self-exclusion:** Replaced `(x, y) != (0, 0)` with `x or y`, which evaluates to false only when both offsets are zero.
- **Idea source:** Both techniques were suggested by an LLM when I asked where bytes could be saved. I looked them up, understood them and implemented them myself.
- **Output:** Same.

## Log 8: Simplifying the Game of Life rule
- **Bytes:** 922 → 897 (-25)
- **Why:** With three neighbours, a cell becomes alive regardless of its previous state. With two neighbours, it keeps its current state. With any other number, it becomes dead. Therefore, the cell's previous state only matters when it has exactly two neighbours, allowing the rule to be expressed with fewer conditions.

| Neighbours | Next state |
|:---:|---|
| 3 | Alive, regardless of previous state |
| 2 | Same as its current state |
| Anything else | Dead |

- **Output:** Same.

## Log 9: Removing sample_list
- **Bytes:** 897 → 746 (-151)
- **Why:** `sample_list` only stored coordinates that were subsequently used to set the live cells. I changed the program to set each cell directly on the grid as its coordinates are generated. This removes both the list and the loop that previously read it.
- **Why it's safe:** The random draws happen in the same order as before, so the starting board remains identical for the same seed.
- **Output:** Same.

## Log 10: Replacing the while loop and removing extra spaces
- **Bytes:** 746 → 717 (-29)
  - Replacing the `while` loop with a `for` loop: 746 → 738 (-8).
  - Removing unnecessary spaces: 738 → 717 (-21).
- **Why:** A `for _ in range()` loop removed the counter variable and its increment step. Removing spaces that don't affect Python's interpretation also saves bytes.
- **Output:** Same.

## Log 11: Import and variable name shortening
- **Bytes:** 717 → 650 (-67)
- **Why:** Imported the random functions directly so that the module name didn't need to be repeated at every use. Also shortened variable names that appeared multiple times.
- **Output:** Same.

## Log 12: Hard-coding the seed and reducing indentation
- **Bytes:** 650 → 495 (-155)
- **Why:** The seed is now a fixed value in both files, removing the input call and its prompt text. I also reduced each indentation level from four spaces to one.
- **Cost:** To try another seed, I have to edit the `seed(...)` value in both files. My senior confirmed that hard-coding the seed was acceptable.
- **Output:** Same.

## Log 13: Using integers for cells and tuple offsets
- **Bytes:** 495 → 473 (-22)
- **Why:**
  - Replaced `False` and `True` with `0` and `1`. In Python, `0` behaves like `False` and `1` behaves like `True`. Booleans are also a subclass of integers, so the values still work in conditions, sums and subtraction without changing the algorithm.
  - Replaced `range(-1,2)` with a literal tuple containing the three offsets, which was shorter.
- **Why not earlier:** In Log 2, `False` saved more bytes than `0` because of the `else` branch I could remove. At that point, I hadn't yet found the later structure where integers became shorter.
- **Output:** Same.

## Log 14: Semicolons, one-line bodies and variable aliasing
- **Bytes:** 473 → 428 (-45)
- **Why:**
  - **Semicolons:** Allowed multiple simple statements to share one line. Loop and `if` bodies could also be placed on the same line as their headers. This removes newline and indentation characters. Although each semicolon costs one byte, the newline and indentation it replaces cost more.
  - **Variable aliasing:** Changed `range` to `r` and `randint` to `R`. This saves characters every time these functions are called, while only requiring one initial assignment. It pays off when the shorter name is used often enough.
  - Renamed `count` to `c` for the same reason.
- **Idea source:** Code-golfing documentation.
- **Output:** Same.
- **Performance:** The golfed version measured approximately 1.242× the reference program's speed in the later benchmark.

## Log 15: String indexing
- **Bytes:** 428 → 418 (-10)
- **Why:**
  - Replaced the conditional expression `"*" if g[i][j] else " "` with `" *"[g[i][j]]`.
  - Since the grid stores only `0` and `1`, I can use those values directly as string indices. Python uses zero-based indexing, so `0` selects a space and `1` selects an asterisk.
  - This removes the conditional expression and saves 10 bytes.
- **Idea source:** Experimenting with Python string indexing.
- **Output:** Same.

## Log 16: Consolidating initialisation statements
- **Bytes:** 418 → 408 (-10)
- **Why:**
  - Moved the initialisation statements onto a single line using semicolons.
  - This eliminated multiple newline and indentation characters without changing the execution order or program behaviour.
- **Output:** Same.

