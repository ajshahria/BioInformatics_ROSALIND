import sys


def parse_adjacency_list(text):
    tokens = text.replace("->", " -> ").split()
    if not tokens or len(tokens) % 3 != 0:
        raise ValueError("Expected adjacency entries such as 0 -> 1,2.")

    graph = {}
    for i in range(0, len(tokens), 3):
        if tokens[i + 1] != "->":
            raise ValueError("Each adjacency entry must contain ->.")
        node = tokens[i]
        neighbors = tokens[i + 2].split(",")
        if "" in neighbors:
            raise ValueError("Neighbor labels must not be empty.")
        if node not in graph:
            graph[node] = []
        graph[node].extend(neighbors)

    return graph


def eulerian_path(graph):
    remaining = {}
    balance = {}
    edge_count = 0

    for node, neighbors in graph.items():
        remaining[node] = list(reversed(neighbors))
        edge_count += len(neighbors)
        balance[node] = balance.get(node, 0) + len(neighbors)
        for neighbor in neighbors:
            balance[neighbor] = balance.get(neighbor, 0) - 1

    if edge_count == 0:
        raise ValueError("The graph must contain at least one edge.")

    starts = []
    ends = []
    for node, difference in balance.items():
        if difference == 1:
            starts.append(node)
        elif difference == -1:
            ends.append(node)
        elif difference != 0:
            raise ValueError("The graph does not have an Eulerian path.")

    if len(starts) == 1 and len(ends) == 1:
        # The start has one more outgoing edge than incoming edge.
        start = starts[0]
    elif not starts and not ends:
        # An Eulerian cycle is also an Eulerian path.
        start = next(node for node in remaining if remaining[node])
    else:
        raise ValueError("The graph does not have an Eulerian path.")

    stack = [start]
    path = []
    while stack:
        node = stack[-1]
        if remaining.get(node):
            stack.append(remaining[node].pop())
        else:
            path.append(stack.pop())

    path.reverse()
    if len(path) != edge_count + 1:
        raise ValueError("The graph has edges unreachable from the starting node.")

    return path


def main():
    graph = parse_adjacency_list(sys.stdin.read())
    print("->".join(eulerian_path(graph)))


if __name__ == "__main__":
    main()
