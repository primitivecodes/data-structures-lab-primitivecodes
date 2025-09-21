import unittest
from stack import Stack  # make sure stack.py is in the same folder

class TestStack(unittest.TestCase):

    def setUp(self):
        """Create a new stack before each test"""
        self.stack = Stack()

    def test_push_and_pop(self):
        self.stack.push(5)
        self.stack.push(10)
        self.assertEqual(self.stack.pop(), 10)
        self.assertEqual(self.stack.pop(), 5)

    def test_peek(self):
        self.stack.push("X")
        self.assertEqual(self.stack.peek(), "X")
        self.assertEqual(self.stack.size(), 1)

    def test_is_empty(self):
        self.assertTrue(self.stack.is_empty())
        self.stack.push(1)
        self.assertFalse(self.stack.is_empty())

    def test_size(self):
        for i in range(4):
            self.stack.push(i)
        self.assertEqual(self.stack.size(), 4)

    def test_pop_empty_stack(self):
        with self.assertRaises(IndexError):
            self.stack.pop()

    def test_peek_empty_stack(self):
        with self.assertRaises(IndexError):
            self.stack.peek()

if __name__ == "__main__":
    unittest.main()

