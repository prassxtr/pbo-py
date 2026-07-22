#controller
import tkinter as tk
from p14view import bukuTamuView
from p14model import Database

class bukuTamuController:
    def __init__(self, root):
        self.model = Database()
        self.view = bukuTamuView(root,self)
        self.id_terpilih = None
        # inisialisasi tampilan tabel pertama kali
        self.load_data_tabel()

    def load_data_tabel(self):
        # 1.bersihkan tabel di view
        for baris in self.view.table.get_children():
            self.view.table.delete(baris)
        # 2.ambil data dari model
        hasil, err = self.model.load_data()
        # 3.masukkan data ke tabel di view
        if not err and hasil:
            for data in hasil:
                self.view.table.insert("", tk.END, values=data)
    def pilih_data_tabel(self, event):
        item_terpilih = self.view.table.selection()
        if item_terpilih:
            baris = self.view.table.item(item_terpilih, "values")
            self.id_terpilih = baris[0]
            self.view.isi_form(baris[0], baris[1], baris[2])

    def tambah_tamu(self):
        nama, asal = self.view.get_input()
        if not nama or not asal:
            self.view.tampilkan_pesan("Peringatan", "Nama dan Asal tidak boleh kosong!", error=True)
            return
        hasil, err = self.model.tambah_tamu(nama, asal)

        if err:
            self.view.tampilkan_pesan("Error", f"Gagal menambahkan tamu: {err}", error=True)
        else:
            self.view.tampilkan_pesan("Sukses", "Tamu berhasil ditambahkan!")
            self.load_data_tabel()
            self.view.bersihkan_form()

    def update_tamu(self):
        if not self.id_terpilih:
            self.view.tampilkan_pesan("Peringatan", "Pilih data yang akan diupdate di tabel!", error=True)
            return
        nama, asal = self.view.get_input()
        if not nama or not asal:
            self.view.tampilkan_pesan("Peringatan", "Nama dan Asal tidak boleh kosong!", error=True)
            return
        hasil, err = self.model.update_tamu(self.id_terpilih, nama, asal)
        if err:
            self.view.tampilkan_pesan("Error", f"Gagal mengupdate tamu: {err}", error=True)
        else:
            self.view.tampilkan_pesan("Sukses", "Data berhasil diupdate!")
            self.load_data_tabel()
            self.id_terpilih = None
            self.view.bersihkan_form()

    def hapus_tamu(self):
        if not self.id_terpilih:
            self.view.tampilkan_pesan("Peringatan", "Pilih data yang akan dihapus di tabel!", error=True)
            return
        hasil, err = self.model.hapus_tamu(self.id_terpilih)
        if not err:
            self.view.tampilkan_pesan("Sukses", "Data berhasil dihapus!")
            self.load_data_tabel()
            self.view.bersihkan_form()
            self.id_terpilih = None
    def bersihkan_form(self):
        self.id_terpilih = None
        self.view.bersihkan_form()

window = tk.Tk()
app = bukuTamuController(window)
window.mainloop()