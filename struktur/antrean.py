"""antrean.py - Queue (FIFO), dibangun dari Node. (Dinamai antrean.py agar tidak bentrok dengan modul bawaan queue.)"""
from .linked_list import Node


class Queue:
    def __init__(self):
        self.depan = None
        self.belakang = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def enqueue(self, nilai):
        node = Node(nilai)
        if self.belakang is None:
            self.depan = node
        else:
            self.belakang.next = node
        self.belakang = node
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue kosong")
        node = self.depan
        self.depan = node.next
        if self.depan is None:
            self.belakang = None
        self.size -= 1
        return node.data

    def front(self):
        if self.is_empty():
            raise IndexError("Queue kosong")
        return self.depan.data

    def display(self):
        if self.is_empty():
            print("  (antrean kosong)")
        sekarang = self.depan
        nomor = 1
        while sekarang is not None:
            print(f"  {nomor}. {sekarang.data}")
            sekarang = sekarang.next
            nomor += 1