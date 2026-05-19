class karakterGame:
    def __init__(self,nama,level):
        self.nama = nama
        self.level = level
        self.healt = 100 #nilai awal

    def info(self):
        print(f"Nama: {self.nama}")
        print(f"Level: {self.level}")
        print(f"Health: {self.healt}")

    #  method tampilkan status
    def tampilkan_status(self):
        print(f"karakter: {self.nama} | level: {self.level} | HP: {self.healt}")


    # method terima demage
    def terima_demage(self, demage):
        print(f"{self.nama} terima demage sebesar {demage}")
        self.healt -= demage

        if self.healt <= 0:
            print(f"{self.nama} sudah mati")
        else:
            print(f"{self.nama} masih hidup")


hero = karakterGame("Arthur", 5)
# hero.info()
hero.tampilkan_status()
hero.terima_demage(10)
hero.tampilkan_status()
hero.terima_demage(10)