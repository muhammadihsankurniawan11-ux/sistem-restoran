"""Unit test sistem restoran.

Jalankan dari folder utama project:
    python -m unittest discover tests -v
"""
import os
import random
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from struktur import DynamicArray, LinkedList, Stack, Queue, BST, HashTable, Graph
from models import Menu, Customer, Order, rupiah
from service import RestaurantService
from data_generator import muat_data_contoh


def isi(arr):
    return [arr.get(i) for i in range(arr.size)]


def isi_ll(ll):
    hasil, node = [], ll.head
    while node is not None:
        hasil.append(node.data)
        node = node.next
    return hasil


class TesDynamicArray(unittest.TestCase):
    def test_append_dan_resize(self):
        a = DynamicArray()
        for i in range(10):
            a.append(i)
        self.assertEqual(isi(a), list(range(10)))
        self.assertEqual(a.kapasitas, 16)

    def test_insert_set_remove(self):
        a = DynamicArray()
        for v in "abd":
            a.append(v)
        a.insert(2, "c")
        a.set(0, "A")
        self.assertEqual(isi(a), ["A", "b", "c", "d"])
        self.assertEqual(a.remove_at(1), "b")
        self.assertEqual(isi(a), ["A", "c", "d"])

    def test_find_index_dan_indeks_tidak_valid(self):
        a = DynamicArray()
        a.append(5)
        self.assertEqual(a.find_index(lambda x: x == 5), 0)
        self.assertEqual(a.find_index(lambda x: x == 9), -1)
        for aksi in (lambda: a.get(1), lambda: a.set(-1, 0), lambda: a.remove_at(3), lambda: a.insert(5, 0)):
            self.assertRaises(IndexError, aksi)


class TesLinkedList(unittest.TestCase):
    def test_insert_search_delete_traversal(self):
        ll = LinkedList()
        ll.insert_last(2)
        ll.insert_first(1)
        ll.insert_last(3)
        self.assertEqual(isi_ll(ll), [1, 2, 3])
        self.assertEqual(ll.search(lambda x: x > 1), 2)
        self.assertIsNone(ll.search(lambda x: x > 5))
        self.assertEqual(ll.delete(lambda x: x == 1), 1)   # head
        self.assertEqual(ll.delete(lambda x: x == 3), 3)   # ekor
        self.assertIsNone(ll.delete(lambda x: x == 9))     # tidak ada
        self.assertEqual((isi_ll(ll), ll.size), ([2], 1))


class TesStackQueue(unittest.TestCase):
    def test_stack_lifo(self):
        s = Stack()
        for v in (1, 2, 3):
            s.push(v)
        self.assertEqual(s.peek(), 3)
        self.assertEqual([s.pop(), s.pop(), s.pop()], [3, 2, 1])
        self.assertRaises(IndexError, s.pop)
        self.assertRaises(IndexError, s.peek)

    def test_queue_fifo(self):
        q = Queue()
        for v in (1, 2, 3):
            q.enqueue(v)
        self.assertEqual(q.front(), 1)
        self.assertEqual([q.dequeue(), q.dequeue(), q.dequeue()], [1, 2, 3])
        self.assertIsNone(q.belakang)
        self.assertRaises(IndexError, q.dequeue)
        q.enqueue(4)
        self.assertEqual(q.front(), 4)


class TesBST(unittest.TestCase):
    def setUp(self):
        self.b = BST()
        for k in (50, 30, 70, 20, 40, 60, 80):
            self.b.insert(k, f"d{k}")

    def test_traversal(self):
        self.assertEqual(isi(self.b.inorder()), [f"d{k}" for k in (20, 30, 40, 50, 60, 70, 80)])
        self.assertEqual(isi(self.b.preorder()), [f"d{k}" for k in (50, 30, 20, 40, 70, 60, 80)])
        self.assertEqual(isi(self.b.postorder()), [f"d{k}" for k in (20, 40, 30, 60, 80, 70, 50)])

    def test_search_delete_tiga_kasus(self):
        self.assertEqual(self.b.search(40), "d40")
        self.assertIsNone(self.b.search(45))
        self.assertTrue(self.b.delete(20))   # daun
        self.assertTrue(self.b.delete(30))   # satu anak
        self.assertTrue(self.b.delete(50))   # dua anak (root)
        self.assertFalse(self.b.delete(99))
        self.assertEqual(isi(self.b.inorder()), [f"d{k}" for k in (40, 60, 70, 80)])
        self.assertEqual(self.b.size, 4)

    def test_key_duplikat(self):
        self.assertRaises(ValueError, self.b.insert, 50, "x")

    def test_seimbang_untuk_key_berurutan_dan_acak(self):
        b = BST()
        for i in range(1, 1001):
            b.insert(f"M{i:04d}", i)
        self.assertLessEqual(b.height(), 14)   # AVL: <= 1.44 log2(n)

        def cek(node):
            if node is None:
                return 0
            kiri, kanan = cek(node.left), cek(node.right)
            self.assertLessEqual(abs(kiri - kanan), 1)
            return 1 + max(kiri, kanan)

        rng, b, ada = random.Random(7), BST(), set()
        for _ in range(3000):
            k = rng.randint(0, 300)
            if k in ada:
                b.delete(k)
                ada.discard(k)
            else:
                b.insert(k, k)
                ada.add(k)
            cek(b.root)
        self.assertEqual(isi(b.inorder()), sorted(ada))


class TesHashTable(unittest.TestCase):
    def test_insert_search_delete(self):
        h = HashTable()
        h.insert("C001", "Andi")
        self.assertEqual(h.search("C001"), "Andi")
        self.assertIsNone(h.search("C999"))
        self.assertRaises(ValueError, h.insert, "C001", "lagi")
        self.assertTrue(h.delete("C001"))
        self.assertFalse(h.delete("C001"))
        self.assertEqual(h.size, 0)

    def test_collision_chaining(self):
        h = HashTable(kapasitas=5)
        for k in ("C001", "C006", "C010"):   # ketiganya indeks 2 saat m=5
            self.assertEqual(h.indeks(k), 2)
            h.insert(k, k)
        self.assertEqual([p[0] for p in isi_ll(h.buckets[2])], ["C001", "C006", "C010"])
        self.assertEqual([h.search(k) for k in ("C001", "C006", "C010")], ["C001", "C006", "C010"])

    def test_load_factor_dan_resize(self):
        h = HashTable(kapasitas=5)
        for i in range(1, 4):
            h.insert(f"K{i}", i)
        self.assertAlmostEqual(h.load_factor(), 0.6)
        h.insert("K4", 4)   # 4/5 = 0.8 > 0.75
        self.assertEqual(h.kapasitas, 10)
        self.assertEqual(h.riwayat_resize.get(0), (5, 10, 4))
        for i in range(5, 101):
            h.insert(f"K{i}", i)
        self.assertLessEqual(h.load_factor(), 0.75)
        self.assertTrue(all(h.search(f"K{i}") == i for i in range(1, 101)))


class TesGraph(unittest.TestCase):
    def buat(self, **kw):
        g = Graph(**kw)
        for v in "ABCDE":
            g.add_vertex(v)
        for a, b, w in (("A", "B", 2), ("A", "C", 5), ("B", "D", 1), ("C", "E", 3)):
            g.add_edge(a, b, w)
        return g

    def test_tidak_berarah(self):
        g = self.buat()
        self.assertEqual(isi(g.bfs("A")), list("ABCDE"))
        self.assertEqual(isi(g.dfs("A")), list("ABDCE"))
        self.assertEqual(isi(g.bfs("D")), list("DBACE"))
        self.assertEqual(g.jenis(), "tidak berarah, berbobot")

    def test_berarah_dan_tidak_berbobot(self):
        g = self.buat(berarah=True, berbobot=False)
        self.assertEqual(isi(g.bfs("D")), ["D"])           # D tidak punya sisi keluar
        self.assertEqual(isi(g.bfs("A")), list("ABCDE"))
        self.assertEqual(isi_ll(g.simpul.get(0).tetangga), [("B", 1), ("C", 1)])

    def test_error_dan_tanpa_duplikat(self):
        g = self.buat()
        self.assertRaises(ValueError, g.add_vertex, "A")
        self.assertRaises(ValueError, g.add_edge, "A", "Z")
        self.assertRaises(ValueError, g.bfs, "Z")
        g.add_edge("A", "B", 9)
        self.assertEqual(isi(g.neighbors("A")), ["B", "C"])


class TesModel(unittest.TestCase):
    def test_validasi_dan_total(self):
        self.assertRaises(ValueError, Menu, "M1", "X", "Makanan", 0)
        m = Menu("M1", "Nasi", "Makanan", 15000)
        self.assertRaises(ValueError, m.update_harga, -1)
        o = Order("P1", "C1")
        o.add_detail(m, 2)
        o.add_detail(Menu("M2", "Teh", "Minuman", 5000), 1)
        self.assertEqual(o.total(), 35000)
        self.assertRaises(ValueError, o.add_detail, m, 0)
        self.assertRaises(ValueError, o.set_status, "HILANG")
        self.assertEqual(rupiah(1234567), "Rp1.234.567")


class TesService(unittest.TestCase):
    def setUp(self):
        s = self.s = RestaurantService()
        s.add_menu("Nasi Goreng", "Makanan", 20000)
        s.add_menu("Es Teh", "Minuman", 5000)
        s.add_customer("Andi", "0811")
        s.add_customer("Budi", "0822")

    def test_menu_crud_sinkron_array_dan_bst(self):
        s = self.s
        self.assertRaises(ValueError, s.add_menu, " ", "Makanan", 1000)
        self.assertEqual(s.update_menu_price("M002", 6000).harga, 6000)
        s.delete_menu("M001")
        self.assertIsNone(s.find_menu("M001"))
        self.assertEqual((s.menus.size, s.menu_bst.size), (1, 1))
        self.assertRaises(ValueError, s.delete_menu, "M001")
        self.assertEqual(s.add_menu("Kopi", "Minuman", 8000).id_menu, "M003")

    def test_pelanggan(self):
        s = self.s
        self.assertRaises(ValueError, s.update_customer, "C001", nama=" ")
        self.assertEqual(s.update_customer("C001", kontak="0899").kontak, "0899")
        s.delete_customer("C002")
        self.assertIsNone(s.find_customer("C002"))
        self.assertEqual((s.customers.size, s.customer_hash.size), (1, 1))
        self.assertRaises(ValueError, s.delete_customer, "C002")

    def test_hapus_pelanggan_dengan_pesanan_aktif_ditolak(self):
        s = self.s
        s.create_order("C001", [("M001", 1)])
        self.assertRaises(ValueError, s.delete_customer, "C001")
        s.cancel_order("P001")
        s.delete_customer("C001")

    def test_validasi_pesanan(self):
        s = self.s
        self.assertRaises(ValueError, s.create_order, "C999", [("M001", 1)])
        self.assertRaises(ValueError, s.create_order, "C001", [])
        self.assertRaises(ValueError, s.create_order, "C001", [("M999", 1)])
        self.assertRaises(ValueError, s.create_order, "C001", [("M001", 0)])
        self.assertEqual(s.orders.size, 0)

    def test_alur_pesanan_lengkap(self):
        s = self.s
        o1 = s.create_order("C001", [("M001", 2), ("M002", 1)])
        o2 = s.create_order("C001", [("M002", 3)])
        o3 = s.create_order("C002", [("M001", 1)])
        self.assertEqual(o1.total(), 45000)
        self.assertEqual([o.id_pesanan for o in isi_ll(s.customer_history("C001"))], ["P002", "P001"])
        self.assertEqual(s.next_kitchen_ticket().id_pesanan, "P001")
        s.cancel_order("P002")
        tiket, order = s.serve_next()
        self.assertEqual((order.id_pesanan, order.status), ("P001", "DIPROSES"))
        tiket, order = s.serve_next()       # P002 batal, dilewati
        self.assertEqual(order.id_pesanan, "P003")
        self.assertIsNone(s.serve_next())
        self.assertRaises(ValueError, s.complete_order, "P002")
        self.assertEqual(s.complete_order("P001").status, "SELESAI")
        self.assertRaises(ValueError, s.cancel_order, "P001")
        self.assertRaises(ValueError, s.cancel_order, "P002")

    def test_undo(self):
        s = self.s
        s.create_order("C001", [("M001", 1)])
        s.create_order("C002", [("M001", 1)])
        self.assertEqual(s.last_action().payload, "P002")
        self.assertEqual(s.undo_last_action().id_pesanan, "P002")
        s.serve_next()
        s.complete_order("P001")
        self.assertRaises(ValueError, s.undo_last_action)
        self.assertEqual(s.actions.items.size, 1)   # aksi tidak hilang
        self.assertRaises(ValueError, RestaurantService().undo_last_action)

    def test_undo_melewati_pesanan_yang_sudah_batal(self):
        s = self.s
        for _ in range(3):
            s.create_order("C001", [("M001", 1)])
        s.cancel_order("P003")             # dibatalkan lewat menu, bukan undo
        s.cancel_order("P002")
        self.assertEqual(s.undo_last_action().id_pesanan, "P001")
        self.assertTrue(s.actions.is_empty())
        self.assertRaises(ValueError, s.undo_last_action)

    def test_undo_berturut_pada_data_contoh(self):
        s = RestaurantService()
        muat_data_contoh(s)                # P096-P100 sudah DIBATALKAN, P001-P040 SELESAI
        hasil = [s.undo_last_action().id_pesanan for _ in range(3)]
        self.assertEqual(hasil, ["P095", "P094", "P093"])

    def test_cari_dan_bersihkan_riwayat(self):
        s = self.s
        s.create_order("C001", [("M001", 1)])
        s.create_order("C001", [("M002", 1)])
        s.cancel_order("P001")
        self.assertEqual(s.find_in_history("C001", "P002").id_pesanan, "P002")
        self.assertIsNone(s.find_in_history("C001", "P999"))
        self.assertEqual(s.clean_history("C001"), 1)
        self.assertEqual([o.id_pesanan for o in isi_ll(s.customer_history("C001"))], ["P002"])

    def test_area(self):
        s = self.s
        for nama in ("Kasir", "Dapur", "Gudang"):
            s.add_area(nama)
        s.connect_areas("Kasir", "Dapur", 4)
        s.connect_areas("Dapur", "Gudang", 2)
        self.assertEqual(isi(s.route_bfs("Gudang")), ["Gudang", "Dapur", "Kasir"])
        self.assertEqual(isi(s.route_dfs("Kasir")), ["Kasir", "Dapur", "Gudang"])
        self.assertRaises(ValueError, s.add_area, "Kasir")
        self.assertRaises(ValueError, s.add_area, "  ")
        self.assertRaises(ValueError, s.connect_areas, "Kasir", "Atap")


class TesDataContoh(unittest.TestCase):
    def test_minimal_100_record_dan_status(self):
        s = RestaurantService()
        muat_data_contoh(s)
        self.assertEqual((s.menus.size, s.customers.size, s.orders.size, s.areas.size), (100, 100, 100, 7))
        status = [s.orders.get(i).status for i in range(100)]
        self.assertEqual({k: status.count(k) for k in set(status)},
                         {"SELESAI": 40, "DIPROSES": 20, "MENUNGGU": 35, "DIBATALKAN": 5})
        self.assertEqual(s.menu_bst.height(), 7)
        self.assertLessEqual(s.customer_hash.load_factor(), 0.75)


if __name__ == "__main__":
    unittest.main(verbosity=2)
