from unittest import TestCase
from binary_tree import build_binary_tree


class TestBinaryTree(TestCase):

    def test_build_binary_tree(self):
        items = [1, None, 2, 3]
        root = build_binary_tree(items)

        # Assertions
        self.assertEqual(root.val, 1)
        self.assertIsNone(root.left)
        self.assertIsNotNone(root.right)
        self.assertEqual(root.right.val, 2)
        self.assertIsNotNone(root.right.left)
        self.assertEqual(root.right.left.val, 3)