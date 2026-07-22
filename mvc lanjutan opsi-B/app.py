import tkinter as tk
from models.database import InventarisModel
from views.gui_main import InventarisView

class InventarisController:
    def __init__(self, root):
        self.model = InventarisModel()
        self.view = InventarisView(root, self)
        self.kode_terpilih = None
        # Inisialisasi tampilan tabel pertama kali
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
        """Handler ketika baris di tabel dipilih"""
        item_terpilih = self.view.table.selection()
        if item_terpilih:
            baris = self.view.table.item(item_terpilih, "values")
            self.kode_terpilih = baris[0]
            self.view.isi_form(baris[0], baris[1], baris[2], baris[3])
    
    def tambah_barang(self):
        """Handler untuk menambah barang baru"""
        kode_barang, nama_barang, kategori, harga = self.view.get_input()
        
        # Validasi input
        if not kode_barang or not nama_barang or not kategori or not harga:
            self.view.tampilkan_pesan(
                "Peringatan", 
                "Semua field harus diisi!", 
                error=True
            )
            return
        
        # Validasi harga harus angka/integer
        try:
            harga = int(harga)
            if harga < 0:
                raise ValueError("Harga tidak boleh negatif")
        except ValueError:
            self.view.tampilkan_pesan(
                "Peringatan", 
                "Harga harus berupa angka/integer positif!", 
                error=True
            )
            return
        
        # Simpan ke model
        hasil, err = self.model.tambah_barang(
            kode_barang, nama_barang, kategori, harga
        )
        
        if err:
            self.view.tampilkan_pesan(
                "Error", 
                f"Gagal menambahkan barang: {err}", 
                error=True
            )
        else:
            self.view.tampilkan_pesan("Sukses", "Barang berhasil ditambahkan!")
            self.load_data_tabel()
            self.view.bersihkan_form()
    
    def update_barang(self):
        """Handler untuk update barang"""
        if not self.kode_terpilih:
            self.view.tampilkan_pesan(
                "Peringatan", 
                "Pilih data yang akan diupdate di tabel!", 
                error=True
            )
            return
        
        kode_barang, nama_barang, kategori, harga = self.view.get_input()
        
        # Validasi input
        if not nama_barang or not kategori or not harga:
            self.view.tampilkan_pesan(
                "Peringatan", 
                "Nama, Kategori, dan Harga tidak boleh kosong!", 
                error=True
            )
            return
        
        # Validasi harga harus angka/integer
        try:
            harga = int(harga)
            if harga < 0:
                raise ValueError("Harga tidak boleh negatif")
        except ValueError:
            self.view.tampilkan_pesan(
                "Peringatan", 
                "Harga harus berupa angka/integer positif!", 
                error=True
            )
            return
        
        # Update di model
        hasil, err = self.model.update_barang(
            kode_barang, nama_barang, kategori, harga
        )
        
        if err:
            self.view.tampilkan_pesan(
                "Error", 
                f"Gagal mengupdate barang: {err}", 
                error=True
            )
        else:
            self.view.tampilkan_pesan("Sukses", "Data berhasil diupdate!")
            self.load_data_tabel()
            self.kode_terpilih = None
            self.view.bersihkan_form()
    
    def hapus_barang(self):
        """Handler untuk menghapus barang"""
        if not self.kode_terpilih:
            self.view.tampilkan_pesan(
                "Peringatan", 
                "Pilih data yang akan dihapus di tabel!", 
                error=True
            )
            return
        
        # Konfirmasi hapus
        from tkinter import messagebox
        konfirmasi = messagebox.askyesno(
            "Konfirmasi", 
            "Apakah Anda yakin ingin menghapus barang ini?"
        )
        
        if konfirmasi:
            hasil, err = self.model.hapus_barang(self.kode_terpilih)
            
            if not err:
                self.view.tampilkan_pesan("Sukses", "Data berhasil dihapus!")
                self.load_data_tabel()
                self.view.bersihkan_form()
                self.kode_terpilih = None
    
    def bersihkan_form(self):
        """Handler untuk membersihkan form"""
        self.kode_terpilih = None
        self.view.bersihkan_form()

# Main program
if __name__ == "__main__":
    window = tk.Tk()
    app = InventarisController(window)
    window.mainloop()