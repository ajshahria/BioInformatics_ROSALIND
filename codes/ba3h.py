import sys

from codes.ba3e import de_bruijn_graph
from codes.ba3g import eulerian_path


def string_reconstruction(k, patterns):
    if k <= 0:
        raise ValueError("k must be a positive integer.")
    if not patterns:
        raise ValueError("At least one k-mer is required.")
    for pattern in patterns:
        if len(pattern) != k:
            raise ValueError("Every k-mer must have length k.")

    # For k = 1, any ordering of the single characters is valid.
    if k == 1:
        return "".join(patterns)

    graph = de_bruijn_graph(patterns)
    path = eulerian_path(graph)

    # Start with the first node, then add each following node's last letter.
    letters = [path[0]]
    for node in path[1:]:
        letters.append(node[-1])

    return "".join(letters)


def main():
    tokens = sys.stdin.read().split()
    if len(tokens) < 2:
        raise ValueError("Expected k followed by one or more k-mers.")

    k = int(tokens[0])
    patterns = tokens[1:]
    print(string_reconstruction(k, patterns))


if __name__ == "__main__":
    main()
