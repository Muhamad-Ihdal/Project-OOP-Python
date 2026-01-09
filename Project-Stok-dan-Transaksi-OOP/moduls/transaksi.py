from .utils import pilih_varian,gada,clear,keberadaan_barang,validasi_angka,lj,save,load,load_tr,save_tr
from uuid import uuid4
from time import strftime
def total_bayar(data):
    total = 0
    for i in data:
        total += i[2]
    return total

def tampilkan_Sruck_pembelian(data,total,id,time):
    print("="*20,"sruck pembelian","="*20)
    print(f"ID Transaksi : {id}\nTime : {time}\nBarang dibeli                   harga")
    for i in data: 
        print(f"{i[0]}\t: {i[1]}x\t\tRp.{i[2]}")
    print(f"\nHarga total : Rp.{total}")

def id_transaksi():
    return str(uuid4())[:8]


def do_transaksi(data):
    lagi = ''
    dibeli = []
    while True:
        varian = pilih_varian(data)
        clear()
        if varian == 'exit':
            break
        print("(ketik '0' untuk selesai)")
        item_pilihan_user = input(f"Mau beli apa{lagi}? : ").replace(" ","").lower()
        if item_pilihan_user == '0':
            break
        try:
            barang,harga,stok,ada = keberadaan_barang(item_pilihan_user,varian,data,ambil=True)
        except TypeError:
            ada = False
        if not ada:
            gada()
            continue
        lagi = ' lagi'
        while True:
            clear()
            if stok == 0:
                habis = True
                print(f"Maaf Stok {barang} Habis!")
                lj()
                break
            jumlah_beli = input(f"Beli {barang} berapa? : ")
            isNumber = validasi_angka(jumlah_beli)
            if not isNumber:
                print("Mohon Masukan angka !")
                lj()
                continue
            jumlah_beli = int(jumlah_beli)
            if jumlah_beli > stok:
                gajadi = input(f"Maaf Stok {barang} hanya tersisa {stok} (ketik 'g' untuk tidak jadi) :")
                if gajadi.strip().lower() == 'g':
                    habis = True
                    break
                continue
            habis = False
            pengeurangan_stok(varian,barang,jumlah_beli)
            lj()
            break

        if habis :
            continue
        harga_kali_jumlah = harga*jumlah_beli
        dibeli.append([barang,jumlah_beli,harga_kali_jumlah])
    harga_bayar = total_bayar(dibeli)
    id = f"TRX{id_transaksi()}"
    waktu = strftime("%y-%m-%d %H:%M:%S")
    tampilkan_Sruck_pembelian(dibeli,harga_bayar,id,waktu)
    simpan_riwayat_transaksi(dibeli,harga_bayar,id,waktu)

def simpan_riwayat_transaksi(data_barang,harga_total,id,waktu):
    data_transaksi = load_tr()
    dict_riwayat_transaksi = {
        'Time': waktu,
        'ID' : id,
        'belanjaan' : data_barang,
        'Total belanja' : harga_total
    }
    data_transaksi.append(dict_riwayat_transaksi)
    save_tr(data_transaksi)


def tampilkan_riwayat_transaksi():
    data_transaksi = load_tr()
    data_transaksi = reversed(data_transaksi)
    # print(data_transaksi)
    for i in data_transaksi:
        print("="*20,"sruck pembelian","="*20)
        print(f"\nID Transaksi : {i['ID']}\nTime : {i['Time']}\n")
        print(f"{'Items':<30} {'pcs':<16} {'Harga':<20}")
        print('-'*55)
        for x in i['belanjaan']: 
            print(f"{x[0]:<20}:          {str(x[1])+'x':<15}Rp.{str(x[2]):<15}")
        print(f"\nHarga total : Rp.{i['Total belanja']}\n")
        print('-'*55)
        print('\n\n')


def pengeurangan_stok(varian,barang,jumlah):
    data_gudang = load()
    harga_item = data_gudang[varian][barang][0]
    stok_awal = data_gudang[varian][barang][1]
    stok_sekarang = stok_awal - jumlah
    data_gudang[varian][barang] = [harga_item,stok_sekarang]
    save(data_gudang)
