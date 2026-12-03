# Lesson 12 – DNA

CS50x 2026 problem set solved in Python for IT 145-5. The program identifies a person from a DNA sequence by counting short tandem repeats (STRs) and comparing them with a CSV database.

```
$ python dna.py databases/large.csv sequences/5.txt
Lavender
```

## How it works

1. Checks that it got exactly two command-line arguments; otherwise prints a usage message and exits with status 1.
2. Reads the database with `csv.DictReader`. The STRs to count come from the header row, so nothing is hard-coded and both databases work.
3. Reads the DNA sequence file.
4. For each STR, `longest_match(sequence, subsequence)` finds the longest run of **consecutive** repeats (`AGATAGAT` is a run of 2, `AGATCAGAT` is a run of 1).
5. Prints the name of the person who matches on every STR, or `No match`.

## Testing

`longest_match` was tested on its own first, on strings made by hand:

```
>>> longest_match("AGATAGAT", "AGAT")   # 2
>>> longest_match("AGATCAGAT", "AGAT")  # 1
>>> longest_match("TTTT", "AGAT")       # 0
```

Then on the small database (`sequences/1.txt` → Bob, `2.txt` → No match, `4.txt` → Alice) and the large one (`5.txt` → Lavender). All check50 tests pass (`check50 cs50/problems/2026/x/dna`).
