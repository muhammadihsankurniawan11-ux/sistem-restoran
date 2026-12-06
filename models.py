from datetime import date
from struktur import DynamicArray, LinkedList

STATUS_VALID = ("MENUNGGU", "DIPROSES", "SELESAI", "DIBATALKAN")


def rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


class Menu:
    def __init__(self, id_menu, nama, kategori, harga):
        if harga <= 0:
            raise ValueError("Harga harus lebih dari 0")
        self.id_menu = id_menu
        self.nama = nama
        self.kategori = kategori
        self.harga = harga

    def update_harga(self, harga_baru):
        if harga_baru <= 0:
            raise ValueError("Harga harus lebih dari 0")
        self.harga = harga_baru

    def __str__(self):
        return f"{self.id_menu} | {self.nama} | {self.kategori} | {rupiah(self.harga)}"


class Customer:
    def __init__(self, id_pelanggan, nama, kontak):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.kontak = kontak
        self.riwayat = LinkedList() 

    def update(self, nama=None, kontak=None):
        if nama is not None:
            self.nama = nama
        if kontak is not None:
            self.kontak = kontak

    def __str__(self):
        return f"{self.id_pelanggan} | {self.nama} | {self.kontak} | {self.riwayat.size} pesanan"


class OrderDetail:
    def __init__(self, id_pesanan, id_menu, jumlah, subtotal):
        self.id_pesanan = id_pesanan
        self.id_menu = id_menu
        self.jumlah = jumlah
        self.subtotal = subtotal

    def __str__(self):
        return f"{self.id_menu} x{self.jumlah} = {rupiah(self.subtotal)}"

class Order:
    def __init__(self, id_pesanan, id_pelanggan, tanggal=None):
        self.id_pesanan = id_pesanan
        self.id_pelanggan = id_pelanggan
        self.tanggal = tanggal if tanggal is not None else str(date.today())
        self.status = "MENUNGGU"
        self.details = DynamicArray()  

    def add_detail(self, menu, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah harus lebih dari 0")
        subtotal = menu.harga * jumlah
        self.details.append(OrderDetail(self.id_pesanan, menu.id_menu, jumlah, subtotal))

    def set_status(self, status_baru):
        if status_baru not in STATUS_VALID:
            raise ValueError("Status tidak valid")
        self.status = status_baru

    def total(self):
        jumlah = 0
        for i in range(self.details.size):
            jumlah += self.details.get(i).subtotal
        return jumlah

    def __str__(self):
        return (f"{self.id_pesanan} | pelanggan {self.id_pelanggan} | {self.tanggal} | "
                f"{self.status} | {self.details.size} item | {rupiah(self.total())}")

class Area:
    def __init__(self, id_area, nama):
        self.id_area = id_area
        self.nama = nama

    def __str__(self):
        return f"{self.id_area} | {self.nama}"

class KitchenTicket:
    def __init__(self, nomor, id_pesanan):
        self.nomor = nomor
        self.id_pesanan = id_pesanan

    def detail(self):
        return f"Tiket #{self.nomor:03d} untuk pesanan {self.id_pesanan}"

    def __str__(self):
        return self.detail()

class ActionRecord:
    def __init__(self, jenis, payload, keterangan):
        self.jenis = jenis         
        self.payload = payload      
        self.keterangan = keterangan

    def __str__(self):
        return f"[{self.jenis}] {self.keterangan}"
