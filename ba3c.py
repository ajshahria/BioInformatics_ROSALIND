import sys


def overlap_graph(patterns):
    if not patterns or not patterns[0]:
        raise ValueError("At least one nonempty k-mer is required.")

    k = len(patterns[0])
    prefixes = {}

    for pattern in sorted(patterns):
        if len(pattern) != k:
            raise ValueError("All k-mers must have the same length.")

        prefix = pattern[:-1]
        if prefix not in prefixes:
            prefixes[prefix] = []
        prefixes[prefix].append(pattern)

    graph = {}
    for pattern in sorted(patterns):
        suffix = pattern[1:]
        if suffix in prefixes:
            graph[pattern] = prefixes[suffix]

    return graph


def main():
    patterns = sys.stdin.read().split()
    graph = overlap_graph(patterns)

    for pattern, neighbors in graph.items():
        print(pattern + " -> " + ",".join(neighbors))


if __name__ == "__main__":
    main()
