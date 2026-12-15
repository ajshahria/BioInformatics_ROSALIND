import sys


def distance_between_pattern_and_strings(pattern, dna):
    k = len(pattern)
    if k == 0:
        raise ValueError("Pattern must not be empty.")
    if not dna:
        raise ValueError("At least one DNA string is required.")

    distance = 0
    for text in dna:
        if len(text) < k:
            raise ValueError("Each DNA string must be at least as long as Pattern.")
        distance += min(
            sum(pattern[index] != text[start + index] for index in range(k))
            for start in range(len(text) - k + 1)
        )
    return distance


def main():
    tokens = sys.stdin.read().split()
    if len(tokens) < 2:
        raise ValueError("Expected a Pattern followed by one or more DNA strings.")

    print(distance_between_pattern_and_strings(tokens[0], tokens[1:]))


if __name__ == "__main__":
    main()