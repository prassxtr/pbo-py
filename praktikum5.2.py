# RELASI OBJEK : AGREGASI

class pemain:
    def __init__(self,nama,posisi):
        self.nama = nama
        self.posisi = posisi
    
    def info(self):
        return f" {self.nama} | ({self.posisi})"
    
class timBola:
    def __init__(self,nama_tim):
        self.nama_tim = nama_tim
        self.daftar_pemain = []
        # self.daftar_pemain = [] list menampung objek pemain
    
    def rekrut(self,pemain_baru):
        self.daftar_pemain.append(pemain_baru)
        print(f"[+] {pemain_baru.nama} resmi vergabung dengan {self.nama_tim}")
    def lihat_squad(self):
        print(f"\n=== SQUAD {self.nama_tim.upper()} ===")
        for pemain in self.daftar_pemain:
            print(f"-> {pemain.info()}")
# eksekusi kode agregasi
# 1. inisiasi objek pemain secara terpisah
pemain1 = pemain("Cristiano Ronaldo","Penyerang depan")
pemain2 = pemain("Lionel Messi","Penyerang")
pemain3 = pemain("Neymar","gelandang kiri")
pemain4 = pemain("Haaland","Penyerang tengah")

# 2. inisiasi objek tim bola
tim_impian = timBola("Manchester United")

# 3. rekrut pemain ke dalam tim bola
tim_impian.rekrut(pemain1)
tim_impian.rekrut(pemain2)
tim_impian.rekrut(pemain3)
tim_impian.rekrut(pemain4)
tim_impian.lihat_squad()
