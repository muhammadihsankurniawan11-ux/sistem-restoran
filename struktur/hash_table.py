from .linked_list import LinkedList


class HashTable:
    def __init__(self, kapasitas=5):
        self.kapasitas = kapasitas
        self.buckets = [LinkedList() for _ in range(kapasitas)]
        self.size = 0

    def _hash(self, key):
        h = 0
        for huruf in str(key):
            h = (h * 31 + ord(huruf)) % self.kapasitas
        return h

    def load_factor(self):
        return self.size / self.kapasitas

    def _cari_pasangan(self, key):
        return self.buckets[self._hash(key)].search(lambda p: p[0] == key)

    def insert(self, key, nilai):
        if self._cari_pasangan(key) is not None:
            raise ValueError("Key sudah ada")  
        self.buckets[self._hash(key)].insert_last((key, nilai))
        self.size += 1
        if self.load_factor() > 0.75:
            self._resize()

    def search(self, key):
        pasangan = self._cari_pasangan(key)
        return pasangan[1] if pasangan is not None else None

    def delete(self, key):
        pasangan = self.buckets[self._hash(key)].delete(lambda p: p[0] == key)
        if pasangan is None:
            return False
        self.size -= 1
        return True

    def _resize(self):
        lama = self.buckets
        self.kapasitas = self.kapasitas * 2
        self.buckets = [LinkedList() for _ in range(self.kapasitas)]
        for bucket in lama:
            node = bucket.head
            while node is not None:
                key, nilai = node.data
                self.buckets[self._hash(key)].insert_last((key, nilai))
                node = node.next

    def display(self):
        print(f"  kapasitas={self.kapasitas}, isi={self.size}, load factor={self.load_factor():.2f}")
        for i in range(self.kapasitas):
            isi = ""
            node = self.buckets[i].head
            while node is not None:
                isi += f" -> {node.data[0]}"
                node = node.next
            print(f"  [{i}]{isi}")