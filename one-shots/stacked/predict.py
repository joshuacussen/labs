"""
Uses a stack and prints the results, for you to predict and then check.

Read the code and predict each line of output before you run it. You do
not need to edit this file.
"""

from supplied_stack import SuppliedStack

stack = SuppliedStack(3)
print(stack.is_empty())
stack.push("A")
stack.push("B")
print(stack.peek())
stack.push("C")
print(stack.is_full())

try:
    stack.push("D")
    print("D added")
except Exception as error:
    print(error)

print(stack.pop())
print(stack.pop())
print(stack.peek())
print(stack.pop())

try:
    print(stack.pop())
except Exception as error:
    print(error)
