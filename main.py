"""
A simplified implementation inspired by PyFoma's state-labeling traversal.

This program labels all states reachable from an initial state using
Breadth-First Search (BFS) or Depth-First Search (DFS).
"""

from collections import deque


def label_states_topology(graph, initial_state, strategy="bfs"):
    """
    Assign labels q0, q1, ... to states reachable from initial_state.

    Args:
        graph: Dictionary mapping each state to a list of outgoing states.
        initial_state: State where traversal starts.
        strategy: "bfs" or "dfs".

    Returns:
        Dictionary mapping each visited original state to its new label.
    """
    strategy = strategy.lower()
    if strategy not in ("bfs", "dfs"):
        raise ValueError("strategy must be 'bfs' or 'dfs'")

    # The deque stores discovered states waiting to be processed.
    pending = deque([initial_state])

    # Mark a state as discovered when it is added, preventing duplicates.
    discovered = {initial_state}

    # Store the new label for each state in traversal order.
    labels = {}

    while pending:
        # BFS removes from the left (FIFO); DFS removes from the right (LIFO).
        if strategy == "bfs":
            current = pending.popleft()
        else:
            current = pending.pop()

        labels[current] = f"q{len(labels)}"

        # Visit each outgoing neighbor.
        for neighbor in graph.get(current, []):
            if neighbor not in discovered:
                discovered.add(neighbor)
                pending.append(neighbor)

    return labels


def main():
    # Example graph: A branches to B and C; each branch continues once.
    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["E"],
        "D": [],
        "E": [],
    }

    print("Example graph:", graph)

    print("\nBFS labels:")
    print(label_states_topology(graph, "A", "bfs"))

    print("\nDFS labels:")
    print(label_states_topology(graph, "A", "dfs"))


if __name__ == "__main__":
    main()
