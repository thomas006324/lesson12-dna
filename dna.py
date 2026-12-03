import csv
import sys


def main():
    # Need exactly two arguments: the database and the sequence file
    if len(sys.argv) != 3:
        print("Usage: python dna.py data.csv sequence.txt")
        sys.exit(1)

    # Read the database; DictReader gives each person as a dictionary
    with open(sys.argv[1]) as file:
        reader = csv.DictReader(file)
        people = list(reader)
        # The header (minus "name") tells us which STRs to count
        strs = reader.fieldnames[1:]

    # Read the DNA sequence into one string
    with open(sys.argv[2]) as file:
        dna = file.read().strip()

    # Longest run of each STR in this DNA
    counts = {}
    for s in strs:
        counts[s] = longest_match(dna, s)

    # Find the person whose numbers match on every STR
    for person in people:
        if all(int(person[s]) == counts[s] for s in strs):
            print(person["name"])
            return

    print("No match")


def longest_match(sequence, subsequence):
    """Return the longest number of times subsequence repeats in a row in sequence."""
    longest = 0
    length = len(subsequence)

    # Try starting a run at every position in the sequence
    for start in range(len(sequence)):
        run = 0
        i = start

        # Keep counting while the next chunk is the subsequence again (consecutive)
        while sequence[i:i + length] == subsequence:
            run += 1
            i += length

        # Remember the best run seen so far
        longest = max(longest, run)

    return longest


if __name__ == "__main__":
    main()
