class karyawan:
    # 1. class attribut (sama untuk semua objek karyawan)
    nama_perusahaan = "PT. TEKNOLOGI PONTIANAK"
    total_karyawan = 0

    def __init__(self, nama, gaji):
        # 2. instance attribut(unik untuk setiap objek)
        self.nama = nama
        self.gaji = gaji
    
        karyawan.total_karyawan += 1
pegawai1 = karyawan("joko",5000000)
pegawai2 = karyawan("siti",4500000)

print(pegawai1.nama_perusahaan)
print(pegawai2.nama_perusahaan)
print(f"Total karyawan: {karyawan.total_karyawan}")