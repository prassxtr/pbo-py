class AkunBank:
    def __init__(self, nama, saldo):
        self.nama = nama #akses Publik
        self._jenis_akun = "debit" #akses protected (konversi)
        self.__saldo = saldo #akses private (Name Mangling)

    def cek_saldo (self):
        print(f"saldo {self.nama} saat ini sebesar : Rp. {self.__saldo}")

akun1 = AkunBank("Dodi", 500000)
print(akun1.nama)
print(akun1._jenis_akun)
akun1.cek_saldo()

