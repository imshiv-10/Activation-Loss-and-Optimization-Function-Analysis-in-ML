"""Breadth-first search tree construction utilities."""

from __future__ import annotations

from collections import deque
from typing import Dict, Hashable, List, Mapping, Optional, Sequence

Graph = Mapping[Hashable, Sequence[Hashable]]
Tree = Dict[Hashable, List[Hashable]]


def bfs_tree(graph: Graph, root: Hashable) -> Tree:
    """
    Build the BFS tree starting from the given root.

    Args:
        graph: Mapping from node -> list/tuple of neighbor nodes (undirected or directed).
        root: Node to start the BFS from.

    Returns:
        Dict describing the BFS tree as adjacency list (parent -> list of children).
    """

    if root not in graph:
        raise KeyError(f"Root node {root!r} not found in graph.")

    parents: Dict[Hashable, Optional[Hashable]] = {root: None}
    queue: deque[Hashable] = deque([root])

    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, ()):
            if neighbor not in parents:
                parents[neighbor] = node
                queue.append(neighbor)

    tree: Tree = {node: [] for node in parents}
    for child, parent in parents.items():
        if parent is not None:
            tree[parent].append(child)

    return tree


def bfs_parents(graph: Graph, root: Hashable) -> Dict[Hashable, Optional[Hashable]]:
    """Return parent mapping produced by BFS."""
    if root not in graph:
        raise KeyError(f"Root node {root!r} not found in graph.")

    parents: Dict[Hashable, Optional[Hashable]] = {root: None}
    queue: deque[Hashable] = deque([root])

    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, ()):
            if neighbor not in parents:
                parents[neighbor] = node
                queue.append(neighbor)

    return parents


if __name__ == "__main__":
    sample_graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }

    tree = bfs_tree(sample_graph, "A")
    for parent, children in tree.items():
        print(f"{parent} -> {children}")
