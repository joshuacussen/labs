"""
Tests a stack and shows which tests pass and which fail.

To test a different stack, change only the import line below. You do
not need to change anything else in this file.
"""

import unittest

# Change ONLY this line to test a different stack
from example_stack import ExampleStack as StackImplementation


class TestStack(unittest.TestCase):
    def setUp(self):
        # Every test starts with a new, empty stack with a maximum size of 3
        self.stack = StackImplementation(3)

    def fill(self, *items):
        for item in items:
            self.stack.push(item)

    def test_new_stack_is_empty(self):
        self.assertIs(self.stack.is_empty(), True)

    def test_new_stack_is_not_full(self):
        self.assertIs(self.stack.is_full(), False)

    def test_pop_when_empty_raises_underflow(self):
        with self.assertRaises(Exception) as context:
            self.stack.pop()
        self.assertEqual(str(context.exception), "Stack underflow")

    def test_peek_when_empty_raises_underflow(self):
        with self.assertRaises(Exception) as context:
            self.stack.peek()
        self.assertEqual(str(context.exception), "Stack underflow")

    def test_push_makes_item_the_top(self):
        self.fill(10)
        self.assertEqual(self.stack.peek(), 10)

    def test_push_second_item_makes_it_the_top(self):
        self.fill(10, 20)
        self.assertEqual(self.stack.peek(), 20)

    def test_stack_with_an_item_is_not_empty(self):
        self.fill(10)
        self.assertIs(self.stack.is_empty(), False)

    def test_stack_is_full_at_maximum_size(self):
        self.fill(10, 20, 30)
        self.assertIs(self.stack.is_full(), True)

    def test_push_when_full_raises_overflow(self):
        self.fill(10, 20, 30)
        with self.assertRaises(Exception) as context:
            self.stack.push(40)
        self.assertEqual(str(context.exception), "Stack overflow")

    def test_failed_push_leaves_top_item_unchanged(self):
        self.fill(10, 20, 30)
        with self.assertRaises(Exception):
            self.stack.push(40)
        self.assertEqual(self.stack.peek(), 30)

    def test_peek_does_not_remove_item(self):
        self.fill(10, 20)
        self.stack.peek()
        self.assertEqual(self.stack.peek(), 20)

    def test_pop_returns_top_item(self):
        self.fill(10, 20, 30)
        self.assertEqual(self.stack.pop(), 30)

    def test_pop_returns_items_in_reverse_order(self):
        self.fill(10, 20, 30)
        self.assertEqual(self.stack.pop(), 30)
        self.assertEqual(self.stack.pop(), 20)
        self.assertEqual(self.stack.pop(), 10)

    def test_push_after_pop_puts_new_item_on_top(self):
        self.fill(10, 20, 30)
        self.stack.pop()
        self.stack.push(50)
        self.assertEqual(self.stack.peek(), 50)

    def test_stack_is_empty_after_last_item_is_popped(self):
        self.fill(10)
        self.stack.pop()
        self.assertIs(self.stack.is_empty(), True)

    def test_pop_after_last_item_is_popped_raises_underflow(self):
        self.fill(10)
        self.stack.pop()
        with self.assertRaises(Exception) as context:
            self.stack.pop()
        self.assertEqual(str(context.exception), "Stack underflow")


if __name__ == "__main__":
    unittest.main(verbosity=2, exit=False)
