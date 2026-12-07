from service import RestaurantService
from models import rupiah
from data_generator import muat_data_contoh

BATAS = 15


def baca_teks(pesan):
    return input(pesan).strip()


def baca_angka(pesan):
    while True:
        teks = input(pesan).strip()
        if teks.isdigit() and int(teks) > 0:
            return int(teks)
        print("  Masukkan angka bulat lebih dari 0.")


def baca_pilihan(pesan, maks):
    while True:
        teks = input(pesan).strip()
        if teks.isdigit() and 0 <= int(teks) <= maks:
            return int(teks)
        print(f"  Pilih angka 0 sampai {maks}.")


def cetak_ringkas(arr, batas=BATAS):
    if arr.is_empty():
        print("  (kosong)")
        return
    for i in range(min(arr.size, batas)):
        print(f"  {i + 1}. {arr.get(i)}")
    if arr.size > batas:
        print(f"  ... dan {arr.size - batas} lainnya (total {arr.size})")


def urutan(arr, ambil, batas=10):
    teks = " -> ".join([ambil(arr.get(i)) for i in range(min(arr.size, batas))])
    return teks + (" -> ..." if arr.size > batas else "")


def cetak_tree(node, tingkat=0, maks=5):
    if node is None:
        return
    if tingkat > maks:
        print("    " * tingkat + "...")
        return
    cetak_tree(node.right, tingkat + 1, maks)
    print("    " * tingkat + node.key)
    cetak_tree(node.left, tingkat + 1, maks)


class RestaurantApp:
    def __init__(self):
        self.svc = RestaurantService()

    def run(self):
        while True:
            print("\n--- SISTEM PEMESANAN RESTORAN ---")
            print("1. Kelola bagian menu")
            print("2. Kelola bagian pelanggan")
            print("3. Pesanan dan dapur")
            print("4. Bagian area restoran")
            print("5. Muat data contoh")
            print("0. Keluar")
            pilih = baca_pilihan("Pilih: ", 5)
            if pilih == 0:
                print("Terima kasih telah menggunakan aplikasi restoran.")
                return
            {1: self.menu_menu, 2: self.menu_pelanggan, 3: self.menu_pesanan,
             4: self.menu_area, 5: self.muat_data}[pilih]()

    def jalankan(self, judul, daftar, aksi):
        while True:
            print(f"\n--- {judul} ---")
            for no, nama in enumerate(daftar, 1):
                print(f"{no}. {nama}")
            print("0. Kembali")
            pilih = baca_pilihan("Pilih: ", len(daftar))
            if pilih == 0:
                return
            try:
                aksi[pilih - 1]()
            except ValueError as err:
                print(f"  Gagal: {err}")

    # ---------- menu (Array + BST) ----------
    def menu_menu(self):
        self.jalankan("Kelola menu",
                      ["Tambah menu", "Lihat semua (terurut)", "Cari menu by ID",
                       "Ubah harga", "Hapus menu", "Traversal & bentuk BST", "Lihat semua menu (lengkap)"],
                      [self.tambah_menu, self.lihat_menu, self.cari_menu,
                       self.ubah_harga, self.hapus_menu, self.tampil_bst,
                       self.lihat_menu_lengkap])

    def tambah_menu(self):
        nama = baca_teks("Nama menu: ")
        kategori = baca_teks("Kategori: ")
        harga = baca_angka("Harga: ")
        menu = self.svc.add_menu(nama, kategori, harga)
        print(f"  Menu ditambahkan dengan ID {menu.id_menu}")

    def lihat_menu(self):
        cetak_ringkas(self.svc.menus_sorted())

    def lihat_menu_lengkap(self):
        menu = self.svc.menus_sorted()
        cetak_ringkas(menu, menu.size)

    def cari_menu(self):
        menu = self.svc.find_menu(baca_teks("ID menu: ").upper())
        print(f"  {menu}" if menu else "  Menu tidak ditemukan.")

    def ubah_harga(self):
        id_menu = baca_teks("ID menu: ").upper()
        menu = self.svc.update_menu_price(id_menu, baca_angka("Harga baru: "))
        print(f"  Diperbarui: {menu}")

    def hapus_menu(self):
        menu = self.svc.delete_menu(baca_teks("ID menu: ").upper())
        print(f"  Dihapus: {menu.nama}")

    def tampil_bst(self):
        bst = self.svc.menu_bst
        if bst.is_empty():
            print("  (belum ada menu)")
            return
        ambil = lambda m: m.id_menu
        print(f"  Jumlah node {bst.size}, tinggi {bst.height()}")
        if bst.height() == bst.size:
            print("  Bentuk tree: skewed (miring), pencarian menjadi O(n)")
        print("  Preorder :", urutan(bst.preorder(), ambil))
        print("  Inorder  :", urutan(bst.inorder(), ambil))
        print("  Postorder:", urutan(bst.postorder(), ambil))
        print("  Bentuk tree (diputar 90 derajat, kanan di atas):")
        cetak_tree(bst.root)

    # ---------- pelanggan (Array + Hash Table) ----------
    def menu_pelanggan(self):
        self.jalankan("Kelola pelanggan",
                      ["Tambah pelanggan", "Cari pelanggan by ID", "Ubah data pelanggan",
                       "Lihat daftar pelanggan", "Isi hash table", "Lihat semua pelanggan (lengkap)"],
                      [self.tambah_pelanggan, self.cari_pelanggan, self.ubah_pelanggan,
                       self.lihat_pelanggan, self.tampil_hash, self.lihat_pelanggan_lengkap])

    def tambah_pelanggan(self):
        nama = baca_teks("Nama pelanggan: ")
        kontak = baca_teks("Kontak: ")
        pelanggan = self.svc.add_customer(nama, kontak)
        print(f"  Pelanggan ditambahkan dengan ID {pelanggan.id_pelanggan}")

    def cari_pelanggan(self):
        pelanggan = self.svc.find_customer(baca_teks("ID pelanggan: ").upper())
        print(f"  {pelanggan}" if pelanggan else "  Pelanggan tidak ditemukan.")

    def ubah_pelanggan(self):
        id_pelanggan = baca_teks("ID pelanggan: ").upper()
        nama = baca_teks("Nama baru (Enter untuk lewati): ")
        kontak = baca_teks("Kontak baru (Enter untuk lewati): ")
        pelanggan = self.svc.update_customer(id_pelanggan, nama or None, kontak or None)
        print(f"  Diperbarui: {pelanggan}")

    def lihat_pelanggan(self):
        cetak_ringkas(self.svc.customers)

    def lihat_pelanggan_lengkap(self):
        cetak_ringkas(self.svc.orders, self.svc.orders.size)    

    def tampil_hash(self):
        tabel = self.svc.customer_hash
        print(f"  Kapasitas {tabel.kapasitas}, isi {tabel.size}, load factor {tabel.load_factor():.2f}")
        tabrakan = 0
        for i in range(tabel.kapasitas):
            bucket = tabel.buckets[i]
            if bucket.size > 1:
                tabrakan += 1
                if tabrakan <= 5:
                    isi = []
                    node = bucket.head
                    while node is not None:
                        isi.append(node.data[0])
                        node = node.next
                    print(f"  Bucket [{i}]: " + " -> ".join(isi))
        print(f"  Bucket dengan tabrakan (collision): {tabrakan}")

    # ---------- pesanan (Linked List + Queue + Stack) ----------
    def menu_pesanan(self):
        self.jalankan("Pesanan dan dapur",
                      ["Buat pesanan", "Lihat antrean dapur", "Proses pesanan berikutnya",
                       "Selesaikan pesanan", "Batalkan pesanan by ID", "Undo pesanan terakhir",
                       "Riwayat pesanan pelanggan", "Riwayat aksi (stack)", "Lihat semua pesanan"],
                      [self.buat_pesanan, self.lihat_antrean, self.proses_dapur,
                       self.selesaikan, self.batalkan, self.undo,
                       self.riwayat_pelanggan, self.riwayat_aksi, self.lihat_pesanan])

    def buat_pesanan(self):
        id_pelanggan = baca_teks("ID pelanggan: ").upper()
        if self.svc.find_customer(id_pelanggan) is None:
            raise ValueError("Pelanggan tidak ditemukan")
        cetak_ringkas(self.svc.menus)
        items = []
        while True:
            id_menu = baca_teks("ID menu (Enter jika selesai): ").upper()
            if id_menu == "":
                break
            menu = self.svc.find_menu(id_menu)
            if menu is None:
                print("  Menu tidak ditemukan.")
                continue
            jumlah = baca_angka("Jumlah: ")
            items.append((id_menu, jumlah))
            print(f"  + {menu.nama} x{jumlah}")
        order = self.svc.create_order(id_pelanggan, items)
        print(f"  Pesanan {order.id_pesanan} dibuat, status {order.status}")
        for i in range(order.details.size):
            print(f"    {order.details.get(i)}")
        print(f"  Total {rupiah(order.total())}")

    def lihat_antrean(self):
        cetak_ringkas(self.svc.kitchen_queue_lines())

    def proses_dapur(self):
        hasil = self.svc.serve_next()
        if hasil is None:
            print("  Tidak ada pesanan yang menunggu.")
            return
        tiket, order = hasil
        print(f"  {tiket.detail()} -> pesanan {order.id_pesanan} sekarang {order.status}")

    def selesaikan(self):
        order = self.svc.complete_order(baca_teks("ID pesanan: ").upper())
        print(f"  Pesanan {order.id_pesanan} sekarang {order.status}")

    def batalkan(self):
        order = self.svc.cancel_order(baca_teks("ID pesanan: ").upper())
        print(f"  Pesanan {order.id_pesanan} sekarang {order.status}")

    def undo(self):
        order = self.svc.undo_last_action()
        print(f"  Undo berhasil: pesanan {order.id_pesanan} sekarang {order.status}")

    def riwayat_pelanggan(self):
        riwayat = self.svc.customer_history(baca_teks("ID pelanggan: ").upper())
        riwayat.traversal()

    def riwayat_aksi(self):
        aksi = self.svc.actions.items
        if aksi.is_empty():
            print("  (belum ada aksi)")
            return
        for i in range(aksi.size - 1, max(aksi.size - 11, -1), -1):
            print(f"  | {aksi.get(i)}")
        if aksi.size > 10:
            print(f"  ... dan {aksi.size - 10} aksi lebih lama")

    def lihat_pesanan(self):
        cetak_ringkas(self.svc.orders)

    # ---------- area (Array + Graph) ----------
    def menu_area(self):
        self.jalankan("Area restoran",
                      ["Tambah area", "Hubungkan dua area", "Tampil graph",
                       "Telusuri BFS", "Telusuri DFS"],
                      [self.tambah_area, self.hubungkan_area, self.tampil_graph,
                       self.telusuri_bfs, self.telusuri_dfs])

    def tambah_area(self):
        area = self.svc.add_area(baca_teks("Nama area: "))
        print(f"  Area ditambahkan dengan ID {area.id_area}")

    def hubungkan_area(self):
        a = baca_teks("Area pertama: ")
        b = baca_teks("Area kedua: ")
        self.svc.connect_areas(a, b, baca_angka("Jarak: "))
        print(f"  {a} terhubung dengan {b}")

    def tampil_graph(self):
        self.svc.area_graph.display()

    def telusuri_bfs(self):
        hasil = self.svc.route_bfs(baca_teks("Area awal: "))
        print("  BFS:", urutan(hasil, lambda x: x, 20))

    def telusuri_dfs(self):
        hasil = self.svc.route_dfs(baca_teks("Area awal: "))
        print("  DFS:", urutan(hasil, lambda x: x, 20))

    # ---------- data contoh ----------
    def muat_data(self):
        svc = self.svc
        if not (svc.menus.is_empty() and svc.customers.is_empty() and svc.areas.is_empty()):
            print("  Data sudah ada, tidak dimuat ulang.")
            return
        muat_data_contoh(svc)
        print(f"  Dimuat: {svc.menus.size} menu, {svc.customers.size} pelanggan, "
              f"{svc.orders.size} pesanan, {svc.areas.size} area")