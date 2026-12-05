"""
Pushes three items onto each stack in a list and prints what happens.

Predict the output before you run the program. You do not need to edit
this file.
"""

from supplied_stack import SuppliedStack
from my_stack import MyStack

stacks = [SuppliedStack(2), MyStack(3), SuppliedStack(4)]

for stack in stacks:
    try:
        stack.push("red")
        stack.push("green")
        stack.push("blue")
        print(stack.is_full(), stack.pop())
    except Exception as error:
        print(error)
