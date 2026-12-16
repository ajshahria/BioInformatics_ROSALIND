import sys


def de_bruijn_graph(text, k):
    if k <= 0:
        raise ValueError("k must be a positive integer.")
    if k > len(text):
        raise ValueError("k cannot be greater than the length of Text.")

    graph = {}
    for start in range(len(text) - k + 1):
        kmer = text[start:start + k]
        prefix = kmer[:-1]
        suffix = kmer[1:]

        if prefix not in graph:
            graph[prefix] = []
        # Keep every occurrence, including repeated edges.
        graph[prefix].append(suffix)

    return graph


def main():
    tokens = sys.stdin.read().split()
    if len(tokens) != 2:
        raise ValueError("Expected k followed by Text.")

    k = int(tokens[0])
    graph = de_bruijn_graph(tokens[1], k)

    for node in sorted(graph):
        print(node + " -> " + ",".join(sorted(graph[node])))


if __name__ == "__main__":
    main()
