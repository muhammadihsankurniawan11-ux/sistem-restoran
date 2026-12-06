"""data_generator.py - Data simulasi untuk aplikasi restoran"""
import random

MAKANAN = ["Nasi Goreng", "Mie Goreng", "Ayam Bakar", "Ayam Geprek", "Sate Ayam",
           "Soto Ayam", "Rendang", "Gado-Gado", "Nasi Uduk", "Pecel Lele"]
MINUMAN = ["Es Teh", "Es Jeruk", "Kopi Hitam", "Cappuccino", "Jus Alpukat",
           "Jus Mangga", "Teh Tarik", "Lemon Tea", "Susu Coklat", "Air Mineral"]
NAMA_DEPAN = ["Andi", "Budi", "Citra", "Dewi", "Eko", "Fajar", "Gita", "Hana", "Indra", "Joko"]
NAMA_BELAKANG = ["Saputra", "Lestari", "Wijaya", "Pratama", "Utami",
                 "Hidayat", "Kusuma", "Nugroho", "Maharani", "Setiawan"]
AREA = ["Pintu masuk", "Ruang makan", "Kasir", "Dapur", "Teras", "Toilet", "Gudang"]
JALUR = [("Pintu masuk", "Ruang makan", 5), ("Pintu masuk", "Kasir", 3), ("Ruang makan", "Kasir", 2),
         ("Ruang makan", "Dapur", 4), ("Ruang makan", "Teras", 3), ("Ruang makan", "Toilet", 6),
         ("Dapur", "Gudang", 2)]


def muat_data_contoh(svc, jumlah_pelanggan=100, jumlah_pesanan=100):
    rng = random.Random(42)

    kelompok = [(MAKANAN, ["Biasa", "Pedas", "Spesial", "Jumbo", "Komplit"], "Makanan", 15000, 45000),
                (MINUMAN, ["Biasa", "Besar", "Kecil", "Dingin", "Hangat"], "Minuman", 5000, 25000)]
    for dasar, varian, kategori, harga_min, harga_maks in kelompok:
        for nama in dasar:
            for v in varian:
                svc.add_menu(f"{nama} {v}", kategori, rng.randrange(harga_min, harga_maks, 1000))

    for i in range(jumlah_pelanggan):
        nama = f"{NAMA_DEPAN[i % 10]} {NAMA_BELAKANG[(i // 10) % 10]}"
        svc.add_customer(nama, f"08{rng.randrange(10 ** 9, 10 ** 10)}")

    for _ in range(jumlah_pesanan):
        id_pelanggan = f"C{rng.randint(1, svc.no_pelanggan):03d}"
        items = []
        for _ in range(rng.randint(1, 3)):
            items.append((f"M{rng.randint(1, svc.no_menu):03d}", rng.randint(1, 3)))
        svc.create_order(id_pelanggan, items)

    for _ in range(jumlah_pesanan * 6 // 10):
        svc.serve_next()
    for i in range(jumlah_pesanan * 4 // 10):
        svc.complete_order(f"P{i + 1:03d}")
    for i in range(jumlah_pesanan // 20):
        svc.cancel_order(f"P{jumlah_pesanan - i:03d}")

    for nama in AREA:
        svc.add_area(nama)
    for a, b, jarak in JALUR:
        svc.connect_areas(a, b, jarak)