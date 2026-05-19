class rekeningBank:
    # class atribut
    nama_bank = "Bank Sistem Informasi"

    # constructor
    def __init__(self, nama_Pemilik, saldo_awal):
        self.pemilik = nama_Pemilik
        self.saldo = saldo_awal

    # method Menabung / Setor Tunai
    def setor_tunai(self, jumlah):
        self.saldo += jumlah
        # Perbaikan: Indentasi dimasukkan ke dalam method
        print(f" [{self.pemilik}] Melakukan setor tunai sebesar Rp. {jumlah}. Saldo Saat ini sebesar: Rp. {self.saldo}")

    # method Tarik Tunai
    def tarik_tunai(self, jumlah):
        if jumlah > self.saldo:
            # Perbaikan: Menggunakan self.pemilik agar nama muncul
            print(f"Saldo [{self.pemilik}] tidak mencukupi untuk melakukan penarikan sebesar Rp. {jumlah}")
        else:
            self.saldo -= jumlah
            print(f" [{self.pemilik}] Melakukan penarikan tunai sebesar Rp. {jumlah}. Saldo saat ini sebesar: Rp. {self.saldo}")

# membuat Objek baru/ proses instansiasi
rekeningDodi = rekeningBank("Dodi", 500000)
rekening = rekeningBank("Siti", 3000000)
print(f"Nasabah [{rekeningDodi.pemilik}] memiliki saldo sebesar: Rp. {rekeningDodi.saldo}")


rekeningDodi.setor_tunai(500000)
rekeningDodi.tarik_tunai(20000000)