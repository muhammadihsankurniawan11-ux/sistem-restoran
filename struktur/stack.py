"""stack.py - Stack (LIFO), dibangun dari DynamicArray."""
from .dynamic_array import DynamicArray


class Stack:
    def __init__(self):
        self.items = DynamicArray()

    def is_empty(self):
        return self.items.is_empty()

    def push(self, nilai):
        self.items.append(nilai)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack kosong")
        return self.items.remove_at(self.items.size - 1)

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack kosong")
        return self.items.get(self.items.size - 1)

    def display(self):
        # dari puncak (terbaru) ke dasar
        if self.is_empty():
            print("  (stack kosong)")
        for i in range(self.items.size - 1, -1, -1):
            print(f"  | {self.items.get(i)}")