import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

class AplikasiInventaris:
    def __init__(self, root):
        # 1. Konfigurasi Window Utama
        self.root = root
        self.root.title("Sistem Inventaris Toko (Gudang)")
        self.root.geometry("700x600")
        self.root.config(padx=20, pady=20)
        
        # 2. Inisialisasi Database
        self.siapkan_database()
        
        # 3. Desain Antarmuka - KOtak Pencarian (WAJIB SEMUA SISWA)
        frame_cari = tk.Frame(root)
        frame_cari.grid(row=0, column=0, columnspan=4, pady=10, sticky="ew")
        
        tk.Label(frame_cari, text="Kotak Pencarian:").pack(side=tk.LEFT, padx=5)
        self.ent_cari = tk.Entry(frame_cari, width=40)
        self.ent_cari.pack(side=tk.LEFT, padx=5)
        self.ent_cari.bind("<KeyRelease>", self.cari_otomatis)  # Event KeyRelease
        
        tk.Button(frame_cari, text="Cari Data", bg="green", fg="white", 
                  command=self.cari_data).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_cari, text="Tampilkan Semua", command=self.load_data).pack(side=tk.LEFT, padx=5)
        
        # 4. Form Input
        tk.Label(root, text="Kode Produk:").grid(row=1, column=0, sticky="w", pady=5)
        self.ent_kode = tk.Entry(root, width=30)
        self.ent_kode.grid(row=1, column=1, pady=5, sticky="w")
        
        tk.Label(root, text="Nama Produk:").grid(row=2, column=0, sticky="w", pady=5)
        self.ent_nama = tk.Entry(root, width=30)
        self.ent_nama.grid(row=2, column=1, pady=5, sticky="w")
        
        tk.Label(root, text="Kategori:").grid(row=3, column=0, sticky="w", pady=5)
        self.ent_kategori = tk.Entry(root, width=30)
        self.ent_kategori.grid(row=3, column=1, pady=5, sticky="w")
        
        tk.Label(root, text="Harga:").grid(row=4, column=0, sticky="w", pady=5)
        self.ent_harga = tk.Entry(root, width=30)
        self.ent_harga.grid(row=4, column=1, pady=5, sticky="w")
        
        # Variabel penyimpan untuk edit
        self.kode_terpilih = None
        
        # 5. Tombol Operasi
        frame_btn = tk.Frame(root)
        frame_btn.grid(row=5, column=0, columnspan=4, pady=15)
        
        tk.Button(frame_btn, text="Simpan Produk", bg="blue", fg="white", 
                  command=self.simpan_data).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Update Data", bg="orange", 
                  command=self.edit_data).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Hapus Data", bg="red", fg="white", 
                  command=self.hapus_data).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Bersihkan Form", 
                  command=self.bersihkan_form).pack(side=tk.LEFT, padx=5)
        
        # 6. Tabel Data (Treeview) - 4 kolom
        kolom = ("kode_produk", "nama_produk", "kategori", "harga")
        self.tabel = ttk.Treeview(root, columns=kolom, show="headings")
        
        self.tabel.heading("kode_produk", text="Kode Produk")
        self.tabel.heading("nama_produk", text="Nama Produk")
        self.tabel.heading("kategori", text="Kategori")
        self.tabel.heading("harga", text="Harga")
        
        self.tabel.column("kode_produk", width=100)
        self.tabel.column("nama_produk", width=200)
        self.tabel.column("kategori", width=150)
        self.tabel.column("harga", width=150)
        
        self.tabel.grid(row=6, column=0, columnspan=4, pady=10, sticky="nsew")
        
        # Scrollbar untuk tabel
        scrollbar = ttk.Scrollbar(root, orient=tk.VERTICAL, command=self.tabel.yview)
        scrollbar.grid(row=6, column=4, sticky="ns")
        self.tabel.configure(yscroll=scrollbar.set)
        
        # Binding event klik pada tabel
        self.tabel.bind("<ButtonRelease-1>", self.pilih_data)
        
        # Load data awal
        self.load_data()
    
    def eksekusi_query(self, query, parameter=()):
        try:
            conn = sqlite3.connect("inventaris.db")
            cursor = conn.cursor()
            cursor.execute(query, parameter)
            conn.commit()
            return cursor.fetchall()
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"Terjadi kesalahan: {e}")
        finally:
            conn.close()
    
    def siapkan_database(self):
        query = """
            CREATE TABLE IF NOT EXISTS produk (
                kode_produk TEXT PRIMARY KEY,
                nama_produk TEXT NOT NULL,
                kategori TEXT NOT NULL,
                harga REAL NOT NULL
            )
        """
        self.eksekusi_query(query)
    
    def bersihkan_form(self):
        self.ent_kode.delete(0, tk.END)
        self.ent_nama.delete(0, tk.END)
        self.ent_kategori.delete(0, tk.END)
        self.ent_harga.delete(0, tk.END)
        self.kode_terpilih = None
    
    def load_data(self):
        """READ: Mengambil semua data dari DB"""
        for baris in self.tabel.get_children():
            self.tabel.delete(baris)
        
        hasil = self.eksekusi_query("SELECT * FROM produk")
        if hasil:
            for baris in hasil:
                self.tabel.insert("", tk.END, values=baris)
    
    def simpan_data(self):
        """CREATE: Menyimpan data baru"""
        kode = self.ent_kode.get().strip()
        nama = self.ent_nama.get().strip()
        kategori = self.ent_kategori.get().strip()
        harga_str = self.ent_harga.get().strip()
        
        if not kode or not nama or not kategori or not harga_str:
            messagebox.showwarning("Peringatan", "Semua data harus diisi!")
            return
        
        # Validasi harga tidak boleh ada huruf
        try:
            harga = float(harga_str)
            if harga < 0:
                messagebox.showerror("Error", "Harga tidak boleh negatif!")
                return
        except ValueError:
            messagebox.showerror("Error", "Harga tidak boleh berisi huruf!")
            return
        
        try:
            self.eksekusi_query(
                "INSERT INTO produk (kode_produk, nama_produk, kategori, harga) VALUES (?,?,?,?)",
                (kode, nama, kategori, harga)
            )
            messagebox.showinfo("Sukses", "Produk berhasil ditambahkan!")
            self.bersihkan_form()
            self.load_data()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Kode produk sudah ada!")
    
    def edit_data(self):
        """UPDATE: Mengubah data produk"""
        if not self.kode_terpilih:
            messagebox.showwarning("Peringatan", "Pilih data dari tabel terlebih dahulu!")
            return
        
        nama = self.ent_nama.get().strip()
        kategori = self.ent_kategori.get().strip()
        harga_str = self.ent_harga.get().strip()
        
        if not nama or not kategori or not harga_str:
            messagebox.showwarning("Peringatan", "Semua data harus diisi!")
            return
        
        # Validasi harga
        try:
            harga = float(harga_str)
            if harga < 0:
                messagebox.showerror("Error", "Harga tidak boleh negatif!")
                return
        except ValueError:
            messagebox.showerror("Error", "Harga tidak boleh berisi huruf!")
            return
        
        konfirmasi = messagebox.askyesno("Konfirmasi", "Yakin ingin update data ini?")
        if konfirmasi:
            self.eksekusi_query(
                "UPDATE produk SET nama_produk=?, kategori=?, harga=? WHERE kode_produk=?",
                (nama, kategori, harga, self.kode_terpilih)
            )
            messagebox.showinfo("Sukses", "Data berhasil diupdate!")
            self.bersihkan_form()
            self.load_data()
    
    def hapus_data(self):
        """DELETE: Menghapus data dengan konfirmasi"""
        if not self.kode_terpilih:
            messagebox.showwarning("Peringatan", "Pilih data dari tabel terlebih dahulu!")
            return
        
        konfirmasi = messagebox.askyesno("Konfirmasi Hapus", 
                                        "Yakin ingin menghapus produk ini?")
        if konfirmasi:
            self.eksekusi_query("DELETE FROM produk WHERE kode_produk=?", (self.kode_terpilih,))
            messagebox.showinfo("Sukses", "Data berhasil dihapus!")
            self.bersihkan_form()
            self.load_data()
    
    def pilih_data(self, event):
        item_terpilih = self.tabel.selection()
        if item_terpilih:
            baris = self.tabel.item(item_terpilih)["values"]
            self.bersihkan_form()
            self.kode_terpilih = baris[0]
            self.ent_kode.insert(0, baris[0])
            self.ent_nama.insert(0, baris[1])
            self.ent_kategori.insert(0, baris[2])
            self.ent_harga.insert(0, str(baris[3]))
    
    # FITUR PENCARIAN (WAJIB SEMUA SISWA)
    def cari_data(self):
        """Mencari data berdasarkan keyword"""
        keyword = self.ent_cari.get().strip()
        
        if not keyword:
            messagebox.showwarning("Peringatan", "Masukkan kata kunci pencarian!")
            return
        
        # Hapus isi tabel
        for baris in self.tabel.get_children():
            self.tabel.delete(baris)
        
        # Query pencarian dengan LIKE
        query = "SELECT * FROM produk WHERE nama_produk LIKE ?"
        hasil = self.eksekusi_query(query, (f"%{keyword}%",))
        
        if hasil:
            for baris in hasil:
                self.tabel.insert("", tk.END, values=baris)
        else:
            messagebox.showinfo("Info", "Data tidak ditemukan!")
            self.load_data()  # Tampilkan semua jika tidak ada hasil
    
    def cari_otomatis(self, event):
        """Pencarian otomatis saat mengetik (KeyRelease event)"""
        keyword = self.ent_cari.get().strip()
        
        # Hapus isi tabel
        for baris in self.tabel.get_children():
            self.tabel.delete(baris)
        
        if keyword:
            query = "SELECT * FROM produk WHERE nama_produk LIKE ?"
            hasil = self.eksekusi_query(query, (f"%{keyword}%",))
            
            if hasil:
                for baris in hasil:
                    self.tabel.insert("", tk.END, values=baris)
        else:
            # Jika kosong, tampilkan semua data
            self.load_data()

# Eksekusi Aplikasi
if __name__ == "__main__":
    window = tk.Tk()
    app = AplikasiInventaris(window)
    window.mainloop()