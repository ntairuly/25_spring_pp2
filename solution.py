from __future__ import annotations

import sys
from dataclasses import dataclass
from typing import Optional, List


@dataclass
class Node:
    value: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None


def build_bst_from_insertion_order(order: List[int]) -> Optional[Node]:
    """Build a BST by inserting keys sequentially (true insertion order).

    Assumes all keys are distinct.
    """
    if not order:
        return None

    root = Node(order[0])
    for key in order[1:]:
        current = root
        while True:
            if key < current.value:
                if current.left is None:
                    current.left = Node(key)
                    break
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(key)
                    break
                current = current.right

    return root


def compute_diameter_in_nodes(root: Optional[Node]) -> int:
    """Compute the diameter (longest path) measured in number of nodes.

    Uses iterative post-order traversal to compute subtree heights and the
    maximum path length (in edges), then converts to nodes.
    """
    if root is None:
        return 0

    max_path_edges = 0
    heights: dict[int, int] = {}

    stack: List[tuple[Optional[Node], bool]] = [(root, False)]
    while stack:
        node, visited = stack.pop()
        if node is None:
            continue
        if not visited:
            stack.append((node, True))
            stack.append((node.right, False))
            stack.append((node.left, False))
        else:
            left_height = heights.get(id(node.left), 0)
            right_height = heights.get(id(node.right), 0)
            # Update diameter in edges via path through this node
            if left_height + right_height > max_path_edges:
                max_path_edges = left_height + right_height
            # Store height of this node
            heights[id(node)] = max(left_height, right_height) + 1

    # Convert edges to nodes: edges + 1
    return max_path_edges + 1 if max_path_edges > 0 else 1


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    values = data[1:1 + n]
    if len(values) != n:
        # If fewer values provided than n, use what we have
        values = values[:n]
    root = build_bst_from_insertion_order(values)
    ans = compute_diameter_in_nodes(root)
    print(ans)


if __name__ == "__main__":
    main()
