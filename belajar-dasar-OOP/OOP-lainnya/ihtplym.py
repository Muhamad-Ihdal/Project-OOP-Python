from datetime import datetime

class Barang:
    def __init__(self,nama,harga,stok):
        self.nama =  nama
        self.harga =  harga 
        self.stok =  stok
    
    def info(self):
        return f"|{self.nama}| |Rp.{self.harga}| |{self.stok} pcs|"

class BarangElektronik(Barang):
    def __init__(self, nama, harga, stok,watt,garansi):
        self.watt = watt
        super().__init__(nama, harga, stok)
        self.garansi = garansi
    
    def info(self):
        print(f"{super().info()} |{self.garansi} bulan| |{self.watt} watt|")
    
    
    def konsumsi_listrik(self,jam):
        return self.watt * jam
    
class BarangMakanan(Barang):
    def __init__(self, nama, harga, stok,tanggal_expierd):
        super().__init__(nama, harga, stok)
        self.tanggal_expierd = datetime.strptime(tanggal_expierd,"%Y-%m-%d")

    def info(self):
        print(f"{super().info()} |Expierd: {self.tanggal_expierd}| ")

    def apakah_kadarluasa(self,tanggal_hari_ini):
        tanggal_hari_ini = datetime.strptime(tanggal_hari_ini,"%Y-%m-%d")
        return self.tanggal_expierd < tanggal_hari_ini
    
klks = BarangElektronik("kukasi",3000000,3,45,2)
tv = BarangElektronik("tv",1500000,7,30,3)
ac = BarangElektronik("ac",2300000,5,65,2)

sarden = BarangMakanan("sarden",7000,4,"2026-02-13")
susu = BarangMakanan("susu",9000,8,"2025-08-04")
sirup = BarangMakanan("sirup",23000,6,"2026-08-27")

elektronik = [klks,tv,ac]
makanan = [sarden,susu,sirup]
semua = []
semua.extend(elektronik)
semua.extend(makanan)

for e in elektronik:
    print(f"konsumsi listrik dari {e.nama} : {e.konsumsi_listrik(16)}")
    e.info()
    print('')
print('')
for m in makanan:
    print(f'apakah {m.nama} sudah expierd: {m.apakah_kadarluasa("2025-12-05")}')
    m.info()
    print('----')

print('----')
print('----')
print('----')

for i in semua:
    i.info()