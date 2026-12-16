# Game of Life, golfed: 9,191 -> 408 bytes

*Hamarc first-year recruitment task, software domain. Mourya Teja Nayaka, ECE (VLSI), NIT Warangal.*

## Repo

**https://github.com/critical-edge/game-of-life**

**Files:** `life_readable.py`, `life_golfed.py`, `check.py` (output comparison), [`log.md`](log.md) (the full golf log).

**Please ignore `benchmark_gol.py`.** It is an old timing script that used to work, back when the seed was read from `input()`. I tried to remove it from the repo but it didn't work, so it is still there. `check.py` does the timing now.

---

## At a glance

| | Readable | Golfed |
|---|---|---|
| Size | 9,060 bytes | **408 bytes** |
| Lines | 121 | 13 |

There is a small difference in the number of bytes shown in Windows and GitHub. This is mainly due to different ways line breaks are stored (CRLF vs LF). With LF line endings the sizes are 8,940 and 396 bytes.

Both files print identical output for the same seed. This was checked by running both and comparing the results. The readable file is 9,060 bytes in its final form. The log starts at 9,191 because the early version I used to take user provided seed from `input()`; that statement was removed later, which is why the final readable file is smaller.

```
Start  ████████████████████████████████████████ 9,191
Log 1  ████████████████████████████████████████ 9,110
Log 2  ██████ 1,448
Log 3  ██████ 1,381
Log 4  ██████ 1,318
Log 5  █████ 1,066
Log 6  ████ 968
Log 7  ████ 922
Log 8  ████ 897
Log 9  ███ 746
Log 10 ███ 717
Log 11 ███ 650
Log 12 ██ 495
Log 13 ██ 473
Log 14 ██ 428
Log 15 ██ 418
Log 16 ██ 408
```

About a 22x reduction. The biggest drop was from logic reductions and simplifications, not tricks: building the grids at runtime (-7,662), dropping the intermediate `sample_list` (-151), and replacing the nested counting loops with `sum()` (-252).

---

## The program

A 32x32 grid was used as the Game of Life board. 40% of the cells start out as alive (409 of 1,024), chosen at random. The program then prints the board as ASCII art after each update, with `*` for a live cell and a space for a dead one, for 4 generations.

**Setup decisions**
- **Why Game of Life:** I also looked at the Brainfuck interpreter, which has a smaller spec and is probably easier to golf. I chose Game of Life because I was more excited about it, and it gave me more design decisions to think through and write about.
- **409 cells:** 40% of 1,024 is 409.6, so I used 409.
- **Fixed seed (0) and 4 generations:** This was done so that the output of both the files can be compared. To change the seed, change the value inside `seed(...)`.
- **Edges:** cells outside the board are dead.
- **One character per cell:** `*` and a space, as the task suggests. The board looks tall in a terminal because characters are taller than they are wide, so I left it.
- **Where the logs began:** the early logs were measured while the seed was still read from `input()`. It was replaced by a fixed seed in Log 12.

**How to run**
```
python life_readable.py
python life_golfed.py
```

---

## How I approached the readable version

My first approach was a visual one. I imagined the board as a grid and stored it as a two-dimensional list of 32 rows by 32 cells, where the cells change over time to run the simulation. The idea partly comes from my earlier projects with connected changes, like the Snake game: when one part of the snake's body moves, the other parts move to follow. A change in one place affects the others, and I carried that way of thinking over to the Game of Life. I also work visually in general, so the first step was always to picture the problem.

I broke it into four steps.

1. **Sampling.** How do I get the set of coordinates for the live cells? I used a simple, easy-to-understand method: pick a random integer from 0 to 31 for the row and another for the column, which gives a coordinate pair. If a pair was already chosen, it's skipped, and a loop only counts a pair when it is new. It's primitive and not cost-effective, but it was the first approach.
2. **Placing the cells in the grid.** A nested `for` loop with an `if`: if a coordinate is alive it gets a star, and if it is dead it gets a space. At first I wrote the grids out as variables in the code, because I was focused on visualizing them.
3. **The rules, and a new grid.** The rules have to be applied to every cell according to its neighbours, and repeated, so I put them in a loop. I went over the rules several times because I kept getting them wrong, and I ended up with a ladder of `if`/`else` statements. Reading the neighbours needed a boundary check to avoid going out of range, which is expensive, and another nested loop. The new cells go into a new grid, so the old one isn't changed while I'm still reading it.
4. **Print and repeat.** Print the new grid, then loop.

This version is not cost-effective, but every step is separate, which makes it easy to explain.

---

## How I checked the outputs

My main method was `check.py`, a script that runs the readable and golfed files and compares their outputs byte for byte. I ran it after every change, before measuring the size and writing the log entry, so a change that altered the output was caught straight away. While the seed was still read from `input()`, it compared several different seeds. After I hard-coded the seed (Log 12), it runs the same seed, alternating the two files over many runs to keep the timing fair, and reports the median time difference after 1,000 runs. `check.py` was written by an LLM, not by me. I ran it after every change and read its results.

The runtime figures in the log came from timing scripts that report the median time over repeated runs, including Python startup: first the old `benchmark_gol.py`, later `check.py`.

---

## Limitations

- The golfed file is hard to read and hard to change. The readable file is the one to read.
- The seed (0) and the number of generations (4) are fixed in both files.
- I compared the outputs across several seeds while the seed was still an input, and over 1,000 runs of the fixed seed (0) after I hard-coded it. I haven't proved the two files are identical for every possible seed.

---

## Use of LLMs

The task allows LLMs for research while looking for ways to save bytes. So I decided to make the best of the opportunity by using them as follows:

**What I did myself**
- Designed the readable version and wrote both programs.
- Chose each change in the golf log, implemented it myself, and then checked it with `check.py` before moving on.
- Made the decisions recorded in the log: what to keep, what to drop, and when to stop.

**Where LLMs helped**
- **ChatGPT:** I pasted my code in and asked where bytes could be saved. Examples: the `sum()` over a generator in Log 5 and `x or y` in Log 7. For each suggestion I decided to try to understand and it then implemented it myself
- **Claude:** Used it as a project partner by having it check outputs before check.py was made and also using it as a white board when coming up with ideas and refining them including some parts of this document (the format as well cause this is my first time writing a writeup for any of my projects)
- **`check.py`:** the comparison and timing script which was written by an LLM. (I wanted to try writing it myself but ran into a couple of issues, mostly due to my lack of experience with system modules in Python.) The programs it tests are mine.
- I did not paste LLM-generated code as the final result.

---

## What I learned

**Logic first.** The vast majority of the savings came from changing the algorithm, not the syntax. The biggest single saving overall was creating the grids at runtime instead of storing them in the file, and that was a logical change. Reducing the number of `for` loops is another example. It was already on my mind when I wrote the readable version, but implementing it showed me how useful it is.

**Generator expressions.** I had learned them once and never really used them. So when I finally got to use `sum()` and `.join()` over a generator (Logs 5 and 6) I was pleasantly surprised how powerful they are, and that not everything has to be stored in a variable. Sometimes the data can be generated and thrown away immediately, which saves the space of a variable name.

**Semicolons.** I had never used them before. They reminded me of C++, where the semicolon marks the end of a statement. Here they let me put several statements on one line.

**Syntax tricks come second.** The syntax tricks were tempting during my initial research, but it was a good idea to stick to the algorithm first, because the overall reduction from syntax was small compared to the algorithmic changes.

**Conditionals can shrink a lot.** I got rid of several `else` statements just by changing my approach to the conditional ladder. For example, starting the grid with `False` instead of blank strings removed one `else`, and later switching to `0` and `1` simplified it further. That was one of the best things I learned.

**`0` and `1` behave like `False` and `True`.** This was the most surprising thing for me. I had never come across it, and I will probably use it in my own code from now on.

**Pad the grid.** When you implement a boundary on a grid, it can be worthwhile to extend the grid to include the boundary. In the Game of Life, a border of dead cells removed my boundary check, since with a list there is always a risk of going out of bounds. With the padding, every cell has 8 neighbours, and some of them are just empty. I hadn't used this approach before (an LLM suggested it, see Log 7, and I implemented it), and I will take it with me.

**Golfing costs readability.** If I opened my readable file in a couple of months, I could probably explain it after a quick read. I can't say the same about the golfed file: I opened it the next day and was stuck staring at it.

**Dead ends.** There weren't many, but a couple were interesting: assigning inside a list comprehension (a syntax error, because assignment is a statement), and stepping a `range` by 2 to skip the cell itself (it dropped a whole column of neighbours, and I caught it by comparing the outputs). Both are in the log.

Overall, it was a fun experiment.

---

## Golf log

The full log has one entry per step, with the byte counts, the reasoning, the dead ends and the output check. The more detailed, raw version is in [`log.md`](log.md) in this repo. A summary:

| Log | Change | Bytes saved |
|----:|--------|------------:|
| 1 | Removed comments and spare newlines | 81 |
| 2 | Built the grids at runtime with comprehensions; cells start as `False` | 7,662 |
| 3 | Removed a redundant `else` | 67 |
| 4 | Combined branches with `or` | 63 |
| 5 | `sum()` over a generator for the neighbour count | 252 |
| 6 | `join()` for the display | 98 |
| 7 | Dead-cell padding; `x or y` to exclude the cell itself | 46 |
| 8 | Simplified the rule by cases | 25 |
| 9 | Removed `sample_list` | 151 |
| 10 | `for` loop for the generations; extra spaces | 29 |
| 11 | Import style and shorter variable names | 67 |
| 12 | Hard-coded the seed; one-space indents | 155 |
| 13 | `0` and `1` for cells; tuple offsets | 22 |
| 14 | Semicolons, one-line bodies, variable aliases | 45 |
| 15 | String indexing for the display | 10 |
| 16 | Reused the alias, cached the cell value, merged setup lines | 10 |
| | **Total** | **8,783** |

---

## References

- [Tips for golfing in Python](https://codegolf.codidact.com/posts/283981)
- [Python String join() method](https://www.geeksforgeeks.org/python/python-string-join-method/) (GeeksforGeeks)
- [sum() function in Python](https://www.geeksforgeeks.org/python/sum-function-python/) (GeeksforGeeks)
- [Generators in Python](https://www.geeksforgeeks.org/python/generators-in-python/) (GeeksforGeeks)
- The Hamarc recruitment task document
