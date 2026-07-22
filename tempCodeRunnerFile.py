import tkinter as tk
class aplikasisederhana:
    def __init__ (self,root):
        # 1.konfigurasi window utama
        self.root = root
        self.root.title('Aplikasi Pertamaku')
        self.root.geometry('400x300') # lebar x tinggi
        # 2.membuat widget label
        self.label_judul = tk.Label(self.root, text='Selamat Datang di GUI', font=('Arial', 14,'bold'))

        self.input_nama = tk.Entry(self.root,width=25) # membuat widget entry untuk input nama
        self.tombol_sapa =tk.Button(self.root, text='klik saya', bg='green' , fg='white') # membuat widget button untuk mengeksekusi fungsi sapa
        


        # 3.menerapkan layout(menempelkan w idget ke window)
        # pack() akan menumpiukan widget di tengah window secara vertikal
        self.label_judul.pack(pady=15) # pady untuk memberi jarak vertikal antara widget dengan widget lain atau tepi window
        self.input_nama.pack(pady=15)
        self.tombol_sapa.pack(pady=10)
# eksekusi aplikasisederhana
# Membuat objek window utama
jendela_utama = tk.Tk() #tk.Tk() adalah fungsi untuk membuat window canvas dasar
# Membuat objek aplikasi

app = aplikasisederhana(jendela_utama)
jendela_utama.mainloop() # harus selalu di akhir program agar window tetap tampil