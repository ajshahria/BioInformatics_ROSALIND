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


def eulerian_cycle(graph):
    remaining = {}
    balance = {}
    edge_count = 0

    for node, neighbors in graph.items():
        # Copy the lists so the original graph stays available.
        remaining[node] = list(reversed(neighbors))
        edge_count += len(neighbors)
        balance[node] = balance.get(node, 0) + len(neighbors)
        for neighbor in neighbors:
            balance[neighbor] = balance.get(neighbor, 0) - 1

    if edge_count == 0:
        raise ValueError("The graph must contain at least one edge.")
    if any(value != 0 for value in balance.values()):
        raise ValueError("Each node must have equal incoming and outgoing degrees.")

    start = next(node for node in remaining if remaining[node])
    stack = [start]
    cycle = []

    while stack:
        node = stack[-1]
        if remaining.get(node):
            stack.append(remaining[node].pop())
        else:
            cycle.append(stack.pop())

    cycle.reverse()
    if len(cycle) != edge_count + 1 or cycle[0] != cycle[-1]:
        raise ValueError("The graph does not have a cycle covering every edge.")

    # A cycle can be rotated without changing its edges. For consistent output,
    # start at the node with the most outgoing edges, breaking ties by label.
    start = max(graph, key=lambda node: (len(graph[node]), node))
    position = cycle.index(start)
    cycle = cycle[position:-1] + cycle[:position] + [start]

    return cycle


def main():
    graph = parse_adjacency_list(sys.stdin.read())
    print("->".join(eulerian_cycle(graph)))


if __name__ == "__main__":
    main()
