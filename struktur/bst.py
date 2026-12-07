"""bst.py - Binary Search Tree yang menyeimbangkan diri (AVL).

Setiap kali insert/delete, tinggi node diperbarui dan tree diputar (rotasi)
bila selisih tinggi kiri-kanan lebih dari 1. Dengan begitu tinggi tree tetap
sekitar log2(n) walaupun key dimasukkan berurutan (M001, M002, ...), sehingga
search, insert, dan delete tetap O(log n).
"""
from .dynamic_array import DynamicArray


class BSTNode:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None
        self.tinggi = 1


class BST:
    def __init__(self):
        self.root = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def insert(self, key, data):
        self.root = self._insert(self.root, key, data)

    def _insert(self, node, key, data):
        if node is None:
            self.size += 1
            return BSTNode(key, data)
        if key < node.key:
            node.left = self._insert(node.left, key, data)
        elif key > node.key:
            node.right = self._insert(node.right, key, data)
        else:
            raise ValueError("Key sudah ada")
        return self._seimbangkan(node)

    # ---------- penyeimbangan AVL ----------
    def _t(self, node):
        return node.tinggi if node is not None else 0

    def _perbarui(self, node):
        kiri, kanan = self._t(node.left), self._t(node.right)
        node.tinggi = 1 + (kiri if kiri > kanan else kanan)

    def _faktor(self, node):
        return self._t(node.left) - self._t(node.right)

    def _rotasi_kanan(self, y):
        x = y.left
        y.left = x.right
        x.right = y
        self._perbarui(y)
        self._perbarui(x)
        return x

    def _rotasi_kiri(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        self._perbarui(x)
        self._perbarui(y)
        return y

    def _seimbangkan(self, node):
        self._perbarui(node)
        faktor = self._faktor(node)
        if faktor > 1:                          # berat ke kiri
            if self._faktor(node.left) < 0:     # kasus kiri-kanan
                node.left = self._rotasi_kiri(node.left)
            return self._rotasi_kanan(node)
        if faktor < -1:                         # berat ke kanan
            if self._faktor(node.right) > 0:    # kasus kanan-kiri
                node.right = self._rotasi_kanan(node.right)
            return self._rotasi_kiri(node)
        return node

    def _cari(self, key):
        node = self.root
        while node is not None:
            if key == node.key:
                return node
            node = node.left if key < node.key else node.right
        return None

    def search(self, key):
        node = self._cari(key)
        return node.data if node is not None else None

    def delete(self, key):
        if self._cari(key) is None:
            return False
        self.root = self._delete(self.root, key)
        self.size -= 1
        return True

    def _delete(self, node, key):
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            pengganti = node.right
            while pengganti.left is not None:
                pengganti = pengganti.left
            node.key = pengganti.key
            node.data = pengganti.data
            node.right = self._delete(node.right, pengganti.key)
        return self._seimbangkan(node)

    def preorder(self):
        hasil = DynamicArray()
        self._pre(self.root, hasil)
        return hasil

    def _pre(self, node, hasil):
        if node is not None:
            hasil.append(node.data)
            self._pre(node.left, hasil)
            self._pre(node.right, hasil)

    def inorder(self):
        hasil = DynamicArray()
        self._in(self.root, hasil)
        return hasil

    def _in(self, node, hasil):
        if node is not None:
            self._in(node.left, hasil)
            hasil.append(node.data)
            self._in(node.right, hasil)

    def postorder(self):
        hasil = DynamicArray()
        self._post(self.root, hasil)
        return hasil

    def _post(self, node, hasil):
        if node is not None:
            self._post(node.left, hasil)
            self._post(node.right, hasil)
            hasil.append(node.data)

    def height(self):
        return self._t(self.root)
