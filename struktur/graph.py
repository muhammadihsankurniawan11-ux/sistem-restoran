from .dynamic_array import DynamicArray
from .linked_list import LinkedList
from .antrean import Queue


class Vertex:
    def __init__(self, nama):
        self.nama = nama
        self.tetangga = LinkedList()  


class Graph:
    def __init__(self):
        self.simpul = DynamicArray()

    def _cari(self, nama):
        return self.simpul.find_index(lambda v: v.nama == nama)

    def add_vertex(self, nama):
        if self._cari(nama) != -1:
            raise ValueError("Simpul sudah ada")
        self.simpul.append(Vertex(nama))

    def add_edge(self, a, b, bobot=1):
        ia, ib = self._cari(a), self._cari(b)
        if ia == -1 or ib == -1:
            raise ValueError("Simpul tidak ditemukan")
        va, vb = self.simpul.get(ia), self.simpul.get(ib)
        if va.tetangga.search(lambda p: p[0] == b) is None:  
            va.tetangga.insert_last((b, bobot))
            vb.tetangga.insert_last((a, bobot))  

    def neighbors(self, nama):
        i = self._cari(nama)
        if i == -1:
            raise ValueError("Simpul tidak ditemukan")
        hasil = DynamicArray()
        node = self.simpul.get(i).tetangga.head
        while node is not None:
            hasil.append(node.data[0])
            node = node.next
        return hasil

    def bfs(self, mulai):
        if self._cari(mulai) == -1:
            raise ValueError("Simpul awal tidak ditemukan")
        hasil = DynamicArray()  
        antrean = Queue()
        hasil.append(mulai)
        antrean.enqueue(mulai)
        while not antrean.is_empty():
            sekarang = antrean.dequeue()
            tetangga = self.neighbors(sekarang)
            for i in range(tetangga.size):
                nama = tetangga.get(i)
                if hasil.find_index(lambda x: x == nama) == -1:
                    hasil.append(nama)
                    antrean.enqueue(nama)
        return hasil

    def dfs(self, mulai):
        if self._cari(mulai) == -1:
            raise ValueError("Simpul awal tidak ditemukan")
        hasil = DynamicArray()
        self._dfs(mulai, hasil)
        return hasil

    def _dfs(self, nama, hasil):
        hasil.append(nama)
        tetangga = self.neighbors(nama)
        for i in range(tetangga.size):
            t = tetangga.get(i)
            if hasil.find_index(lambda x: x == t) == -1:
                self._dfs(t, hasil)

    def display(self):
        if self.simpul.is_empty():
            print("  (graph kosong)")
        for i in range(self.simpul.size):
            v = self.simpul.get(i)
            isi = ""
            node = v.tetangga.head
            while node is not None:
                isi += f" {node.data[0]}({node.data[1]})"
                node = node.next
            print(f"  {v.nama} ->{isi}")