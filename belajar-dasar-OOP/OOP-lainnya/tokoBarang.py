import os

def clear():
    x = 'cls' if os.name == 'nt' else 'clear'
    os.system(x)

def normal(x):
    return x.lower().strip().replace(' ','')

class Barang :
    def __init__(self,nama,kategori,harga,stok):
        self.__harga = harga
        self.__stok = stok
        self.nama = nama
        self.kategori = kategori
    
    def get_harga(self):
        return self.__harga
    
    def set_harga(self,harga):
        if harga < 0:
            raise ValueError("Harga harus lebih dari 0")
        self.__harga = harga
    
    def tambah_stok(self,tambahan):
        if tambahan < 0:
            raise ValueError("Tambahan harus lebih dari 0")
        self.__stok += tambahan

    def kurangi_stok(self,pengurang):
        if pengurang < 0:
            raise ValueError("inputan harus lebih dari positif")
        self.__stok -= pengurang
    
    def get_stok(self):
        return self.__stok

    def __str__(self):
        return f"{self.nama} | {self.kategori} | {self.__harga} | {self.__stok}"
    
    def __eq__(self, other):
        return normal(self.nama) == normal(other.nama)
    

class Toko:
    def __init__(self,nama):
        self.nama = nama
        self.list_barang = []
    
    def tambah_barang(self,barang_baru):
        for barang in self.list_barang:
            if barang_baru == barang:
                print(f"{barang_baru} gagal di tambahkan karna sudah tersedia!")
                return
        else:
            self.list_barang.append(barang_baru)
    
    def tampilkan_semua(self):
        for i,barang in enumerate(self.list_barang):
            print(f"{i+1}. {barang.nama} | {barang.kategori} | {barang.get_harga()} | {barang.get_stok()}")

    def cari_barang(self,barang_dicari):
        for barang in self.list_barang:
            if normal(barang.nama) == normal(barang_dicari) :
                return barang
        return None


jkt_elektronik = Toko("Jkt_Elektronik")
kulkas = Barang('kulkas','elektronik',3400000,7)
tv = Barang('televisi','elektronik',1400000,7)
ac = Barang('AC','elektronik',2900000,7)
kipas = Barang('kipas angin','elektronik',600000,7)
belender = Barang('belender','elektronik',720000,7)
jkt_elektronik.tambah_barang(kulkas)
jkt_elektronik.tambah_barang(tv)
jkt_elektronik.tambah_barang(ac)
jkt_elektronik.tambah_barang(kipas)
jkt_elektronik.tambah_barang(belender)

def input_dan_tambah():
    nama = input('Masukan nama baran: ')
    kategori = input('Masukan kategori barang: ')
    harga = int(input('Masukan harga barang: '))
    stok = int(input('Masukan jumlah stok barang: '))
    barang_baru = Barang(nama,kategori,harga,stok)
    jkt_elektronik.tambah_barang(barang_baru)
    print("proses selesai")


def cari():
    inputan = input("barang apa yang anda cari: ")
    inputan = normal(inputan)
    barang = jkt_elektronik.cari_barang(inputan)
    if not barang:
        print("barang yang anda cari tidak ada")
    else:
        print("========= Berikut informasi barang ========")
        print(f"nama barang : {barang.nama}")
        print(f"kategori barang : {barang.kategori}")
        print(f"harga barang : {barang.get_harga()}")
        print(f"stok barang : {barang.get_stok()}\n\n")

def update_hrg():
    while True:
        inputan = input("barang apa yang ingin di update: ")
        barang = jkt_elektronik.cari_barang(inputan)
        if not barang:
            print("barang yang di cari tidak ada")
            continue
        harga_baru = int(input(f"masukan harga baru untuk {barang.nama} : "))
        barang.set_harga(harga_baru)
        print(barang)
        break

def tambah_stk():
    while True:
        inputan = input("Masukan nama barang: ")
        barang = jkt_elektronik.cari_barang(inputan)
        if not barang:
            print("barang yang di cari nggak ada")
            continue
        tambahan = int(input("mau tambah berapa?: "))
        barang.tambah_stok(tambahan)
        print("Stok berhasi di update! ")
        break


def kurangi_stk():
    while True:
        inputan = input("Masukan nama barang: ")
        barang = jkt_elektronik.cari_barang(inputan)
        if not barang:
            print("barang yang di cari nggak ada")
            continue
        kurangi = int(input("mau kurangi berapa?: "))
        barang.kurangi_stok(kurangi)
        print("Stok berhasi di update! ")
        break


while True: 
    # clear()3
    print("========== JKT_Elektronik =============  ")
    print("1. Tampilkan barang")
    print("2. Tambah barang")
    print("3. Cari baran")
    print("4. Update harga")
    print("5. Tambah stok")
    print("6. Kurangi stok")
    print("7. Exit\n")
    choice = input("Masukan pilihan: ")
    match choice:
        case '1': jkt_elektronik.tampilkan_semua()
        case '2': input_dan_tambah()
        case '3': cari()
        case '4': update_hrg()
        case '5':tambah_stk()
        case '6':kurangi_stk()
        case '7':break
        case _:print("inputan tidak valid! ")