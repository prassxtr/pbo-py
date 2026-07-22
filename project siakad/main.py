# main.py - Lapisan Controller / App
# Mengatur routing, Frame Switching, Menu Bar, dan jembatan Model <-> View

import tkinter as tk
from tkinter import messagebox

from model import DatabaseManager, MahasiswaModel, MataKuliahModel, KRSModel
from view import DashboardFrame, MahasiswaFrame, MataKuliahFrame, KRSFrame


class AppController(tk.Tk):
    """Controller utama aplikasi SIAKAD."""
    
    def __init__(self):
        super().__init__()
        self.title("SIAKAD Mini - Sistem Informasi Akademik")
        self.geometry("900x650")
        self.configure(bg="#ecf0f1")
        
        # Inisialisasi Model (Encapsulation: instance db privat)
        self.__db = DatabaseManager("siakad.db")
        self.__mhs_model = MahasiswaModel(self.__db)
        self.__mk_model = MataKuliahModel(self.__db)
        self.__krs_model = KRSModel(self.__db)
        
        self._buat_menu_bar()
        self._buat_frame_switching()
        self._tampilkan_halaman("dashboard")
        
        # Event saat window ditutup
        self.protocol("WM_DELETE_WINDOW", self._on_closing)
    
    # ============================================================
    # MENU BAR (Navigasi Multi-Halaman)
    # ============================================================
    def _buat_menu_bar(self):
        menubar = tk.Menu(self)
        
        menu_file = tk.Menu(menubar, tearoff=0)
        menu_file.add_command(label="🏠 Dashboard", 
                               command=lambda: self._tampilkan_halaman("dashboard"))
        menu_file.add_separator()
        menu_file.add_command(label="❌ Keluar", command=self._on_closing)
        menubar.add_cascade(label="File", menu=menu_file)
        
        menu_nav = tk.Menu(menubar, tearoff=0)
        menu_nav.add_command(label="👥 Mahasiswa",
                              command=lambda: self._tampilkan_halaman("mahasiswa"))
        menu_nav.add_command(label="📚 Mata Kuliah",
                              command=lambda: self._tampilkan_halaman("mata_kuliah"))
        menu_nav.add_command(label="📝 KRS / Transkrip",
                              command=lambda: self._tampilkan_halaman("krs"))
        menubar.add_cascade(label="Navigasi", menu=menu_nav)
        
        menu_bantuan = tk.Menu(menubar, tearoff=0)
        menu_bantuan.add_command(label="ℹ️ Tentang", command=self._tentang)
        menubar.add_cascade(label="Bantuan", menu=menu_bantuan)
        
        self.config(menu=menubar)
    
    # ============================================================
    # FRAME SWITCHING (Single Page Application Desktop)
    # ============================================================
    def _buat_frame_switching(self):
        """Menumpuk semua frame di koordinat yang sama."""
        container = tk.Frame(self, bg="#ecf0f1")
        container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)
        
        self.__frames = {}
        for NamaFrame, nama in [
            (DashboardFrame, "dashboard"),
            (MahasiswaFrame, "mahasiswa"),
            (MataKuliahFrame, "mata_kuliah"),
            (KRSFrame, "krs")
        ]:
            frame = NamaFrame(container, self)
            self.__frames[nama] = frame
            frame.grid(row=0, column=0, sticky="nsew")
    
    def _tampilkan_halaman(self, nama_halaman):
        """Menampilkan halaman dengan tkraise() - Polymorphism routing."""
        frame = self.__frames[nama_halaman]
        frame.tkraise()
        
        # Refresh data setiap kali halaman ditampilkan
        if nama_halaman == "dashboard":
            self._refresh_dashboard()
        elif nama_halaman == "mahasiswa":
            self._refresh_mahasiswa()
        elif nama_halaman == "mata_kuliah":
            self._refresh_mata_kuliah()
        elif nama_halaman == "krs":
            self._refresh_krs()
    
    # ============================================================
    # CRUD MAHASISWA (Bridge Model <-> View)
    # ============================================================
    def simpan_mahasiswa(self, nim, nama, jurusan, angkatan):
        try:
            self.__mhs_model.tambah(nim, nama, jurusan, angkatan)
            messagebox.showinfo("Sukses", "Data mahasiswa berhasil disimpan!")
            self._refresh_mahasiswa()
        except Exception as e:
            messagebox.showerror("Gagal", str(e))
    
    def perbarui_mahasiswa(self, nim_lama, nim, nama, jurusan, angkatan):
        try:
            self.__mhs_model.perbarui(nim_lama, nim, nama, jurusan, angkatan)
            messagebox.showinfo("Sukses", "Data mahasiswa berhasil diperbarui!")
            self._refresh_mahasiswa()
        except Exception as e:
            messagebox.showerror("Gagal", str(e))
    
    def hapus_mahasiswa(self, nim):
        try:
            self.__mhs_model.hapus(nim)
            messagebox.showinfo("Sukses", "Data mahasiswa berhasil dihapus!")
            self._refresh_mahasiswa()
        except Exception as e:
            messagebox.showerror("Gagal", str(e))
    
    def _refresh_mahasiswa(self):
        data = self.__mhs_model.ambil_semua()
        self.__frames["mahasiswa"].muat_data(data)
    
    # ============================================================
    # CRUD MATA KULIAH
    # ============================================================
    def simpan_mata_kuliah(self, kode_mk, nama_mk, sks, semester):
        try:
            self.__mk_model.tambah(kode_mk, nama_mk, sks, semester)
            messagebox.showinfo("Sukses", "Mata kuliah berhasil disimpan!")
            self._refresh_mata_kuliah()
        except Exception as e:
            messagebox.showerror("Gagal", str(e))
    
    def perbarui_mata_kuliah(self, kode_lama, kode_mk, nama_mk, sks, semester):
        try:
            self.__mk_model.perbarui(kode_lama, kode_mk, nama_mk, sks, semester)
            messagebox.showinfo("Sukses", "Mata kuliah berhasil diperbarui!")
            self._refresh_mata_kuliah()
        except Exception as e:
            messagebox.showerror("Gagal", str(e))
    
    def hapus_mata_kuliah(self, kode_mk):
        try:
            self.__mk_model.hapus(kode_mk)
            messagebox.showinfo("Sukses", "Mata kuliah berhasil dihapus!")
            self._refresh_mata_kuliah()
        except Exception as e:
            messagebox.showerror("Gagal", str(e))
    
    def _refresh_mata_kuliah(self):
        data = self.__mk_model.ambil_semua()
        self.__frames["mata_kuliah"].muat_data(data)
    
    # ============================================================
    # CRUD KRS
    # ============================================================
    def simpan_krs(self, nim, kode_mk, nilai, tahun_ajaran):
        try:
            self.__krs_model.tambah(nim, kode_mk, nilai, tahun_ajaran)
            messagebox.showinfo("Sukses", "Entri KRS berhasil disimpan!")
            self._refresh_krs()
        except Exception as e:
            messagebox.showerror("Gagal", str(e))
    
    def perbarui_krs(self, id_krs, nim, kode_mk, nilai, tahun_ajaran):
        try:
            self.__krs_model.perbarui(id_krs, nim, kode_mk, nilai, tahun_ajaran)
            messagebox.showinfo("Sukses", "Entri KRS berhasil diperbarui!")
            self._refresh_krs()
        except Exception as e:
            messagebox.showerror("Gagal", str(e))
    
    def hapus_krs(self, id_krs):
        try:
            self.__krs_model.hapus(id_krs)
            messagebox.showinfo("Sukses", "Entri KRS berhasil dihapus!")
            self._refresh_krs()
        except Exception as e:
            messagebox.showerror("Gagal", str(e))
    
    def _refresh_krs(self):
        # Isi combobox dari data mahasiswa & mata kuliah
        mhs = self.__mhs_model.ambil_semua()
        mk = self.__mk_model.ambil_semua()
        daftar_nim = [f"{r['nim']} - {r['nama']}" for r in mhs]
        daftar_mk = [f"{r['kode_mk']} - {r['nama_mk']}" for r in mk]
        self.__frames["krs"].isi_combobox(daftar_nim, daftar_mk)
        
        data = self.__krs_model.ambil_semua()
        self.__frames["krs"].muat_data(data)
    
    # ============================================================
    # DASHBOARD & LAINNYA
    # ============================================================
    def _refresh_dashboard(self):
        jml_mhs = len(self.__mhs_model.ambil_semua())
        jml_mk = len(self.__mk_model.ambil_semua())
        jml_krs = len(self.__krs_model.ambil_semua())
        self.__frames["dashboard"].perbarui_statistik(jml_mhs, jml_mk, jml_krs)
    
    def _tentang(self):
        messagebox.showinfo(
            "Tentang Aplikasi",
            "SIAKAD Mini v1.0\n\n"
            "Sistem Informasi Akademik Mini\n"
            "Dibangun dengan Python + Tkinter + SQLite\n"
            "Arsitektur: Strict MVC + OOP\n\n"
            "© 2026 - Proyek Akhir PBO"
        )
    
    def _on_closing(self):
        if messagebox.askyesno("Konfirmasi Keluar", "Yakin ingin menutup aplikasi?"):
            self.__db.close()
            self.destroy()


# ============================================================
# ENTRY POINT
# ============================================================
if __name__ == "__main__":
    app = AppController()
    app.mainloop()