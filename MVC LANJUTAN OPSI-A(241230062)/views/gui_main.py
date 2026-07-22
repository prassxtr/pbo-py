import tkinter as tk
from tkinter import ttk, messagebox

class SiakadView:
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller
        self.root.title("Sistem Informasi Akademik (SIAKAD)")
        self.root.geometry("650x500")
        self.root.config(pady=20, padx=20)

        # Baris 1: NIM
        self.label_nim = tk.Label(self.root, text="NIM:")
        self.label_nim.grid(row=0, column=0, sticky="w", padx=10, pady=5)
        self.entry_nim = tk.Entry(self.root, width=40)
        self.entry_nim.grid(row=0, column=1, pady=5)

        # Baris 2: Nama
        self.label_nama = tk.Label(self.root, text="Nama:")
        self.label_nama.grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.entry_nama = tk.Entry(self.root, width=40)
        self.entry_nama.grid(row=1, column=1, pady=5)

        # Baris 3: Prodi/Jurusan
        self.label_prodi = tk.Label(self.root, text="Prodi/Jurusan:")
        self.label_prodi.grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.entry_prodi = tk.Entry(self.root, width=40)
        self.entry_prodi.grid(row=2, column=1, pady=5)

        # Baris 4: Tahun
        self.label_tahun = tk.Label(self.root, text="Tahun:")
        self.label_tahun.grid(row=3, column=0, sticky="w", padx=10, pady=5)
        self.entry_tahun = tk.Entry(self.root, width=40)
        self.entry_tahun.grid(row=3, column=1, pady=5)

        # Tombol Operasi
        frame_btn = tk.Frame(self.root)
        frame_btn.grid(row=4, column=0, columnspan=2, pady=15)

        tk.Button(frame_btn, text="Simpan Baru", bg="blue", fg="white",
                  command=self.controller.tambah_mhs).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Update Data", bg="orange", fg="white",
                  command=self.controller.update_mhs).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Hapus Data", bg="red", fg="white",
                  command=self.controller.hapus_mhs).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Bersihkan Form",
                  command=self.controller.bersihkan_form).pack(side=tk.LEFT, padx=5)

        # Tabel Treeview
        kolom = ("nim", "nama", "jurusan", "tahun")
        self.table = ttk.Treeview(self.root, columns=kolom, show="headings")

        self.table.heading("nim", text="NIM")
        self.table.heading("nama", text="Nama")
        self.table.heading("jurusan", text="Prodi/Jurusan")
        self.table.heading("tahun", text="Tahun")

        # Mengatur lebar kolom
        self.table.column("nim", width=120)
        self.table.column("nama", width=200)
        self.table.column("jurusan", width=180)
        self.table.column("tahun", width=80)

        self.table.grid(row=5, column=0, columnspan=2, pady=10, padx=10)

        # Binding event ketika baris tabel dipilih
        self.table.bind("<<TreeviewSelect>>", self.controller.pilih_data_tabel)

    def get_input(self):
        """Mengambil input dari form"""
        return (
            self.entry_nim.get().strip(),
            self.entry_nama.get().strip(),
            self.entry_prodi.get().strip(),
            self.entry_tahun.get().strip()
        )

    def isi_form(self, nim, nama, jurusan, tahun):
        """Mengisi form dengan data"""
        self.bersihkan_form()
        self.entry_nim.insert(0, nim)
        self.entry_nama.insert(0, nama)
        self.entry_prodi.insert(0, jurusan)
        self.entry_tahun.insert(0, str(tahun))

    def bersihkan_form(self):
        """Membersihkan semua field di form"""
        self.entry_nim.delete(0, tk.END)
        self.entry_nama.delete(0, tk.END)
        self.entry_prodi.delete(0, tk.END)
        self.entry_tahun.delete(0, tk.END)

    def tampilkan_pesan(self, judul, isi, error=False):
        """Menampilkan pesan messagebox"""
        if error:
            messagebox.showerror(judul, isi)
        else:
            messagebox.showinfo(judul, isi)