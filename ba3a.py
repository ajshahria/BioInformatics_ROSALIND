import sys


def string_composition(text, k):
    if k <= 0:
        raise ValueError("k must be a positive integer.")
    if k > len(text):
        raise ValueError("k cannot be greater than the length of Text.")
    return sorted(text[start:start + k] for start in range(len(text) - k + 1))


def main():
    tokens = sys.stdin.read().split()
    if len(tokens) != 2:
        raise ValueError("Expected k followed by Text.")

    k = int(tokens[0])
    print("\n".join(string_composition(tokens[1], k)))


if __name__ == "__main__":
    main()