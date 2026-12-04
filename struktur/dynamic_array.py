"""dynamic_array.py - Array dinamis buatan sendiri (kapasitas digandakan saat penuh)."""


class DynamicArray:
    def __init__(self):
        self.kapasitas = 4
        self.data = [None] * self.kapasitas
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def _resize(self):
        # kapasitas digandakan, lalu isi lama disalin
        baru = [None] * (self.kapasitas * 2)
        for i in range(self.size):
            baru[i] = self.data[i]
        self.data = baru
        self.kapasitas = self.kapasitas * 2

    def append(self, nilai):
        if self.size == self.kapasitas:
            self._resize()
        self.data[self.size] = nilai
        self.size += 1

    def insert(self, indeks, nilai):
        if indeks < 0 or indeks > self.size:
            raise IndexError("Indeks tidak valid")
        if self.size == self.kapasitas:
            self._resize()
        for i in range(self.size, indeks, -1):  # geser ke kanan
            self.data[i] = self.data[i - 1]
        self.data[indeks] = nilai
        self.size += 1

    def get(self, indeks):
        if indeks < 0 or indeks >= self.size:
            raise IndexError("Indeks tidak valid")
        return self.data[indeks]

    def set(self, indeks, nilai):
        if indeks < 0 or indeks >= self.size:
            raise IndexError("Indeks tidak valid")
        self.data[indeks] = nilai

    def remove_at(self, indeks):
        if indeks < 0 or indeks >= self.size:
            raise IndexError("Indeks tidak valid")
        nilai = self.data[indeks]
        for i in range(indeks, self.size - 1):  # geser ke kiri
            self.data[i] = self.data[i + 1]
        self.data[self.size - 1] = None
        self.size -= 1
        return nilai

    def find_index(self, kondisi):
        # contoh: arr.find_index(lambda m: m.id_menu == "M01")
        for i in range(self.size):
            if kondisi(self.data[i]):
                return i
        return -1

    def display(self):
        if self.is_empty():
            print("  (kosong)")
        for i in range(self.size):
            print(f"  [{i}] {self.data[i]}")