class Mahasiswa:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim

class mataKuliah:
    def __init__(self, nama_mk,kode_mk,sks):
        self.kode_mk = kode_mk
        self.nama_mk = nama_mk
        self.sks = sks

class KRS:
    def __init__(self, mahasiswa):
        self.mahasiswa = mahasiswa
        self.daftar_mk = []

    def tambah_mk(self, mk_baru):
        total_sekarang = sum(mk.sks for mk in self.daftar_mk)

        if total_sekarang + mk_baru.sks > 24:
            print(f"[!] Gagal: ({mk_baru.nama_mk}) akan membuat SKS melebihi 24")
        else:
            self.daftar_mk.append(mk_baru)
            print(f"[+] Mata kuliah {mk_baru.nama_mk} berhasil ditambahkan")

    def cetak_mk(self):
        print("=" * 50)
        print(f"\n--- KRS {self.mahasiswa.nama} ---")
        total_sks = 0
        for mk in self.daftar_mk:
            print(f"-> {mk.nama_mk} ({mk.kode_mk}) - {mk.sks} SKS")
            total_sks += mk.sks
        print(f"Total SKS: {total_sks}")

mhs = Mahasiswa("Prass", "241230048")
krs = KRS(mhs)

mk1 = mataKuliah("Pemrograman Python", "IF101", 4)
mk2 = mataKuliah("Basis Data", "IF102", 4)
mk3 = mataKuliah("Jaringan Komputer", "IF103", 3)
mk4 = mataKuliah("Sistem Operasi", "IF104", 6)
mk5 = mataKuliah("Pemrograman Web", "IF105", 4)
mk6 = mataKuliah("Pemrograman Mobile", "IF106", 4)


krs.tambah_mk(mk1)
krs.tambah_mk(mk2)
krs.tambah_mk(mk3)
krs.tambah_mk(mk4)
krs.tambah_mk(mk5)
krs.tambah_mk(mk6)

krs.cetak_mk()