import datetime

class karyawan:

    kenaikan_gaji = 1.05
    jumlah_karyawan = 0
    def __init__(self, nama, gaji):
        self.nama = nama
        self.gaji = gaji
        karyawan.jumlah_karyawan += 1

    #class mwthod
    @classmethod
    def ubah_presentase(cls, Presentase_baru):
        cls.kenaikan_gaji = Presentase_baru
        print(f"[INFO] Presentase kenaikan gaji diubah menjadi {cls.Presentase_baru}")
    def terapkan_kenaikan_gaji(self):
        self.gaji = int(self.gaji * self.kenaikan_gaji)
    # statis method
    @staticmethod
    def is_hari_kerja(hari_ini):
        
        if hari_ini.weekday() == 6 or hari_ini.weekday() == 7:
            return False
        return True

# eksekusi 
k1 = karyawan("andi", 5000000)
k2 = karyawan("budi", 6000000)
print(f"Total karyawan: {karyawan.jumlah_karyawan}")
print(f"gaji awal Andi: {k1.gaji}")

k1.terapkan_kenaikan_gaji()
print(f"gaji baru Andi: {k1.gaji}")


tgl_test = datetime.date (2026, 6, 6)
if karyawan.is_hari_kerja(tgl_test):
    print("Hari ini adalah hari kerja")
else:
    print("Hari ini adalah hari libur")