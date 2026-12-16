import sys
from itertools import product

from codes.ba3e import de_bruijn_graph
from codes.ba3g import eulerian_path


def universal_circular_string(k):
    if k <= 0:
        raise ValueError("k must be a positive integer.")
    if k == 1:
        return "01"

    # Generate all 2**k binary k-mers.
    patterns = []
    for bits in product("01", repeat=k):
        patterns.append("".join(bits))

    graph = de_bruijn_graph(patterns)
    # This balanced graph has an Eulerian cycle, also an Eulerian path.
    path = eulerian_path(graph)

    letters = [path[0]]
    for node in path[1:]:
        letters.append(node[-1])
    text = "".join(letters)

    # The final k - 1 letters repeat the beginning of the circular string.
    return text[:2**k]


def main():
    tokens = sys.stdin.read().split()
    if len(tokens) != 1:
        raise ValueError("Expected a single integer k.")
    print(universal_circular_string(int(tokens[0])))


if __name__ == "__main__":
    main()
