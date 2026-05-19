class burung:
    def terbang(self):
        print("burung mengepakan saya untuk terbang ke angkasa")

class pesawat:
    def terbang(self):
        print("pesawat menjalankan mesin jet untuk lepas landas")

class kucing:
    def berlari(self):
        print("kucing mengejar dengan cepat")

def luncurkan_ke_udara(entitas):
    entitas.terbang()

def melesat(entitas):
    entitas.berlari()

elang = burung()
pesawat_boing = pesawat()
persia = kucing()


luncurkan_ke_udara(elang)
luncurkan_ke_udara(pesawat_boing)

melesat(persia)