class akunBank:
    def __init__(self,nasabah,saldo_awal):
        self.nasabah = nasabah
        self.saldo_awal = saldo_awal

    def cekSaldo(self):
        print(f"Saldo {self.nasabah} saat ini sebesar : Rp. {self.saldo_awal}")

    def tarikTunai(self,jumlah):
        if jumlah > self.saldo_awal:
            print(f"Saldo {self.nasabah} tidak mencukupi untuk melakukan penarikan sebesar Rp. {jumlah}")
        else:
            self.saldo_awal -= jumlah
        print(f"{self.nasabah} melakukan penarikan tunai sebesar Rp. {jumlah}")

        self.cekSaldo()

nasabah1= akunBank("Dodi",500000)
nasabah1.tarikTunai(20000)
