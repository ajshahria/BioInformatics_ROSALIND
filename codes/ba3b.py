import sys


def string_spelled_by_genome_path(patterns):
    if not patterns or not patterns[0]:
        raise ValueError("At least one nonempty k-mer is required.")

    k = len(patterns[0])
    text = patterns[0]

    for i in range(1, len(patterns)):
        if len(patterns[i]) != k:
            raise ValueError("All k-mers must have the same length.")
        if patterns[i - 1][1:] != patterns[i][:-1]:
            raise ValueError("Consecutive k-mers must overlap by k - 1 symbols.")

        # The overlapping symbols are already in text.
        text += patterns[i][-1]

    return text


def main():
    patterns = sys.stdin.read().split()
    print(string_spelled_by_genome_path(patterns))


if __name__ == "__main__":
    main()
