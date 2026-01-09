from .utils import validasi_angka,validasi_kesamaan,keberadaan_barang,save,load,clear,lj,pilih_varian,gada

def tampilan_barang(data):
    clear()
    for varian,isi in data.items():
        print(varian)
        print('-'*45)
        for NamaItems,harga_dan_stok in isi.items():
            print(f"{NamaItems} \t:Rp.{harga_dan_stok[0]}\t Stok: {harga_dan_stok[1]}")
        print('-'*45)
        print('')
    lj()


def tambah_barang(data):
    varian = pilih_varian(data)
    while True:
        clear()
        if varian == "exit":
            break
        item_pilihan_user = input(f"Mau nambah item apa? (Ketik 'exit' untuk keluar) : ")
        if item_pilihan_user == "exit":
            break
        is_same = validasi_kesamaan(item_pilihan_user,varian,data)
        if is_same:
            print("barang tersebut telah tersedia !\n")
            lj()
            continue

        harga = input("Masukan harga barang: ").strip()
        digit_angka = validasi_angka(harga)
        if not digit_angka:
            print("masukan angka")
            lj()
            continue
        harga = int(harga)
        for nama_varian,isivarian in data.items():
            if nama_varian.replace(" ",'').lower() == varian.replace(" ",'').lower():
                isivarian[item_pilihan_user] = [harga,0]
                save(data)
                print(f"data baru : '{item_pilihan_user}' Dengan harga Rp.{harga} Berhasil di tambahkan")
                lj()


def update_data_barang(data):
    varian = pilih_varian(data)
    while True:
        clear()
        if varian == "exit":
            break
        item_pilihan_user = input(f"Barang apa yang ingin update? (Ketik 'exit' untuk keluar) : ").lower().replace(" ",'')
        if item_pilihan_user == "exit":
            break   
        ada = keberadaan_barang(item_pilihan_user,varian,data)
        if not ada:
            gada()
            continue 
        while True:
            clear()
            pilihan = input("Mau mengubah stok atau harga? : ").lower().strip()
            if pilihan == 'stok' or pilihan == 'harga':
                break
            print("inputan salah, Mohon ulangi !")
            lj()
        while True:
            clear()
            nilai = input(f"Mau update {pilihan} jadi berapa : ")
            isNumber = validasi_angka(nilai)
            if isNumber:
                nilai = int(nilai)
                break
            print("inputan harus berupa angka, Mohon ulangi !")
            lj()
        for nama_varian,isi_varian in data.items():
            if nama_varian.replace(" ",'').lower() == varian.replace(" ",'').lower():
                for nama_item,angka in isi_varian.items():
                    if nama_item.replace(" ",'').lower() == item_pilihan_user.replace(" ",'').lower():
                        final_varian = nama_varian
                        item_pilihan_user = nama_item
                        other_nilai = (angka[0] if pilihan == 'stok' else angka[1])

        if pilihan == 'stok':                
            data[final_varian][item_pilihan_user] = [other_nilai,nilai]
        else:
            data[final_varian][item_pilihan_user] = [nilai,other_nilai]
        save(data)
        print("update Berhasil.")
        lj()


def hapus_barang(data):
    varian = pilih_varian(data)
    while True:
        clear()
        if varian == "exit":
            break
        item_pilihan_user = input("Item apa yang ingin di hapus? (Ketik 'exit' untuk keluar) : ").replace(" ","").lower()
        if item_pilihan_user == "exit":
            break
        ada = keberadaan_barang(item_pilihan_user,varian,data)
        if not ada:
            gada()
            continue
        for nama_varian,isi_varian in data.items():
            if nama_varian.replace(" ",'').lower() == varian.replace(" ",'').lower():
                for barang in isi_varian.keys():
                    if item_pilihan_user == barang.replace(" ","").lower():
                        nama_varian_wrm = nama_varian
                        barang_wrm = barang                                   #WRM = will remove 
                        print("barang berhasil di hapus!")
        del data[nama_varian_wrm][barang_wrm]
        save(data)
        lj()


def cari_barang(data):
    varian = pilih_varian(data)
    while True:
        clear()
        if varian == 'exit':
            break
        item_pilihan_user = input("Ingin informasi item apa? (Ketik 'exit' untuk keluar) : ").replace(" ","").lower()
        if item_pilihan_user == 'exit':
            break
        try:
            barang,harga,stok,ada = keberadaan_barang(item_pilihan_user,varian,data,ambil=True)
        except TypeError:
            ada = False
        if not ada:
            gada()
            continue
        print(f"\nData {barang}")
        print("-"*30)
        print(f"Nama produk  : {barang}")
        print(f"harga produk : {harga}")
        print(f"Jumlah stok  : {stok}")
        print("-"*30)
        lj()
