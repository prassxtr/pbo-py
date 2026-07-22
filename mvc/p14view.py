import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

class bukuTamuView:
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller
        self.root.title("Buku Tamu Perusahaan (CRUD)")
        self.root.geometry("550x550")
        
        self.root.config(pady=20, padx=20)

        # Baris 1: Nama Tamu
        self.label_nama = tk.Label(self.root, text="Nama Tamu:").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.entry_nama = tk.Entry(self.root, width=40)
        self.entry_nama.grid(row=1, column=1, pady=5)

        # Baris 2: Instansi/Asal
        self.label_asal = tk.Label(self.root, text="Instansi/Asal:").grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.entry_asal = tk.Entry(self.root, width=40)
        self.entry_asal.grid(row=2, column=1, pady=5)

        # Tombol Operasi
        frame_btn = tk.Frame(self.root)
        frame_btn.grid(row=3, column=0, columnspan=2, pady=15)
        
        tk.Button(frame_btn, text="Simpan Baru", bg="blue", fg="white", command=self.controller.tambah_tamu).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Update Data", bg="orange", fg="white", command=self.controller.update_tamu).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Hapus Data", bg="red", fg="white", command=self.controller.hapus_tamu).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Bersihkan Form", command=self.controller.bersihkan_form).pack(side=tk.LEFT, padx=5)

        kolom = ("id", "nama", "asal")
        self.table = ttk.Treeview(self.root, columns=kolom, show="headings")
        self.table.heading("id", text="ID")
        self.table.heading("nama", text="Nama Tamu")
        self.table.heading("asal", text="Instansi/Asal")

        # Mengatur lebar kolom agar lebih rapi
        self.table.column("id", width=40)
        self.table.column("nama", width=220)
        self.table.column("asal", width=220)

        self.table.grid(row=4, column=0, columnspan=2, pady=10, padx=10)
        
        # Binding event ketika baris tabel dipilih
        self.table.bind("<<TreeviewSelect>>", self.controller.pilih_data_tabel)
        
        # Load data dari database
        # self.load_data()

    def get_input(self):
        return self.entry_nama.get(), self.entry_asal.get().strip()
    def isi_form(self,id_tamu, nama, asal):
        self.bersihkan_form()
        self.entry_nama.insert(0, nama)
        self.entry_asal.insert(0, asal)
        self.entry_asal.insert(0, id_tamu)
    def bersihkan_form(self):
        self.entry_nama.delete(0, tk.END)
        self.entry_asal.delete(0, tk.END)
    def tampilkan_pesan(self, judul, isi, error=False):
        if error:
            messagebox.showerror(judul, isi)
        else:
            messagebox.showinfo(judul, isi)