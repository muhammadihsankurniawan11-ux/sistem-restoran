"""bst.py - Binary Search Tree, key = ID (misal ID Menu)."""
from .dynamic_array import DynamicArray


class BSTNode:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None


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
            raise ValueError("Key sudah ada")  # key harus unik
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
            if node.left is None:      # 0 anak atau 1 anak (kanan)
                return node.right
            if node.right is None:     # 1 anak (kiri)
                return node.left
            # 2 anak: ganti dengan inorder successor (terkecil di kanan)
            pengganti = node.right
            while pengganti.left is not None:
                pengganti = pengganti.left
            node.key = pengganti.key
            node.data = pengganti.data
            node.right = self._delete(node.right, pengganti.key)
        return node

    # tiga traversal: hasilnya DynamicArray berisi data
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
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return 0
        kiri = self._height(node.left)
        kanan = self._height(node.right)
        return 1 + (kiri if kiri > kanan else kanan)
