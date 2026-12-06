from __future__ import annotations


class TreeNode:
    """Represents a single node in a Binary Search Tree."""

    def __init__(self, value: int, level: int = 1):
        self.value: int = value
        self.level: int = level
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None


class BinarySearchTree:
    """Binary Search Tree implementation with a maximum depth of 4 levels."""

    MAX_LEVELS = 4

    def __init__(self):
        self.root: TreeNode | None = None

    def clear(self) -> None:
        self.root = None

    def insert(self, value: int) -> tuple[bool, str]:
        """Inserts an integer value if level <= MAX_LEVELS and value is unique."""
        if self.root is None:
            self.root = TreeNode(value, level=1)
            return True, f"Node {value} added at level 1."

        return self._insert_recursive(self.root, value, current_level=1)

    def _insert_recursive(
        self, node: TreeNode, value: int, current_level: int
    ) -> tuple[bool, str]:
        if value == node.value:
            return False, f"Node {value} already exists in the tree."

        next_level = current_level + 1
        if value < node.value:
            if node.left is None:
                if next_level > self.MAX_LEVELS:
                    return (
                        False,
                        f"Cannot insert node {value}. Maximum depth of {self.MAX_LEVELS} levels reached.",
                    )
                node.left = TreeNode(value, level=next_level)
                return True, f"Node {value} added at level {next_level}."
            return self._insert_recursive(node.left, value, next_level)

        if node.right is None:
            if next_level > self.MAX_LEVELS:
                return (
                    False,
                    f"Cannot insert node {value}. Maximum depth of {self.MAX_LEVELS} levels reached.",
                )
            node.right = TreeNode(value, level=next_level)
            return True, f"Node {value} added at level {next_level}."
        return self._insert_recursive(node.right, value, next_level)

    def search(self, value: int) -> tuple[bool, list[int]]:
        """Searches for a value and returns (found, search_path)."""
        path: list[int] = []
        current = self.root
        while current is not None:
            path.append(current.value)
            if value == current.value:
                return True, path
            current = current.left if value < current.value else current.right
        return False, path

    def preorder(self) -> list[int]:
        result: list[int] = []

        def _traverse(node: TreeNode | None) -> None:
            if node is not None:
                result.append(node.value)
                _traverse(node.left)
                _traverse(node.right)

        _traverse(self.root)
        return result

    def inorder(self) -> list[int]:
        result: list[int] = []

        def _traverse(node: TreeNode | None) -> None:
            if node is not None:
                _traverse(node.left)
                result.append(node.value)
                _traverse(node.right)

        _traverse(self.root)
        return result

    def postorder(self) -> list[int]:
        result: list[int] = []

        def _traverse(node: TreeNode | None) -> None:
            if node is not None:
                _traverse(node.left)
                _traverse(node.right)
                result.append(node.value)

        _traverse(self.root)
        return result

    def count_nodes(self, node: TreeNode | None = None, _root_call: bool = True) -> int:
        if _root_call:
            node = self.root
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left, False) + self.count_nodes(node.right, False)

    def height(self, node: TreeNode | None = None, _root_call: bool = True) -> int:
        if _root_call:
            node = self.root
        if node is None:
            return 0
        return 1 + max(self.height(node.left, False), self.height(node.right, False))