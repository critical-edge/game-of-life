# Game of Life, golfed
 
Hamarc first-year recruitment task, software domain (code golf).
By Mourya Teja Nayaka, ECE (VLSI), NIT Warangal.
 
A 32x32 Game of Life (40% of cells start alive, printed with `*` and a space, 4 generations), written twice:
 
| File | What it is | Size |
|---|---|---|
| [`life_readable.py`](life_readable.py) | Readable version | 9,060 bytes |
| [`life_golfed.py`](life_golfed.py) | Golfed version | 408 bytes |
 
Sizes are as measured on Windows (CRLF line endings); with LF line endings they are 8,940 and 396 bytes.
 
Both print identical output for the same seed (fixed to `seed(0)` in both files).
 
## Read this first
 
- **[WRITEUP.md](WRITEUP.md)**: the decisions, what I learned, how I checked the output, and where I used LLMs.
- **[log.md](log.md)**: the full step-by-step golf log (9,191 to 408 bytes), with the reasoning and dead ends.
- [`check.py`](check.py): compares the output of the two files and times them.
- `benchmark_gol.py`: an old timing script, ignore it.
 
## Run
 
```
python life_readable.py
python life_golfed.py
```
 