"""
A complete, working stack with a maximum size.

Read it, run it and investigate how it works. You do not need to edit
this file.
"""

from stack_base import Stack


class SuppliedStack(Stack):
    def __init__(self, p_max_size):
        self.__max_size = p_max_size
        self.__items = []
        self.__top = 0

    def is_empty(self):
        return self.__top == 0

    def is_full(self):
        return self.__top == self.__max_size

    def push(self, p_item):
        if self.is_full():
            raise Exception("Stack overflow")
        self.__items.append(p_item)
        self.__top = self.__top + 1

    def pop(self):
        if self.is_empty():
            raise Exception("Stack underflow")
        self.__top = self.__top - 1
        return self.__items.pop(self.__top)

    def peek(self):
        if self.is_empty():
            raise Exception("Stack underflow")
        return self.__items[self.__top - 1]
