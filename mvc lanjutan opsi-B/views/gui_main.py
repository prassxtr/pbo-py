import tkinter as tk
from tkinter import ttk, messagebox

class InventarisView:
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller
        self.root.title("Sistem Inventaris Gudang (CRUD)")
        self.root.geometry("650x500")
        self.root.config(pady=20, padx=20)
        
        # Baris 1: Kode Barang
        self.label_kode = tk.Label(self.root, text="Kode Barang:")
        self.label_kode.grid(row=0, column=0, sticky="w", padx=10, pady=5)
        self.entry_kode = tk.Entry(self.root, width=40)
        self.entry_kode.grid(row=0, column=1, pady=5)
        
        # Baris 2: Nama Barang
        self.label_nama = tk.Label(self.root, text="Nama Barang:")
        self.label_nama.grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.entry_nama = tk.Entry(self.root, width=40)
        self.entry_nama.grid(row=1, column=1, pady=5)
        
        # Baris 3: Kategori
        self.label_kategori = tk.Label(self.root, text="Kategori:")
        self.label_kategori.grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.entry_kategori = tk.Entry(self.root, width=40)
        self.entry_kategori.grid(row=2, column=1, pady=5)
        
        # Baris 4: Harga
        self.label_harga = tk.Label(self.root, text="Harga:")
        self.label_harga.grid(row=3, column=0, sticky="w", padx=10, pady=5)
        self.entry_harga = tk.Entry(self.root, width=40)
        self.entry_harga.grid(row=3, column=1, pady=5)
        
        # Tombol Operasi
        frame_btn = tk.Frame(self.root)
        frame_btn.grid(row=4, column=0, columnspan=2, pady=15)
        
        tk.Button(frame_btn, text="Simpan Baru", bg="blue", fg="white", 
                 command=self.controller.tambah_barang).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Update Data", bg="orange", fg="white", 
                 command=self.controller.update_barang).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Hapus Data", bg="red", fg="white", 
                 command=self.controller.hapus_barang).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Bersihkan Form", 
                 command=self.controller.bersihkan_form).pack(side=tk.LEFT, padx=5)
        
        # Tabel Treeview
        kolom = ("kode_barang", "nama_barang", "kategori", "harga")
        self.table = ttk.Treeview(self.root, columns=kolom, show="headings")
        
        self.table.heading("kode_barang", text="Kode Barang")
        self.table.heading("nama_barang", text="Nama Barang")
        self.table.heading("kategori", text="Kategori")
        self.table.heading("harga", text="Harga")
        
        # Mengatur lebar kolom
        self.table.column("kode_barang", width=100)
        self.table.column("nama_barang", width=200)
        self.table.column("kategori", width=150)
        self.table.column("harga", width=150)
        
        self.table.grid(row=5, column=0, columnspan=2, pady=10, padx=10)
        
        # Binding event ketika baris tabel dipilih
        self.table.bind("<<TreeviewSelect>>", self.controller.pilih_data_tabel)
    
    def get_input(self):
        """Mengambil input dari form"""
        return (
            self.entry_kode.get().strip(),
            self.entry_nama.get().strip(),
            self.entry_kategori.get().strip(),
            self.entry_harga.get().strip()
        )
    
    def isi_form(self, kode_barang, nama_barang, kategori, harga):
        """Mengisi form dengan data"""
        self.bersihkan_form()
        self.entry_kode.insert(0, kode_barang)
        self.entry_nama.insert(0, nama_barang)
        self.entry_kategori.insert(0, kategori)
        self.entry_harga.insert(0, str(harga))
    
    def bersihkan_form(self):
        """Membersihkan semua field di form"""
        self.entry_kode.delete(0, tk.END)
        self.entry_nama.delete(0, tk.END)
        self.entry_kategori.delete(0, tk.END)
        self.entry_harga.delete(0, tk.END)
    
    def tampilkan_pesan(self, judul, isi, error=False):
        """Menampilkan pesan messagebox"""
        if error:
            messagebox.showerror(judul, isi)
        else:
            messagebox.showinfo(judul, isi)