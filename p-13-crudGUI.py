import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

class AplikasiBukuTamu:
    def __init__(self, root):
        # 1. Konfigurasi Window Utama
        self.root = root
        self.root.title("Buku Tamu Perusahaan (CRUD)")
        self.root.geometry("550x550") 
        
        # 2. Inisialisasi Database
        self.siapkan_database()
        
        # 3. Desain Antarmuka
        self.label_judul = tk.Label(self.root, text="Form Tambah Tamu", font=("Arial", 14, "bold"))
        self.label_judul.grid(row=0, column=0, columnspan=2, pady=(10, 20))

        # Baris 1: Nama Tamu
        self.label_nama = tk.Label(self.root, text="Nama Tamu:")
        self.label_nama.grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.entry_nama = tk.Entry(self.root, width=40)
        self.entry_nama.grid(row=1, column=1, pady=5)

        # Baris 2: Instansi/Asal
        self.label_asal = tk.Label(self.root, text="Instansi/Asal:")
        self.label_asal.grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.entry_asal = tk.Entry(self.root, width=40)
        self.entry_asal.grid(row=2, column=1, pady=5)

        # Variabel Penyimpan ID untuk keperluan edit dan hapus
        self.id_terpilih = None

        # Tombol Operasi
        frame_btn = tk.Frame(self.root)
        frame_btn.grid(row=3, column=0, columnspan=2, pady=15)
        
        tk.Button(frame_btn, text="Simpan Baru", bg="blue", fg="white", command=self.simpan_data).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Update Data", bg="orange", fg="white", command=self.update_data).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Hapus Data", bg="red", fg="white", command=self.hapus_data).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Bersihkan Form", command=self.bersihkan_form).pack(side=tk.LEFT, padx=5)

        # Tabel data (Treeview)
        kolom = ("id", "nama", "asal")
        self.table = ttk.Treeview(self.root, columns=kolom, show="headings")
        self.table.heading("id", text="ID")
        self.table.heading("nama", text="Nama Tamu")
        self.table.heading("asal", text="Instansi/Asal")

        # Mengatur lebar kolom agar lebih rapi
        self.table.column("id", width=40, anchor="center")
        self.table.column("nama", width=220)
        self.table.column("asal", width=220)

        self.table.grid(row=4, column=0, columnspan=2, pady=10, padx=10)
        
        # Binding event ketika baris tabel dipilih
        self.table.bind("<<TreeviewSelect>>", self.on_tree_select)
        
        # Load data dari database
        self.load_data()

    # ==========================================
    # LOGIKA DATABASE
    # ==========================================
    def eksekusi_query(self, query, parameter=()):
        try:
            conn = sqlite3.connect("buku_tamu.db")
            cursor = conn.cursor()
            cursor.execute(query, parameter)
            conn.commit()
            
            # Jika query adalah SELECT, kembalikan hasilnya
            if "SELECT" in query.upper():
                return cursor.fetchall()
            return None
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))
            return None
        finally:
            conn.close()

    def siapkan_database(self):
        query = """
        CREATE TABLE IF NOT EXISTS tamu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            asal TEXT NOT NULL
        )
        """
        self.eksekusi_query(query)

    # ==========================================
    # LOGIKA CRUD & EVENT
    # ==========================================
    def load_data(self):
        # Hapus semua data lama di tabel
        for row in self.table.get_children():
            self.table.delete(row)
        
        # Ambil data baru dari database
        hasil = self.eksekusi_query("SELECT * FROM tamu")
        if hasil:
            for row in hasil:
                self.table.insert("", tk.END, values=row)

    def bersihkan_form(self):
        self.entry_nama.delete(0, tk.END)
        self.entry_asal.delete(0, tk.END)
        self.id_terpilih = None
        # Hapus seleksi di tabel
        if self.table.selection():
            self.table.selection_remove(self.table.selection())

    def simpan_data(self):
        nama = self.entry_nama.get().strip()
        asal = self.entry_asal.get().strip()
        
        if not nama or not asal:
            messagebox.showwarning("Peringatan", "Nama dan Asal tidak boleh kosong!")
            return
        self.eksekusi_query("INSERT INTO tamu (nama, asal) VALUES (?, ?)", (nama, asal))
        messagebox.showinfo("Sukses", "Data berhasil disimpan!")
        self.load_data()
        self.bersihkan_form()

    def hapus_data(self):
        if not self.id_terpilih: 
            messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus di tabel!")
            return
            
        konfirmasi = messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus data ini?")
        if konfirmasi:
            query = "DELETE FROM tamu WHERE id=?"
            self.eksekusi_query(query, (self.id_terpilih,))
            self.load_data()
            self.bersihkan_form()
            messagebox.showinfo("Sukses", "Data berhasil dihapus!")

    def update_data(self):
        if not self.id_terpilih:
            messagebox.showwarning("Peringatan", "Pilih data yang akan diupdate di tabel!")
            return
            
        nama = self.entry_nama.get().strip()
        asal = self.entry_asal.get().strip()
        
        if not nama or not asal:
            messagebox.showwarning("Peringatan", "Nama dan Asal tidak boleh kosong!")
            return
            
        query = "UPDATE tamu SET nama=?, asal=? WHERE id=?"
        self.eksekusi_query(query, (nama, asal, self.id_terpilih))
        self.load_data()
        self.bersihkan_form()
        messagebox.showinfo("Sukses", "Data berhasil diupdate!")

    def on_tree_select(self, event):
        selected_item = self.table.selection()
        if selected_item:
            item = self.table.item(selected_item)
            values = item['values']
            self.id_terpilih = values[0]
            
            # Isi form dengan data yang dipilih
            self.entry_nama.delete(0, tk.END)
            self.entry_nama.insert(0, values[1])
            self.entry_asal.delete(0, tk.END)
            self.entry_asal.insert(0, values[2])

# ==========================================
# EKSEKUSI APLIKASI
# ==========================================
if __name__ == "__main__":
    window = tk.Tk()
    app = AplikasiBukuTamu(window) 
    window.mainloop()