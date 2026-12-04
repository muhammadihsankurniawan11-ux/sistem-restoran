"""linked_list.py - Node dan Singly Linked List buatan sendiri."""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def insert_first(self, data):
        node = Node(data)
        node.next = self.head
        self.head = node
        self.size += 1

    def insert_last(self, data):
        node = Node(data)
        if self.head is None:
            self.head = node
        else:
            sekarang = self.head
            while sekarang.next is not None:
                sekarang = sekarang.next
            sekarang.next = node
        self.size += 1

    def search(self, kondisi):
        # cari dari head; kembalikan data, atau None kalau tidak ada
        sekarang = self.head
        while sekarang is not None:
            if kondisi(sekarang.data):
                return sekarang.data
            sekarang = sekarang.next
        return None

    def delete(self, kondisi):
        sebelum = None
        sekarang = self.head
        while sekarang is not None:
            if kondisi(sekarang.data):
                if sebelum is None:
                    self.head = sekarang.next
                else:
                    sebelum.next = sekarang.next
                self.size -= 1
                return sekarang.data
            sebelum = sekarang
            sekarang = sekarang.next
        return None

    def traversal(self):
        if self.is_empty():
            print("  (kosong)")
        sekarang = self.head
        nomor = 1
        while sekarang is not None:
            print(f"  {nomor}. {sekarang.data}")
            sekarang = sekarang.next
            nomor += 1