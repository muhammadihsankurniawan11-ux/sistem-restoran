"""benchmark.py - Membandingkan kecepatan struktur data buatan sendiri.

Jalankan:  python benchmark.py

Yang dibandingkan (pada beberapa ukuran data N):
1. Cari menu by ID   : DynamicArray (linear, O(n))   vs BST AVL (O(log n))
2. Cari pelanggan    : DynamicArray (linear, O(n))   vs HashTable (rata-rata O(1))
3. Ambil antrean     : DynamicArray.remove_at(0) (O(n)) vs Queue.dequeue (O(1))
4. Tabel waktu (detik) insert, search, delete untuk Array, Linked List, BST, Hash Table
   (format tabel BAB V 5.3 laporan)
"""
import random
import time

from struktur import DynamicArray, LinkedList, BST, HashTable, Queue

UKURAN = (100, 1000, 10000)
JUMLAH_CARI = 1000


def ukur(fungsi):
    mulai = time.perf_counter()
    fungsi()
    return (time.perf_counter() - mulai) * 1000  # milidetik


def cetak_baris(n, nama_a, waktu_a, nama_b, waktu_b):
    rasio = waktu_a / waktu_b if waktu_b > 0 else float("inf")
    print(f"  N={n:>6} | {nama_a}: {waktu_a:9.2f} ms | {nama_b}: {waktu_b:9.2f} ms | "
          f"{rasio:7.1f}x lebih cepat")


def bench_menu(n, rng):
    arr = DynamicArray()
    bst = BST()
    for i in range(n):
        key = f"M{i + 1:05d}"  # dimasukkan berurutan, kasus terburuk BST biasa
        arr.append(key)
        bst.insert(key, key)
    dicari = [f"M{rng.randint(1, n):05d}" for _ in range(JUMLAH_CARI)]

    def linear():
        for key in dicari:
            arr.find_index(lambda x: x == key)

    def pohon():
        for key in dicari:
            bst.search(key)

    cetak_baris(n, "Array", ukur(linear), "BST", ukur(pohon))
    print(f"           tinggi BST = {bst.height()} (BST biasa tanpa penyeimbangan: {n})")


def bench_pelanggan(n, rng):
    arr = DynamicArray()
    tabel = HashTable()
    for i in range(n):
        key = f"C{i + 1:05d}"
        arr.append(key)
        tabel.insert(key, key)
    dicari = [f"C{rng.randint(1, n):05d}" for _ in range(JUMLAH_CARI)]

    def linear():
        for key in dicari:
            arr.find_index(lambda x: x == key)

    def hash_():
        for key in dicari:
            tabel.search(key)

    cetak_baris(n, "Array", ukur(linear), "Hash ", ukur(hash_))
    print(f"           kapasitas hash = {tabel.kapasitas}, load factor = {tabel.load_factor():.2f}")


def bench_antrean(n):
    arr = DynamicArray()
    antrean = Queue()
    for i in range(n):
        arr.append(i)
        antrean.enqueue(i)

    def dari_array():
        while not arr.is_empty():
            arr.remove_at(0)

    def dari_queue():
        while not antrean.is_empty():
            antrean.dequeue()

    cetak_baris(n, "Array", ukur(dari_array), "Queue", ukur(dari_queue))


JUMLAH_OPERASI = 100  # jumlah search dan delete per pengukuran di tabel waktu


def operasi_array(keys, dicari):
    arr = DynamicArray()
    t_insert = ukur(lambda: [arr.append(k) for k in keys])
    t_search = ukur(lambda: [arr.find_index(lambda x, k=k: x == k) for k in dicari])
    t_delete = ukur(lambda: [arr.remove_at(arr.find_index(lambda x, k=k: x == k)) for k in dicari])
    return t_insert, t_search, t_delete


def operasi_linked_list(keys, dicari):
    ll = LinkedList()
    t_insert = ukur(lambda: [ll.insert_first(k) for k in keys])
    t_search = ukur(lambda: [ll.search(lambda x, k=k: x == k) for k in dicari])
    t_delete = ukur(lambda: [ll.delete(lambda x, k=k: x == k) for k in dicari])
    return t_insert, t_search, t_delete


def operasi_bst(keys, dicari):
    bst = BST()
    t_insert = ukur(lambda: [bst.insert(k, k) for k in keys])
    t_search = ukur(lambda: [bst.search(k) for k in dicari])
    t_delete = ukur(lambda: [bst.delete(k) for k in dicari])
    return t_insert, t_search, t_delete


def operasi_hash(keys, dicari):
    tabel = HashTable()
    t_insert = ukur(lambda: [tabel.insert(k, k) for k in keys])
    t_search = ukur(lambda: [tabel.search(k) for k in dicari])
    t_delete = ukur(lambda: [tabel.delete(k) for k in dicari])
    return t_insert, t_search, t_delete


def tabel_waktu(rng):
    struktur = (("Array", operasi_array), ("Linked List", operasi_linked_list),
                ("BST (AVL)", operasi_bst), ("Hash Table", operasi_hash))
    hasil = {}
    for n in UKURAN:
        keys = [f"K{i + 1:05d}" for i in range(n)]
        dicari = rng.sample(keys, min(JUMLAH_OPERASI, n))
        for nama, fungsi in struktur:
            hasil[(nama, n)] = fungsi(keys, dicari)
    print(f"  Insert = memasukkan N data; Search dan Delete = {JUMLAH_OPERASI} key acak yang ada")
    print(f"  {'Operasi':<8}{'Struktur data':<14}" + "".join(f"{f'{n} data':>14}" for n in UKURAN))
    for i, operasi in enumerate(("Insert", "Search", "Delete")):
        for nama, _ in struktur:
            baris = "".join(f"{hasil[(nama, n)][i] / 1000:>14.6f}" for n in UKURAN)
            print(f"  {operasi:<8}{nama:<14}{baris}")


def main():
    rng = random.Random(42)
    print(f"1. Cari menu by ID ({JUMLAH_CARI}x pencarian)")
    for n in UKURAN:
        bench_menu(n, rng)
    print(f"\n2. Cari pelanggan by ID ({JUMLAH_CARI}x pencarian)")
    for n in UKURAN:
        bench_pelanggan(n, rng)
    print("\n3. Mengosongkan antrean dapur (ambil dari depan sampai habis)")
    for n in UKURAN:
        bench_antrean(n)
    print("\n4. Tabel waktu eksekusi (detik)")
    tabel_waktu(rng)


if __name__ == "__main__":
    main()
