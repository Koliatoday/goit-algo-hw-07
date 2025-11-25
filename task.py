""" Functions for searching maximum, minimum values, sum of keys
    in the Binary search tree """

from typing import Optional


class Node:
    """Binary Search Tree node that stores a key and child pointers."""
    def __init__(self, key: int):
        self.left: Optional['Node'] = None
        self.right: Optional['Node'] = None
        self.val: int = key


def insert(root: Optional[Node], key: int) -> Node:
    """Insert a key into the BST, returning the (possibly new) root.
    Args:
        root: The root node of the BST (can be None for empty tree)
        key: The key value to insert
    Returns:
        The root node of the BST after insertion
    """
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root


def min_recursive(root: Optional[Node]) -> Optional[int]:
    """Return the minimum key in the BST using recursion.
    Args:
        root: The root node of the BST
    Returns:
        The minimum key value, or None if the tree is empty
    """
    if root is None:
        return None
    if root.left is None:
        return root.val
    return min_recursive(root.left)


def min_iterative(root: Optional[Node]) -> Optional[int]:
    """Return the minimum key in the BST using an iterative walk.
    Args:
        root: The root node of the BST
    Returns:
        The minimum key value, or None if the tree is empty
    """
    if root is None:
        return None
    while root.left is not None:
        root = root.left
    return root.val


def max_recursive(root: Optional[Node]) -> Optional[int]:
    """Return the maximum key in the BST using recursion.
    Args:
        root: The root node of the BST
    Returns:
        The maximum key value, or None if the tree is empty
    """
    if root is None:
        return None
    if root.right is None:
        return root.val
    return max_recursive(root.right)


def max_iterative(root: Optional[Node]) -> Optional[int]:
    """Return the maximum key in the BST using an iterative walk.
    Args:
        root: The root node of the BST
    Returns:
        The maximum key value, or None if the tree is empty
    """
    if root is None:
        return None
    while root.right is not None:
        root = root.right
    return root.val


def sum_recursive(root: Optional[Node]) -> int:
    """Return the sum of all keys in the BST via recursion.
    Args:
        root: The root node of the BST
    Returns:
        The sum of all key values in the BST (0 for empty tree)
    """
    if root is None:
        return 0
    total = root.val
    total += sum_recursive(root.left)
    total += sum_recursive(root.right)
    return total


def sum_iterative(root: Optional[Node]) -> int:
    """Return the sum of all keys in the BST using an iterative approach.
    Args:
        root: The root node of the BST
    Returns:
        The sum of all key values in the BST (0 for empty tree)
    """
    if root is None:
        return 0

    total = 0
    stack = [root]

    while stack:
        node = stack.pop()
        total += node.val

        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)

    return total


# Usage example
root = Node(5)
root = insert(root, 3)
root = insert(root, 2)
root = insert(root, 4)
root = insert(root, 7)
root = insert(root, 6)
root = insert(root, 8)

min_recurs = min_recursive(root)
print("min_recurs = ", min_recurs)
min_iterat = min_iterative(root)
print("min_iterat = ", min_iterat)

max_recurs = max_recursive(root)
print("max_recurs = ", max_recurs)
max_iterat = max_iterative(root)
print("max_iterat = ", max_iterat)

sum_recurs = sum_recursive(root)
print("sum_recurs = ", sum_recurs)
sum_iterat = sum_iterative(root)
print("sum_iterat = ", sum_iterat)
