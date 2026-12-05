"""
Checks that every opening bracket in a piece of text is closed by the
matching bracket, in the correct order.

You write the function is_balanced(). The tests at the bottom run it on
several examples and show which pass and which fail.
"""

import unittest

# Change ONLY this line to use a different stack
from example_stack import ExampleStack as StackImplementation


def is_balanced(text, stack):
    pass  # TODO: write this function


# Tests - do not change
class TestIsBalanced(unittest.TestCase):
    def setUp(self):
        self.stack = StackImplementation(50)

    def test_brackets_around_other_characters(self):
        self.assertIs(is_balanced("(a + b) * c", self.stack), True)

    def test_different_brackets_nested(self):
        self.assertIs(is_balanced("{[()()]}", self.stack), True)

    def test_brackets_inside_brackets_in_code(self):
        self.assertIs(is_balanced("print(items[0])", self.stack), True)

    def test_missing_closing_bracket(self):
        self.assertIs(is_balanced("((x)", self.stack), False)

    def test_closing_bracket_with_nothing_open(self):
        self.assertIs(is_balanced("x)", self.stack), False)

    def test_brackets_closed_in_wrong_order(self):
        self.assertIs(is_balanced("([)]", self.stack), False)


if __name__ == "__main__":
    unittest.main(verbosity=2, exit=False)
