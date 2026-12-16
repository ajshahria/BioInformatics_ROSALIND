import sys


def de_bruijn_graph(patterns):
    if not patterns or not patterns[0]:
        raise ValueError("At least one nonempty k-mer is required.")

    k = len(patterns[0])
    graph = {}

    for pattern in patterns:
        if len(pattern) != k:
            raise ValueError("All k-mers must have the same length.")

        prefix = pattern[:-1]
        suffix = pattern[1:]

        if prefix not in graph:
            graph[prefix] = []
        # Each occurrence contributes an edge, even if it is repeated.
        graph[prefix].append(suffix)

    return graph


def main():
    patterns = sys.stdin.read().split()
    graph = de_bruijn_graph(patterns)

    for node in sorted(graph):
        print(node + " -> " + ",".join(sorted(graph[node])))


if __name__ == "__main__":
    main()
