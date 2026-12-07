from struktur import DynamicArray, Stack, Queue, BST, HashTable, Graph
from models import Menu, Customer, Order, Area, KitchenTicket, ActionRecord


class RestaurantService:
    def __init__(self):
        self.menus = DynamicArray()
        self.menu_bst = BST()
        self.customers = DynamicArray()
        self.customer_hash = HashTable()
        self.areas = DynamicArray()
        self.area_graph = Graph()
        self.orders = DynamicArray()
        self.kitchen_queue = Queue()
        self.actions = Stack()
        self.no_menu = 0
        self.no_pelanggan = 0
        self.no_pesanan = 0
        self.no_area = 0
        self.no_tiket = 0

    def add_menu(self, nama, kategori, harga):
        if nama.strip() == "" or kategori.strip() == "":
            raise ValueError("Nama dan kategori tidak boleh kosong")
        menu = Menu(f"M{self.no_menu + 1:03d}", nama, kategori, harga)
        self.no_menu += 1
        self.menus.append(menu)
        self.menu_bst.insert(menu.id_menu, menu)
        return menu

    def find_menu(self, id_menu):
        return self.menu_bst.search(id_menu)

    def update_menu_price(self, id_menu, harga_baru):
        menu = self.find_menu(id_menu)
        if menu is None:
            raise ValueError("Menu tidak ditemukan")
        menu.update_harga(harga_baru)
        return menu

    def delete_menu(self, id_menu):
        menu = self.find_menu(id_menu)
        if menu is None:
            raise ValueError("Menu tidak ditemukan")
        self.menu_bst.delete(id_menu)
        self.menus.remove_at(self.menus.find_index(lambda m: m.id_menu == id_menu))
        return menu

    def menus_sorted(self):
        return self.menu_bst.inorder()

    def add_customer(self, nama, kontak):
        if nama.strip() == "":
            raise ValueError("Nama pelanggan tidak boleh kosong")
        pelanggan = Customer(f"C{self.no_pelanggan + 1:03d}", nama, kontak)
        self.no_pelanggan += 1
        self.customers.append(pelanggan)
        self.customer_hash.insert(pelanggan.id_pelanggan, pelanggan)
        return pelanggan

    def find_customer(self, id_pelanggan):
        return self.customer_hash.search(id_pelanggan)

    def update_customer(self, id_pelanggan, nama=None, kontak=None):
        pelanggan = self.find_customer(id_pelanggan)
        if pelanggan is None:
            raise ValueError("Pelanggan tidak ditemukan")
        if nama is not None and nama.strip() == "":
            raise ValueError("Nama pelanggan tidak boleh kosong")
        pelanggan.update(nama, kontak)
        return pelanggan

    def delete_customer(self, id_pelanggan):
        pelanggan = self.find_customer(id_pelanggan)
        if pelanggan is None:
            raise ValueError("Pelanggan tidak ditemukan")
        aktif = pelanggan.riwayat.search(lambda o: o.status in ("MENUNGGU", "DIPROSES"))
        if aktif is not None:
            raise ValueError(f"Pelanggan masih punya pesanan aktif ({aktif.id_pesanan})")
        self.customer_hash.delete(id_pelanggan)
        self.customers.remove_at(self.customers.find_index(lambda c: c.id_pelanggan == id_pelanggan))
        return pelanggan

    def find_order(self, id_pesanan):
        i = self.orders.find_index(lambda o: o.id_pesanan == id_pesanan)
        return self.orders.get(i) if i != -1 else None

    def create_order(self, id_pelanggan, daftar_item):
        """daftar_item: kumpulan pasangan (id_menu, jumlah)."""
        pelanggan = self.find_customer(id_pelanggan)
        if pelanggan is None:
            raise ValueError("Pelanggan tidak ditemukan")
        if len(daftar_item) == 0:
            raise ValueError("Pesanan harus berisi minimal satu menu")
        for id_menu, jumlah in daftar_item:  
            if self.find_menu(id_menu) is None:
                raise ValueError(f"Menu {id_menu} tidak ditemukan")
            if jumlah <= 0:
                raise ValueError("Jumlah harus lebih dari 0")

        order = Order(f"P{self.no_pesanan + 1:03d}", id_pelanggan)
        self.no_pesanan += 1
        for id_menu, jumlah in daftar_item:
            order.add_detail(self.find_menu(id_menu), jumlah)

        self.orders.append(order)                       
        pelanggan.riwayat.insert_first(order)           
        self.no_tiket += 1
        self.kitchen_queue.enqueue(KitchenTicket(self.no_tiket, order.id_pesanan))  
        self.actions.push(ActionRecord("BUAT_PESANAN", order.id_pesanan,
                                       f"Pesanan {order.id_pesanan} dibuat untuk {id_pelanggan}"))
        return order

    def serve_next(self):
        """Dapur mengambil tiket terdepan. Tiket pesanan yang sudah dibatalkan dilewati."""
        while not self.kitchen_queue.is_empty():
            tiket = self.kitchen_queue.dequeue()
            order = self.find_order(tiket.id_pesanan)
            if order.status == "MENUNGGU":
                order.set_status("DIPROSES")
                return tiket, order
        return None

    def complete_order(self, id_pesanan):
        order = self.find_order(id_pesanan)
        if order is None:
            raise ValueError("Pesanan tidak ditemukan")
        if order.status != "DIPROSES":
            raise ValueError("Hanya pesanan berstatus DIPROSES yang bisa diselesaikan")
        order.set_status("SELESAI")
        return order

    def cancel_order(self, id_pesanan):
        order = self.find_order(id_pesanan)
        if order is None:
            raise ValueError("Pesanan tidak ditemukan")
        if order.status == "SELESAI":
            raise ValueError("Pesanan sudah selesai, tidak bisa dibatalkan")
        if order.status == "DIBATALKAN":
            raise ValueError("Pesanan sudah dibatalkan")
        order.set_status("DIBATALKAN")
        return order

    def undo_last_action(self):
        """Batalkan pesanan terakhir yang dibuat (aksi teratas di Stack).

        Aksi yang pesanannya sudah DIBATALKAN (misalnya lewat menu batalkan)
        tidak perlu di-undo lagi, jadi dibuang dari Stack dan dilewati.
        Aksi baru diambil (pop) dari Stack setelah pembatalan berhasil.
        Kalau gagal (pesanan sudah SELESAI), aksi tetap di Stack.
        """
        while not self.actions.is_empty():
            catatan = self.actions.peek()
            if self.find_order(catatan.payload).status == "DIBATALKAN":
                self.actions.pop()
                continue
            order = self.cancel_order(catatan.payload)
            self.actions.pop()
            return order
        raise ValueError("Tidak ada aksi yang bisa di-undo")

    def next_kitchen_ticket(self):
        """Tiket terdepan di antrean dapur tanpa mengeluarkannya (front)."""
        if self.kitchen_queue.is_empty():
            return None
        return self.kitchen_queue.front()

    def last_action(self):
        """Aksi teratas di Stack tanpa mengeluarkannya (peek)."""
        if self.actions.is_empty():
            return None
        return self.actions.peek()

    def kitchen_queue_lines(self):
        hasil = DynamicArray()
        node = self.kitchen_queue.depan
        while node is not None:
            tiket = node.data
            order = self.find_order(tiket.id_pesanan)
            hasil.append(f"{tiket.detail()} | status {order.status}")
            node = node.next
        return hasil

    def customer_history(self, id_pelanggan):
        pelanggan = self.find_customer(id_pelanggan)
        if pelanggan is None:
            raise ValueError("Pelanggan tidak ditemukan")
        return pelanggan.riwayat

    def find_in_history(self, id_pelanggan, id_pesanan):
        """Cari satu pesanan di riwayat (Linked List) pelanggan."""
        return self.customer_history(id_pelanggan).search(lambda o: o.id_pesanan == id_pesanan)

    def clean_history(self, id_pelanggan):
        """Hapus pesanan berstatus DIBATALKAN dari riwayat (Linked List) pelanggan."""
        riwayat = self.customer_history(id_pelanggan)
        jumlah = 0
        while riwayat.delete(lambda o: o.status == "DIBATALKAN") is not None:
            jumlah += 1
        return jumlah

    def add_area(self, nama):
        if nama.strip() == "":
            raise ValueError("Nama area tidak boleh kosong")
        area = Area(f"A{self.no_area + 1:03d}", nama)
        self.area_graph.add_vertex(nama)  
        self.no_area += 1
        self.areas.append(area)
        return area

    def connect_areas(self, nama_a, nama_b, jarak=1):
        self.area_graph.add_edge(nama_a, nama_b, jarak)

    def route_bfs(self, nama_awal):
        return self.area_graph.bfs(nama_awal)

    def route_dfs(self, nama_awal):
        return self.area_graph.dfs(nama_awal)