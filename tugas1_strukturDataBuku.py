# Membuat list yang berisi dictionary data buku
daftar_buku = [
    {
        "judul": "Laskar Pelangi",
        "penulis": "Andrea Hirata",
        "harga": 80000,
        "stok": 10
    },
    {
        "judul": "Bumi Manusia",
        "penulis": "Pramoedya",
        "harga": 100000,
        "stok": 5
    },
]

# Fungsi untuk menampilkan katalog buku
def tampilkan_katalog(kumpulan_buku):
    total_aset = 0
    
    for buku in kumpulan_buku:
        judul = buku["judul"]
        penulis = buku["penulis"]
        harga = buku["harga"]
        stok = buku["stok"]
        
        nilai_aset = harga * stok
        total_aset += nilai_aset
        
        print("Judul   :", judul)
        print("Penulis :", penulis)
        print("Harga   : Rp", harga)
        print("Stok    :", stok)
        print("Nilai Aset Buku :", nilai_aset)
        print("---------------------------")
    
    print("Total Nilai Aset Semua Buku : Rp", total_aset)


# Memanggil fungsi
tampilkan_katalog(daftar_buku)


# LINK VIDIO IG : https://www.instagram.com/reel/DV1JSKriBOU/?utm_source=ig_web_copy_link&igsh=MzRlODBiNWFlZA==