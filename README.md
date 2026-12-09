# Sistem Manajemen Pemesanan dan Layanan Restoran

Project UAS Struktur Data (PIF251315), Kelompok 8, Teknik Informatika UIN Sultan Syarif Kasim Riau,
tahun akademik 2025/2026.

Aplikasi pemesanan restoran berbasis terminal (CLI) dengan Python (OOP). Semua struktur data
(array dinamis, linked list, stack, queue, BST, hash table, graph) dibuat sendiri di folder
`struktur/`, tanpa memakai `list`/`dict` bawaan Python sebagai wadah utama data.

## Anggota kelompok

| No | Nama | NIM |
|---|---|---|
| 1 | Muhammad Ismail | 12550112245 |
| 2 | Muhammad Ihsan Kurniawan | 12550112238 |
| 3 | Muhammad Rajiv | 12550112078 |

## Kebutuhan

- Python 3.8 atau lebih baru
- Tidak butuh library tambahan (hanya `random` dan `time` bawaan Python untuk data contoh dan benchmark)

## Cara menjalankan

```
python main.py
```

Pilih menu **5. Muat data contoh** untuk mengisi 100 menu, 100 pelanggan, 100 pesanan,
dan 7 area restoran secara otomatis.

Untuk membandingkan kecepatan struktur data:

```
python benchmark.py
```

Untuk menjalankan unit test (28 test: struktur data, model, service, undo, dan data contoh):

```
python -m unittest discover tests -v
```

## Fitur

1. **Kelola menu**: tambah, lihat (terurut), cari by ID, ubah harga, hapus, lihat bentuk BST
   beserta traversal preorder/inorder/postorder.
2. **Kelola pelanggan**: tambah, cari by ID (beserta indeks hash-nya), ubah data, hapus, lihat daftar,
   lihat isi hash table (collision, load factor, riwayat resizing), dan demo collision & resizing
   langkah demi langkah.
3. **Pesanan dan dapur**: buat pesanan, antrean dapur, lihat pesanan terdepan (front), proses pesanan
   berikutnya, selesaikan, batalkan, undo pesanan terakhir, riwayat aksi (dengan peek), riwayat
   pesanan per pelanggan, cari pesanan di riwayat, hapus pesanan batal dari riwayat.
4. **Area restoran**: tambah area, hubungkan dua area dengan jarak, tampilkan graph,
   telusuri dengan BFS dan DFS, contoh variasi graph (berarah/tidak berarah, berbobot/tidak berbobot).

Alur status pesanan:

```
MENUNGGU --(dapur ambil tiket)--> DIPROSES --(diselesaikan)--> SELESAI
    \______________________________/
                  |
             (batal / undo)
                  v
             DIBATALKAN
```

## Struktur folder

| File | Isi |
|---|---|
| `main.py` | Titik masuk program |
| `app.py` | Tampilan menu terminal dan input pengguna |
| `service.py` | Logika bisnis (`RestaurantService`) |
| `models.py` | Kelas data: `Menu`, `Customer`, `Order`, `OrderDetail`, `Area`, `KitchenTicket`, `ActionRecord` |
| `data_generator.py` | Pembuat data contoh (seed acak tetap, jadi hasilnya selalu sama) |
| `benchmark.py` | Perbandingan kecepatan antar struktur data |
| `tests/test_restoran.py` | Unit test |
| `struktur/` | Implementasi struktur data |

## Struktur data yang dipakai

| Struktur | File | Dipakai untuk | Kompleksitas utama |
|---|---|---|---|
| DynamicArray | `struktur/dynamic_array.py` | Daftar menu, pelanggan, pesanan, area | append O(1) amortized, cari O(n) |
| LinkedList | `struktur/linked_list.py` | Riwayat pesanan pelanggan (terbaru di depan): insert, search, delete, traversal; juga bucket hash table | insert depan O(1), cari/hapus O(n) |
| Stack | `struktur/stack.py` | Riwayat aksi untuk undo (LIFO): push, pop, peek, display | push/pop/peek O(1) |
| Queue | `struktur/antrean.py` | Antrean tiket dapur (FIFO): enqueue, dequeue, front, display | enqueue/dequeue/front O(1) |
| BST (AVL) | `struktur/bst.py` | Indeks menu by ID | cari/insert/hapus O(log n) |
| HashTable | `struktur/hash_table.py` | Indeks pelanggan by ID (chaining, resize saat load factor > 0.75) | cari rata-rata O(1) |
| Graph | `struktur/graph.py` | Denah area restoran (adjacency list, tak berarah, berbobot) | BFS/DFS O(V + E) |

### Catatan BST

ID menu dibuat berurutan (`M001`, `M002`, ...). Pada BST biasa, urutan seperti ini membuat
tree miring (skewed) sehingga tingginya sama dengan jumlah menu dan pencarian menjadi O(n).
Karena itu BST di sini menyeimbangkan diri dengan rotasi AVL: dengan 100 menu, tinggi tree
hanya 7.

### Catatan graph

Graph utama (denah area restoran) **tidak berarah dan berbobot**: pelayan bisa berjalan bolak-balik
antar area, dan bobotnya adalah jarak antar area. Kelas `Graph` juga mendukung graph berarah
(`berarah=True`, sisi hanya dicatat di simpul asal) dan tidak berbobot (`berbobot=False`). Menu
"Contoh variasi graph" menampilkan keempat kombinasinya beserta hasil BFS-nya.

### Catatan benchmark

`python benchmark.py` mengukur waktu dengan 100, 1.000, dan 10.000 data. Bagian terakhirnya mencetak
tabel waktu insert, search, dan delete (dalam detik) untuk Array, Linked List, BST, dan Hash Table,
sesuai format tabel 5.3 laporan. Hasil persisnya berbeda di tiap komputer.

### Catatan undo

Undo membatalkan pesanan terakhir yang dibuat (aksi teratas di Stack). Aksi baru diambil dari
Stack kalau pembatalan berhasil. Aksi yang pesanannya sudah dibatalkan (misalnya lewat menu
"Batalkan pesanan") dibuang dan dilewati, sehingga undo lanjut ke pesanan sebelumnya. Kalau
pesanan teratas sudah SELESAI, undo gagal dan aksinya tetap tersimpan di Stack.
