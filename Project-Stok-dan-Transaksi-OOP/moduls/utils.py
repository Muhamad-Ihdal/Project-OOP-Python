import json
import os
# ----------------------------------------- Validasi inputan
def validasi_kesamaan(item,varian,data):
    for nama_varian,isivarian in data.items():
        if nama_varian.strip().lower() == varian.strip().lower():
            for nama_item in isivarian.keys():
                if item.lower().strip() == nama_item.lower().strip():
                    return True
    return False

def validasi_angka(angka:str) -> bool:
    if angka.isdigit():
        angka = True
        return angka
    else:
        print("inputan harus berupa angka !")
        angka = False
        return angka


# def validasi_angka(x: str) -> bool:
#     return x.isdigit()



def keberadaan_barang(nama_barang,varian,data,ambil=False):
    ada = False
    for nama_varian,isi_varian in data.items():
        if nama_varian.lower().replace(" ",'') == varian.lower().replace(" ",''):
            for barang,hargaDanStok in isi_varian.items():
                if nama_barang.lower().replace(" ",'') == barang.lower().replace(" ",''):
                    ada = True
                    nama = barang
                    harga = hargaDanStok[0]
                    stok = hargaDanStok[1]
    if not ada:
        if ambil :
            return None,None,None,ada
        return ada
    elif ambil :
        return nama,harga,stok,ada
    return ada

def pilih_varian(data):
    while True:
        clear()
        print("1. Coffee")
        print("2. Non Coffee")
        print("3. Cemilan")
        print("4. Exit")
        pilihanVarian = input("Masukan jawaban: ").strip()
        match pilihanVarian:
            case '1': varian = 'coffee'
            case '2': varian = 'Non Coffee'
            case '3': varian = 'Cemilan'
            case '4': varian = 'exit'
            case _: 
                print("Jawaban tidak valid!")
                lj()
                varian = False
        if varian :
            return varian

# ----------------------------------- data json

# -----------data transaksi
def load_tr():
    try:
        with open("transaksi.json","r") as file:
            data_tr = json.load(file)
            return data_tr
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_tr(data_transaksi):
    with open("transaksi.json","w") as file:
        json.dump(data_transaksi,file, indent=4)

# -----------data barang
def load():
    with open("barang.json","r") as file:
        data = json.load(file)
        return data
    
def save(data):
    with open("barang.json","w") as file:
        json.dump(data,file, indent=4)

# ------------------------------------- tambahan
def lj():
    input("\nEnter untuk lanjut...")

def clear():
    x = 'clear' if os.name == 'posix' else 'cls'
    os.system(x)

def gada():
    print("Barang yang anda cari tidak ada dalam daftar, mohon ulangi !")
    lj()

def normal(x):
    return x.lower().replace(" ", "").strip()


if __name__ == "__main__":
    data = load()
    print(data)