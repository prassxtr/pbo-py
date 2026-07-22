# view.py - Lapisan Antarmuka (View)
# Berisi: BaseFrame, DashboardFrame, MahasiswaFrame, MataKuliahFrame, KRSFrame
# Menerapkan Inheritance (semua frame turunan BaseFrame)

import tkinter as tk
from tkinter import ttk, messagebox


class BaseFrame(tk.Frame):
    """Kelas dasar untuk semua halaman. Menerapkan Inheritance."""
    
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#f0f4f8")
    
    def buat_judul(self, teks):
        """Membuat header judul halaman (DRY principle)."""
        lbl = tk.Label(self, text=teks, font=("Segoe UI", 16, "bold"),
                       bg="#2c3e50", fg="white", pady=10)
        lbl.pack(fill=tk.X, padx=10, pady=(10, 5))
        return lbl


class DashboardFrame(BaseFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.buat_judul("📊 Dashboard SIAKAD Mini")
        
        self.frame_info = tk.Frame(self, bg="#f0f4f8")
        self.frame_info.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.lbl_stats = tk.Label(self.frame_info, text="", 
                                   font=("Segoe UI", 12), bg="#f0f4f8",
                                   justify=tk.LEFT)
        self.lbl_stats.pack(anchor="w", pady=20)
    
    def perbarui_statistik(self, jml_mhs, jml_mk, jml_krs):
        teks = (f"👥 Total Mahasiswa      : {jml_mhs}\n"
                f"📚 Total Mata Kuliah   : {jml_mk}\n"
                f"📝 Total Entri KRS     : {jml_krs}\n\n"
                f"Selamat datang di Sistem Informasi Akademik Mini.\n"
                f"Gunakan menu 'Navigasi' di atas untuk berpindah halaman.")
        self.lbl_stats.config(text=teks)


class MahasiswaFrame(BaseFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.buat_judul("👥 Data Mahasiswa")
        self.__editing_nim = None  # Encapsulation: state editing
        
        # === FORM INPUT ===
        frm_form = tk.LabelFrame(self, text="Form Input Mahasiswa", 
                                  padx=10, pady=10, font=("Segoe UI", 10))
        frm_form.pack(fill=tk.X, padx=20, pady=10)
        
        fields = [("NIM:", "ent_nim"), ("Nama:", "ent_nama"),
                  ("Jurusan:", "ent_jurusan"), ("Angkatan:", "ent_angkatan")]
        self.entries = {}
        for i, (label, key) in enumerate(fields):
            tk.Label(frm_form, text=label, width=10, anchor="w").grid(
                row=i, column=0, padx=5, pady=5, sticky="w")
            ent = tk.Entry(frm_form, width=35)
            ent.grid(row=i, column=1, padx=5, pady=5)
            self.entries[key] = ent
        
        # === TOMBOL AKSI (Polymorphism: setiap tombol memanggil method berbeda) ===
        frm_btn = tk.Frame(frm_form)
        frm_btn.grid(row=4, column=0, columnspan=2, pady=10)
        
        tk.Button(frm_btn, text="💾 Simpan", width=12, bg="#27ae60", fg="white",
                  command=self._aksi_simpan).pack(side=tk.LEFT, padx=5)
        tk.Button(frm_btn, text="✏️ Update", width=12, bg="#2980b9", fg="white",
                  command=self._aksi_update).pack(side=tk.LEFT, padx=5)
        tk.Button(frm_btn, text="🗑️ Hapus", width=12, bg="#c0392b", fg="white",
                  command=self._aksi_hapus).pack(side=tk.LEFT, padx=5)
        tk.Button(frm_btn, text="🔄 Reset", width=12, bg="#7f8c8d", fg="white",
                  command=self._aksi_reset).pack(side=tk.LEFT, padx=5)
        
        # === TABEL DATA ===
        self.tree = ttk.Treeview(self, columns=("nim", "nama", "jurusan", "angkatan"),
                                  show="headings", height=10)
        for col, w in [("nim", 100), ("nama", 200), ("jurusan", 150), ("angkatan", 80)]:
            self.tree.heading(col, text=col.title())
            self.tree.column(col, width=w, anchor="w")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self._on_select)
    
    def _aksi_simpan(self):
        data = {k: v.get() for k, v in self.entries.items()}
        self.controller.simpan_mahasiswa(**data)
        self._aksi_reset()
    
    def _aksi_update(self):
        if not self.__editing_nim:
            messagebox.showwarning("Peringatan", "Pilih data di tabel terlebih dahulu!")
            return
        data = {k: v.get() for k, v in self.entries.items()}
        self.controller.perbarui_mahasiswa(self.__editing_nim, **data)
        self._aksi_reset()
    
    def _aksi_hapus(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
            return
        nim = self.tree.item(selected[0])["values"][0]
        if messagebox.askyesno("Konfirmasi", f"Hapus mahasiswa NIM {nim}?"):
            self.controller.hapus_mahasiswa(nim)
    
    def _aksi_reset(self):
        for ent in self.entries.values():
            ent.delete(0, tk.END)
        self.__editing_nim = None
        self.entries["ent_nim"].config(state="normal")
    
    def _on_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0])["values"]
        self.entries["ent_nim"].delete(0, tk.END)
        self.entries["ent_nim"].insert(0, values[0])
        self.entries["ent_nim"].config(state="disabled")  # Kunci Primary Key
        self.entries["ent_nama"].delete(0, tk.END)
        self.entries["ent_nama"].insert(0, values[1])
        self.entries["ent_jurusan"].delete(0, tk.END)
        self.entries["ent_jurusan"].insert(0, values[2])
        self.entries["ent_angkatan"].delete(0, tk.END)
        self.entries["ent_angkatan"].insert(0, values[3])
        self.__editing_nim = values[0]
    
    def muat_data(self, data):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for row in data:
            self.tree.insert("", tk.END, values=tuple(row))


class MataKuliahFrame(BaseFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.buat_judul("📚 Data Mata Kuliah")
        self.__editing_kode = None
        
        frm_form = tk.LabelFrame(self, text="Form Input Mata Kuliah",
                                  padx=10, pady=10, font=("Segoe UI", 10))
        frm_form.pack(fill=tk.X, padx=20, pady=10)
        
        fields = [("Kode MK:", "ent_kode"), ("Nama MK:", "ent_nama"),
                  ("SKS:", "ent_sks"), ("Semester:", "ent_semester")]
        self.entries = {}
        for i, (label, key) in enumerate(fields):
            tk.Label(frm_form, text=label, width=10, anchor="w").grid(
                row=i, column=0, padx=5, pady=5, sticky="w")
            ent = tk.Entry(frm_form, width=35)
            ent.grid(row=i, column=1, padx=5, pady=5)
            self.entries[key] = ent
        
        frm_btn = tk.Frame(frm_form)
        frm_btn.grid(row=4, column=0, columnspan=2, pady=10)
        
        tk.Button(frm_btn, text="💾 Simpan", width=12, bg="#27ae60", fg="white",
                  command=self._aksi_simpan).pack(side=tk.LEFT, padx=5)
        tk.Button(frm_btn, text="✏️ Update", width=12, bg="#2980b9", fg="white",
                  command=self._aksi_update).pack(side=tk.LEFT, padx=5)
        tk.Button(frm_btn, text="🗑️ Hapus", width=12, bg="#c0392b", fg="white",
                  command=self._aksi_hapus).pack(side=tk.LEFT, padx=5)
        tk.Button(frm_btn, text="🔄 Reset", width=12, bg="#7f8c8d", fg="white",
                  command=self._aksi_reset).pack(side=tk.LEFT, padx=5)
        
        self.tree = ttk.Treeview(self, columns=("kode_mk", "nama_mk", "sks", "semester"),
                                  show="headings", height=10)
        for col, w in [("kode_mk", 100), ("nama_mk", 250), ("sks", 80), ("semester", 100)]:
            self.tree.heading(col, text=col.title())
            self.tree.column(col, width=w, anchor="w")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self._on_select)
    
    def _aksi_simpan(self):
        data = {k: v.get() for k, v in self.entries.items()}
        self.controller.simpan_mata_kuliah(**data)
        self._aksi_reset()
    
    def _aksi_update(self):
        if not self.__editing_kode:
            messagebox.showwarning("Peringatan", "Pilih data di tabel terlebih dahulu!")
            return
        data = {k: v.get() for k, v in self.entries.items()}
        self.controller.perbarui_mata_kuliah(self.__editing_kode, **data)
        self._aksi_reset()
    
    def _aksi_hapus(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
            return
        kode = self.tree.item(selected[0])["values"][0]
        if messagebox.askyesno("Konfirmasi", f"Hapus Mata Kuliah {kode}?"):
            self.controller.hapus_mata_kuliah(kode)
    
    def _aksi_reset(self):
        for ent in self.entries.values():
            ent.delete(0, tk.END)
        self.__editing_kode = None
        self.entries["ent_kode"].config(state="normal")
    
    def _on_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0])["values"]
        self.entries["ent_kode"].delete(0, tk.END)
        self.entries["ent_kode"].insert(0, values[0])
        self.entries["ent_kode"].config(state="disabled")
        self.entries["ent_nama"].delete(0, tk.END)
        self.entries["ent_nama"].insert(0, values[1])
        self.entries["ent_sks"].delete(0, tk.END)
        self.entries["ent_sks"].insert(0, values[2])
        self.entries["ent_semester"].delete(0, tk.END)
        self.entries["ent_semester"].insert(0, values[3])
        self.__editing_kode = values[0]
    
    def muat_data(self, data):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for row in data:
            self.tree.insert("", tk.END, values=tuple(row))


class KRSFrame(BaseFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.buat_judul("📝 Pengisian KRS / Transkrip Nilai")
        self.__editing_id = None
        
        frm_form = tk.LabelFrame(self, text="Form Input KRS",
                                  padx=10, pady=10, font=("Segoe UI", 10))
        frm_form.pack(fill=tk.X, padx=20, pady=10)
        
        # NIM - Combobox (diisi dari database)
        tk.Label(frm_form, text="NIM:", width=12, anchor="w").grid(
            row=0, column=0, padx=5, pady=5, sticky="w")
        self.cbo_nim = ttk.Combobox(frm_form, width=32, state="readonly")
        self.cbo_nim.grid(row=0, column=1, padx=5, pady=5)
        
        # Kode MK - Combobox
        tk.Label(frm_form, text="Mata Kuliah:", width=12, anchor="w").grid(
            row=1, column=0, padx=5, pady=5, sticky="w")
        self.cbo_mk = ttk.Combobox(frm_form, width=32, state="readonly")
        self.cbo_mk.grid(row=1, column=1, padx=5, pady=5)
        
        # Nilai & Tahun Ajaran
        tk.Label(frm_form, text="Nilai (0-100):", width=12, anchor="w").grid(
            row=2, column=0, padx=5, pady=5, sticky="w")
        self.ent_nilai = tk.Entry(frm_form, width=35)
        self.ent_nilai.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(frm_form, text="Tahun Ajaran:", width=12, anchor="w").grid(
            row=3, column=0, padx=5, pady=5, sticky="w")
        self.ent_ta = tk.Entry(frm_form, width=35)
        self.ent_ta.insert(0, "2025/2026")
        self.ent_ta.grid(row=3, column=1, padx=5, pady=5)
        
        frm_btn = tk.Frame(frm_form)
        frm_btn.grid(row=4, column=0, columnspan=2, pady=10)
        
        tk.Button(frm_btn, text="💾 Simpan", width=12, bg="#27ae60", fg="white",
                  command=self._aksi_simpan).pack(side=tk.LEFT, padx=5)
        tk.Button(frm_btn, text="✏️ Update", width=12, bg="#2980b9", fg="white",
                  command=self._aksi_update).pack(side=tk.LEFT, padx=5)
        tk.Button(frm_btn, text="🗑️ Hapus", width=12, bg="#c0392b", fg="white",
                  command=self._aksi_hapus).pack(side=tk.LEFT, padx=5)
        tk.Button(frm_btn, text="🔄 Reset", width=12, bg="#7f8c8d", fg="white",
                  command=self._aksi_reset).pack(side=tk.LEFT, padx=5)
        
        self.tree = ttk.Treeview(
            self, columns=("id", "nim", "nama", "kode_mk", "nama_mk", "nilai", "ta"),
            show="headings", height=10)
        cols = [("id", 40), ("nim", 90), ("nama", 150), ("kode_mk", 80),
                ("nama_mk", 180), ("nilai", 60), ("ta", 100)]
        for col, w in cols:
            self.tree.heading(col, text=col.upper())
            self.tree.column(col, width=w, anchor="w")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self._on_select)
    
    def isi_combobox(self, daftar_nim, daftar_mk):
        self.cbo_nim["values"] = daftar_nim
        self.cbo_mk["values"] = daftar_mk
    
    def _aksi_simpan(self):
        data = {
            "nim": self.cbo_nim.get().split(" - ")[0] if self.cbo_nim.get() else "",
            "kode_mk": self.cbo_mk.get().split(" - ")[0] if self.cbo_mk.get() else "",
            "nilai": self.ent_nilai.get(),
            "tahun_ajaran": self.ent_ta.get()
        }
        self.controller.simpan_krs(**data)
        self._aksi_reset()
    
    def _aksi_update(self):
        if not self.__editing_id:
            messagebox.showwarning("Peringatan", "Pilih data di tabel terlebih dahulu!")
            return
        data = {
            "nim": self.cbo_nim.get().split(" - ")[0] if self.cbo_nim.get() else "",
            "kode_mk": self.cbo_mk.get().split(" - ")[0] if self.cbo_mk.get() else "",
            "nilai": self.ent_nilai.get(),
            "tahun_ajaran": self.ent_ta.get()
        }
        self.controller.perbarui_krs(self.__editing_id, **data)
        self._aksi_reset()
    
    def _aksi_hapus(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
            return
        id_krs = self.tree.item(selected[0])["values"][0]
        if messagebox.askyesno("Konfirmasi", "Hapus entri KRS ini?"):
            self.controller.hapus_krs(id_krs)
    
    def _aksi_reset(self):
        self.cbo_nim.set("")
        self.cbo_mk.set("")
        self.ent_nilai.delete(0, tk.END)
        self.ent_ta.delete(0, tk.END)
        self.ent_ta.insert(0, "2025/2026")
        self.__editing_id = None
    
    def _on_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0])["values"]
        self.__editing_id = values[0]
        # Cari index combobox yang cocok
        nim_target = f"{values[1]} - {values[2]}"
        mk_target = f"{values[3]} - {values[4]}"
        self.cbo_nim.set(nim_target)
        self.cbo_mk.set(mk_target)
        self.ent_nilai.delete(0, tk.END)
        self.ent_nilai.insert(0, values[5])
        self.ent_ta.delete(0, tk.END)
        self.ent_ta.insert(0, values[6])
    
    def muat_data(self, data):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for row in data:
            self.tree.insert("", tk.END, values=tuple(row))