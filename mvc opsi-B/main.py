import tkinter as tk
from model import InventarisModel
from view import InventarisView

class InventarisController:
    def __init__(self, root):
        self.model = InventarisModel()
        self.view = InventarisView(root, self)
        self.kode_terpilih = None
        # Load data awal saat aplikasi dibuka
        self.load_data_tabel()

    def load_data_tabel(self):
        """Memuat data dari model ke tabel di view"""
        # 1. Bersihkan tabel di view
        for baris in self.view.table.get_children():
            self.view.table.delete(baris)
        
        # 2. Ambil data dari model
        hasil, err = self.model.get_semua_barang()
        
        # 3. Masukkan data ke tabel di view
        if not err and hasil:
            for data in hasil:
                self.view.table.insert("", tk.END, values=data)

    def pilih_data_tabel(self, event):
        """Handler saat user memilih baris di tabel"""
        item_terpilih = self.view.table.selection()
        if item_terpilih:
            baris = self.view.table.item(item_terpilih, "values")
            self.kode_terpilih = baris[0] # Simpan kode barang yang dipilih
            self.view.isi_form(baris[0], baris[1], baris[2], baris[3])

    def simpan_barang(self):
        """Handler tombol Simpan (Tambah Baru)"""
        kode, nama, kategori, harga = self.view.get_input()

        # Validasi Input
        if not kode or not nama or not kategori or not harga:
            self.view.tampilkan_pesan("Peringatan", "Semua field harus diisi!", error=True)
            return
        
        try:
            harga_int = int(harga)
        except ValueError:
            self.view.tampilkan_pesan("Error", "Harga harus berupa angka!", error=True)
            return

        hasil, err = self.model.tambah_barang(kode, nama, kategori, harga_int)
        
        if err:
            self.view.tampilkan_pesan("Error", f"Gagal menyimpan: {err}", error=True)
        else:
            self.view.tampilkan_pesan("Sukses", "Barang berhasil ditambahkan!")
            self.load_data_tabel()
            self.view.bersihkan_form()

    def update_barang(self):
        """Handler tombol Update"""
        if not self.kode_terpilih:
            self.view.tampilkan_pesan("Peringatan", "Pilih data di tabel untuk diupdate!", error=True)
            return

        kode, nama, kategori, harga = self.view.get_input()

        if not nama or not kategori or not harga:
            self.view.tampilkan_pesan("Peringatan", "Data tidak boleh kosong!", error=True)
            return
        
        try:
            harga_int = int(harga)
        except ValueError:
            self.view.tampilkan_pesan("Error", "Harga harus berupa angka!", error=True)
            return

        hasil, err = self.model.update_barang(kode, nama, kategori, harga_int)

        if err:
            self.view.tampilkan_pesan("Error", f"Gagal update: {err}", error=True)
        else:
            self.view.tampilkan_pesan("Sukses", "Data berhasil diupdate!")
            self.load_data_tabel()
            self.kode_terpilih = None
            self.view.bersihkan_form()

    def hapus_barang(self):
        """Handler tombol Hapus"""
        if not self.kode_terpilih:
            self.view.tampilkan_pesan("Peringatan", "Pilih data di tabel untuk dihapus!", error=True)
            return

        hasil, err = self.model.hapus_barang(self.kode_terpilih)

        if not err:
            self.view.tampilkan_pesan("Sukses", "Data berhasil dihapus!")
            self.load_data_tabel()
            self.view.bersihkan_form()
            self.kode_terpilih = None

    def bersihkan_form(self):
        """Handler tombol Bersihkan"""
        self.kode_terpilih = None
        self.view.bersihkan_form()

# Menjalankan Aplikasi
if __name__ == "__main__":
    window = tk.Tk()
    app = InventarisController(window)
    window.mainloop()