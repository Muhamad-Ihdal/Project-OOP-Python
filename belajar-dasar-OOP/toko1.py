import os
from datetime import datetime
import json


# ------------------------------------- utils start
def clear():
    x = 'cls' if os.name == 'nt' else 'clear'
    os.system(x)

def normal(x):
    return x.lower().strip().replace(' ','')

def lj():
    input("\n\nEnter untuk lanjut....")

def validasi_angka_dan_non_negativ(angka):  #untuk -- class
    if not (angka == int(angka)):
        if not angka.isdigit():
            raise ValueError("inputan harus beupa angka!")
    if angka < 0:
        raise ValueError("inputan tidak boleh bilangan negativ!")
    return int(angka)

def vlds_angka_normal(angka):   #untuk inputan user
    if not angka.isdigit():
        return None
    angka = int(angka)
    if angka < 0:
        return None
    return angka

def gak_valid():
    print("inputan tidak valid!")
    lj()


def fungsi_untuk_nyari_object(teks): #<-------------- fungsi yang mengembalikan nilai berupa object
    while True:
        inputan_user = input(f"{teks}(x untuk kembali): ")
        if normal(inputan_user) == 'x':
            return 'x'
        barang = yeyen_shop.cari_barang(inputan_user)
        if barang is None:
            print("barang yang lu cari gada blougg!! ")
            lj()
            continue
        return barang
    
def fungsi_angka_valid(teks):
    while True:
        angka_valid = vlds_angka_normal(input(f"{teks}: "))
        if angka_valid is None:
            gak_valid()
            continue
        return angka_valid
    
# ------------------------------------- utils start end


# ----------------------------------------class start
class Barang:
    def __init__(self,nama,kategori,harga=0,stok=0):
        self.nama = nama
        self.kategori = kategori
        self.__harga = harga
        self.__stok = stok
    
    def info(self):
        return f"\n---------------\nNama barang: {self.nama}\nKategori barang: {self.kategori}\nHarga barang: {self.__harga}\nStok barang: {self.__stok}"
    
    def __eq__(self, other):
        return (normal(self.nama) == normal(other.nama)) and (self.kategori == other.kategori)
    
    def set_harga(self,harga):
        harga = validasi_angka_dan_non_negativ(harga)
        x = self.__harga
        self.__harga = harga
        # clear()
        print(f"harga {self.nama} berhasil di set dari {x} --> {self.__harga}")
        lj()
    
    def get_harga(self):
        return self.__harga
    
    def get_stok(self):
        return self.__stok


    def tambah_stok(self,tambahan):
        tambahan = validasi_angka_dan_non_negativ(tambahan)
        self.__stok += tambahan
    
    def kurangi_stok(self,pengurang):
        pengurang = validasi_angka_dan_non_negativ(pengurang)
        if pengurang > self.__stok:
            raise ValueError(f"Anda tidak bisa mengurangi stok sebanyak {pengurang} karna stok anda hanya tersisa {self.__stok}")
        self.__stok -= pengurang
    
    def __str__(self):
        return "----ini mau di isi apa ya?----"
    
class BarangElektronik(Barang):
    def __init__(self, nama ,watt ,garansi ,kategori="Elektronik",harga=0, stok=0):
        super().__init__(nama, kategori, harga, stok)
        self.__watt = watt
        self.__garansi = garansi
    
    def to_dict(self):
        data = {
            "nama":self.nama,
            "kategori":self.kategori,
            "watt":self.__watt,
            "garansi":self.__garansi,
            "harga":self.get_harga(),
            "stok":self.get_stok(),
        }
        return data
        


    def info(self):
        return super().info() + f"\nDaya : {self.__watt} watt\nGaransi barang: {self.__garansi} Bulan\n"


class BarangMakanan(Barang):
    def __init__(self, nama, expierd , kategori="Makanan",harga=0, stok=0):
        super().__init__(nama, kategori, harga, stok)
        self.__expierd = datetime.strptime(expierd,"%Y-%m-%d")

    def to_dict(self):
        data = {
            "nama":self.nama,
            "kategori":self.kategori,
            "expierd": self.__expierd.strftime("%Y-%m-%d"),
            "harga":self.get_harga(),
            "stok":self.get_stok(),
        }
        # data['expierd'] = 
        return data
    
    def info(self):
        return super().info() + f"\nTanggal expierd : {self.__expierd}\n"
    
class Toko:
    def __init__(self,nama_toko,m,e,s):
        self.nama_toko = nama_toko
        self.__listBarangMakanan = m
        self.__listBarangElektronik = e
        self.__listSemuaBarang = s

    def get_list_makanan(self):
        return self.__listBarangMakanan

    def get_list_elektronik(self):
        return self.__listBarangElektronik
    
    def get_list_semua(self):
        return self.__listSemuaBarang

    def cari_barang(self,barang):
        if not self.__listSemuaBarang:
            return None
        try:
            for i in self.__listSemuaBarang:
                if normal(i.nama) == normal(barang):
                    return i
        except AttributeError:
            for i in self.__listSemuaBarang:
                if i == barang:
                    return i
        return None
    
    def tambah_barang(self,barang):
        gada = self.cari_barang(barang)
        if gada is None:
            if isinstance(barang,BarangMakanan):
                self.__listBarangMakanan.append(barang)
                self.__listSemuaBarang.append(barang)
            elif isinstance(barang,BarangElektronik):
                self.__listBarangElektronik.append(barang)
                self.__listSemuaBarang.append(barang)
            print("Barang berhasil di tambahkan")
            print(self.__listSemuaBarang)

        else:
            print("Barang gagal di tambahkan karena sudah tersedia sebelumnya")

    def hapus_barang(self,barang):
        barang = self.cari_barang(barang)
        if barang:
            x = barang.nama
            if isinstance(barang,BarangMakanan):
                self.__listBarangMakanan.remove(barang)
                self.__listSemuaBarang.remove(barang)
            elif isinstance(barang,BarangElektronik):
                self.__listBarangElektronik.remove(barang)
                self.__listSemuaBarang.remove(barang)
            print(f"Barang dengan nama {x} Berhasil di hapus." )

        else:
            print("barang yang anda ketik tidak ada!" )

    def tampilkan_barang(self)
        print("========= kategori Elektronik =========\n")
        for indx,b in enumerate(self.__listBarangElektronik):
            print(f"{indx+1}. Nama: {b.nama}, harga: Rp.{b.get_harga()}, stok: {b.get_stok()}")
        print("\n========= kategori Makanan =========\n")
        for indx,m in enumerate(self.__listBarangMakanan):
            print(f"{indx+1}. Nama: {m.nama}, harga: Rp.{m.get_harga()}, stok: {m.get_stok()}")
        print('')
# ----------------------------------------class endddddd


# ------------------------------------------------ program pembelian beli 

def beli():
    list_dibeli = []
    while True
        clear()
        print("Dafta barang yang tersedia: \n")
        yeyen_shop.tampilkan_barang()

        barang_yang_dipilih = input("Masukan nama barang yang di pilih (x untuk kembali): ")
        if normal(barang_yang_dipilih) == 'x':
            return
        barang = yeyen_shop.cari_barang(barang_yang_dipilih)
        if barang is None:
            print("barang yang anda ketik tidak di temukan ! ")
            lj()
            continue
        
        while True
            clear()
            jumlah_beli = vlds_angka_normal(input("Mau beli berapa?: "))
            if jumlah_beli is None:
                gak_valid()
                continue
            break

        barang.kurangi_stok(jumlah_beli)
        dibeli = [barang,jumlah_beli]
        list_dibeli.append(dibeli)

        clear()
        lagi  = input("Ada barang lain yang ingin di beli?(y/n): ")
        if normal(lagi) == 'n':
            break

    jumlah = 0
    clear()
    print("Daftar pembelian\n")
    for ind,dbl in enumerate(list_dibeli):
        print(f"{ind+1}. Item : {dbl[0].nama}, jumlah beli: {dbl[1]}, harga total: {(dbl[0].get_harga())*dbl[1]}")
        jumlah += (dbl[0].get_harga())*dbl[1]
    print(f"Total bayar: {jumlah}")
    lj()

# ------------------------------------------------ program pembelian beli enddddd 


# ----------------------------------------------------program manage toko starrttt
def validasi_expierd()
    while True:    
        try
            clear()
            inputan = input("masukan tanggal expierd (yyyy-mm-dd): ")
            datetime.strptime(inputan,"%Y-%m-%d")
            return inputan
        except
            print("Mohon masukan dengan penulisan yang benar!")
            lj()
            continue

def tambah_br():
    while True:
        clear()
        nama_barang = input("Masukan nama barang baru: ")
        keberadaan = yeyen_shop.cari_barang(nama_barang)
        if not (keberadaan is None):
            print("barang tersebut sudah tersedia!")
            lj()
            continue
        if normal(nama_barang) == '':
            print("silakan masukan nama!")
            lj()
            continue
        break
        
    while True
        clear()  
        kategori = normal(input("Masukan kategori barang baru: "))
        if kategori == "makanan":
            expierd = validasi_expierd()
            barang_baru = BarangMakanan(nama_barang,expierd)
            break
        elif kategori == "elektronik":
            while True:
                clear()
                watt = vlds_angka_normal(input("masukan jumlah watt: "))
                garansi = vlds_angka_normal(input("masukan garansi (dalam satuan bulan): "))
                if watt is None or garansi is None:
                    gak_valid()
                    continue
                break
            barang_baru = BarangElektronik(nama_barang,watt,garansi)
            break
        else:
            print("kategori yang anda tulis belum tersedia! ")
            lj()
        
    while True
        clear()
        harga = vlds_angka_normal(input("Masukan harga barang baru: "))
        if harga is None:
                gak_valid()
                continue
        break

    while True:
        clear()
        stok = vlds_angka_normal(input("Masukan jumlah stok barang baru: "))
        if stok is None:
                gak_valid()
                continue
        break

    barang_baru.set_harga(harga)
    barang_baru.tambah_stok(stok)
    yeyen_shop.tambah_barang(barang_baru)

def hapus()
    while True
        clear()
        inputan_user = input("masukan barang yang ingin andan hapus(x untuk kembali): ")

        if normal(inputan_user) == 'x':
            return
        barang = yeyen_shop.cari_barang(inputan_user)
        if barang is None:
            print("barang yang lu cari gada blougg!! ")
            lj()
            continue
        print(f"{barang.nama} berhasil di hapus")
        yeyen_shop.hapus_barang(barang)
        lj()

def update_hrg(): 
    barang = fungsi_untuk_nyari_object(teks="Masukan nama barang yang ingin anda update harganya")
    if barang == 'x'
        return
    harga_baru = fungsi_angka_valid(teks="Masukan harga baru")
    barang.set_harga(harga_baru)

def tambah_stk():
    barang = fungsi_untuk_nyari_object("Masukan nama barang yang ingin anda tambah stoknya")
    try:
        if barang == 'x':
            return
    except AttributeError
        tambahan = fungsi_angka_valid("masukan jumlah tambahan stok")
        barang.tambah_stok(tambahan)
        print("berhasil")
        lj()


def kurangi_stk():
    barang = fungsi_untuk_nyari_object("Masukan nama barang yang ingin anda kurangi stoknya")
    try:
        if barang == 'x':
            return
    except AttributeError:
        pengurang = fungsi_angka_valid("masukan jumlah pengurang stok")
        barang.kurangi_stok(pengurang)
        print("berhasil")
        lj()

def info_item_tertentu():
    barang = fungsi_untuk_nyari_object("Masukan nama barang ")
    try:
        if barang == 'x':
            return
    except AttributeError:
        print(barang.info())
        lj()

# ---------------------------------------------------- program manage toko endddddd

# ---------------------------------------------------- json file
def save_data(toko):
    dict_semua = []

    for i in toko.get_list_semua():
        dict_semua.append(i.to_dict())
    
    with open("data_yeyen.json",'w') as file:
        json.dump(dict_semua,file,indent=4)
    
def load_data():
    try:
        obj_makanan = []
        obj_elektronik = []
        obj_semua = []

        with open("data_yeyen.json",'r') as file:
            data = json.load(file)

        for i in data:
            if normal(i["kategori"]) == "makanan":
                barang = BarangMakanan(nama=i["nama"],expierd=i["expierd"],harga=i["harga"],stok=i["stok"])
                obj_makanan.append(barang)
                obj_semua.append(barang)
            elif normal(i["kategori"]) == "elektronik":
                barang = BarangElektronik(nama=i["nama"],watt=i["watt"],garansi=i["garansi"],harga=i["harga"],stok=i["stok"])
                obj_elektronik.append(barang)
                obj_semua.append(barang)
            
        return obj_makanan,obj_elektronik,obj_semua

    except (json.decoder.JSONDecodeError ,FileNotFoundError):
        print("================(data tidak di temukan)==================")
        obj_makanan = []
        obj_elektronik = []
        obj_semua = []
        return obj_makanan,obj_elektronik,obj_semua

# -------------------------------------------------------json file enddd

def main():
    while True:
        clear()
        print("Main menu\n")
        print("1. beli barang")
        print("2. tampilkan semua barang")
        print("3. tambah barang")
        print("4. hapus barang")
        print("5. update harga barang")
        print("6. tambah stok barang")
        print("7. kurangi stok barang")
        print("8. cari informasi lengkap barang tertentu")
        print("9. Exit\n")
        pilihan = normal(input("Input pilihan anda: "))
        if pilihan == '1':
            beli()
        elif pilihan == '2':
            yeyen_shop.tampilkan_barang()
            lj()
        elif pilihan == '3':
            tambah_br()
        elif pilihan == '4':
            hapus()
        elif pilihan == '5':
            update_hrg()
        elif pilihan == '6':
            tambah_stk()
        elif pilihan == '7':
            kurangi_stk()
        elif pilihan == '8':
            info_item_tertentu()
        elif pilihan == '9':
            save_data(yeyen_shop)
            return
        else:
            print("Inputan tidak valid!")
            lj()
        


if __name__ == "__main__":
    makanan,elektronik,semua = load_data()
    yeyen_shop = Toko("Yeyen_shop",makanan,elektronik,semua)

    while True:
        # clear()
        try:    
            main()
            break
        except ValueError as e:
            print(f"\nError : {e}\n")
            lj()