class Hewan:
    def __init__(self,nama,umur):
        self.nama = nama
        self.umur = umur
    
    def info(self):
        return f"{self.nama}, ia berusia {self.umur} tahun"
    
class kucing(Hewan):
    def __init__(self, nama, umur, warna):
        super().__init__(nama,umur)
        self.warna = warna
    
    def info(self):
        return "ini kucing yang bernama "+ super().info() + f" dan memiliki warna {self.warna}"
    
    def bersuara(self):
        return "miauuu miauuu...."    

class Anjing(Hewan):
    def __init__(self, nama, umur,ras):
        super().__init__(nama, umur)
        self.ras = ras

    def info(self):
        return "ini anjing yang bernama "+ super().info() + f" dan ia berasal dari ras {self.ras}"
    
    def bersuara(self):
        return "guk gukkk ...."

anjg1 = Anjing("boby",3,"algul")
anjg2 = Anjing("dody",2,"buldog")
kcng1 = kucing("kiti",1,"oren")
kcng2 = kucing("flopy",2,"abu-abu")

print(anjg1.info())
print(anjg1.bersuara())
print('')
print(kcng1.info())
print(kcng1.bersuara())
print('')
print(anjg2.info())
print(anjg2.bersuara())
print('')
print(kcng2.info())
print(kcng2.bersuara())

