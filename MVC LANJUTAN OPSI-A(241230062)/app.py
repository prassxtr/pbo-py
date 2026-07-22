import tkinter as tk
from models.database import MahasiswaModel
from views.gui_main import SiakadView

class SiakadController:
    def __init__(self, root):
        self.model = MahasiswaModel()
        self.view = SiakadView(root, self)
        self.nim_terpilih = None
        # Inisialisasi tampilan tabel pertama kali
        self.load_data_tabel()

    def load_data_tabel(self):
        """Memuat data dari model ke tabel di view"""
        # 1. Bersihkan tabel di view
        for baris in self.view.table.get_children():
            self.view.table.delete(baris)

        # 2. Ambil data dari model
        hasil, err = self.model.get_semua_mhs()

        # 3. Masukkan data ke tabel di view
        if not err and hasil:
            for data in hasil:
                self.view.table.insert("", tk.END, values=data)

    def pilih_data_tabel(self, event):
        """Handler ketika baris di tabel dipilih"""
        item_terpilih = self.view.table.selection()
        if item_terpilih:
            baris = self.view.table.item(item_terpilih, "values")
            self.nim_terpilih = baris[0]
            self.view.isi_form(baris[0], baris[1], baris[2], baris[3])

    def tambah_mhs(self):
        """Handler untuk menambah mahasiswa baru"""
        nim, nama, jurusan, tahun = self.view.get_input()

        # Validasi input tidak boleh kosong
        if not nim or not nama or not jurusan or not tahun:
            self.view.tampilkan_pesan(
                "Peringatan",
                "Semua field harus diisi!",
                error=True
            )
            return

        # Validasi tahun harus angka/integer
        try:
            tahun = int(tahun)
            if tahun < 1900 or tahun > 2100:
                raise ValueError("Tahun tidak valid")
        except ValueError:
            self.view.tampilkan_pesan(
                "Peringatan",
                "Tahun harus berupa angka/integer yang valid!",
                error=True
            )
            return

        # Simpan ke model
        hasil, err = self.model.tambah_mhs(nim, nama, jurusan, tahun)

        if err:
            self.view.tampilkan_pesan(
                "Error",
                f"Gagal menambahkan mahasiswa: {err}",
                error=True
            )
        else:
            self.view.tampilkan_pesan("Sukses", "Mahasiswa berhasil ditambahkan!")
            self.load_data_tabel()
            self.view.bersihkan_form()

    def update_mhs(self):
        """Handler untuk update mahasiswa"""
        if not self.nim_terpilih:
            self.view.tampilkan_pesan(
                "Peringatan",
                "Pilih data yang akan diupdate di tabel!",
                error=True
            )
            return

        nim, nama, jurusan, tahun = self.view.get_input()

        # Validasi input
        if not nama or not jurusan or not tahun:
            self.view.tampilkan_pesan(
                "Peringatan",
                "Nama, Jurusan, dan Tahun tidak boleh kosong!",
                error=True
            )
            return

        # Validasi tahun harus angka/integer
        try:
            tahun = int(tahun)
            if tahun < 1900 or tahun > 2100:
                raise ValueError("Tahun tidak valid")
        except ValueError:
            self.view.tampilkan_pesan(
                "Peringatan",
                "Tahun harus berupa angka/integer yang valid!",
                error=True
            )
            return

        # Update di model
        hasil, err = self.model.update_mhs(nim, nama, jurusan, tahun)

        if err:
            self.view.tampilkan_pesan(
                "Error",
                f"Gagal mengupdate mahasiswa: {err}",
                error=True
            )
        else:
            self.view.tampilkan_pesan("Sukses", "Data berhasil diupdate!")
            self.load_data_tabel()
            self.nim_terpilih = None
            self.view.bersihkan_form()

    def hapus_mhs(self):
        """Handler untuk menghapus mahasiswa"""
        if not self.nim_terpilih:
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
            "Apakah Anda yakin ingin menghapus data mahasiswa ini?"
        )

        if konfirmasi:
            hasil, err = self.model.hapus_mhs(self.nim_terpilih)

            if not err:
                self.view.tampilkan_pesan("Sukses", "Data berhasil dihapus!")
                self.load_data_tabel()
                self.view.bersihkan_form()
                self.nim_terpilih = None
            else:
                self.view.tampilkan_pesan(
                    "Error",
                    f"Gagal menghapus data: {err}",
                    error=True
                )

    def bersihkan_form(self):
        """Handler untuk membersihkan form"""
        self.nim_terpilih = None
        self.view.bersihkan_form()

# Main program
if __name__ == "__main__":
    window = tk.Tk()
    app = SiakadController(window)
    window.mainloop()