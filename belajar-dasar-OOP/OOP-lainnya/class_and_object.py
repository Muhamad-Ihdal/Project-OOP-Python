class Buku:
    judul = ''
    penulis = ''

    def tampilkan_info_buku(self):
        print(f"Nama buku: {self.judul}")
        print(f"Penulis buku: {self.penulis}")

buku1 = Buku()
buku1.judul = "asmara jati"
buku1.penulis = "andre"
buku1.tampilkan_info_buku()

buku2 = Buku()
buku2.judul = "sapiens"
buku2.penulis = "yuval noah harari"
buku2.tampilkan_info_buku()

buku3 = Buku()
buku3.judul = "emotional intelegen"
buku3.penulis = "daniel golman"
buku3.tampilkan_info_buku()
