class hewan:
    def bersuara(self):
        pass

class kucing(hewan):
    def bersuara(self):
        return "meong"

class anjing(hewan):
    def bersuara(self):
        return "guk guk"

class sapi(hewan):
    def bersuara(self):
        return "moo! Moo!"

class kambing(hewan):
    def bersuara(self):
        return "meeekk! mbeeekk!!"
    
class buaya(hewan):
    def bersuara(self):
        return "Maaf ya kalau aku ganggu, habisnya kepikiran kamu terus."
    
# lsit menyimpan berbagai objek berbeda
daftar_hewan = [kucing(), anjing(), sapi(), kambing(), buaya()]

# membnuat perulangan untuk memanggil metdod bersuara(),
# dengan hasil berbeda" sesuai objek
for hewan in daftar_hewan:
    print (f"Suara {hewan.__class__.__name__} : {hewan.bersuara()}")