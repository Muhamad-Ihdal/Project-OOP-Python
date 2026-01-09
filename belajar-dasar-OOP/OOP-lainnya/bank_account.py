class Mobil:
    jenis = ''
    tahun = 0
    warna = ''
    
    def __init__(self,jenis,tahun,warna):
        self.jenis = jenis
        self.tahun = tahun
        self.warna = warna
    
    def __str__(self):
        return f"{self.jenis} | {self.tahun} | {self.warna}."
    
    def __eq__(self, other):
        return (self.jenis == other.jenis and self.tahun == other.tahun)
    
m1 = Mobil("fortuner",2018,"hitam")
m2 = Mobil("fortuner",2018,"putih")
m3 = Mobil("fortuner",2004,"hijau")


print(m1)
print(m2)
print(m1 == m2)
print('')
print(m1)
print(m3)
print(m1 == m3)
