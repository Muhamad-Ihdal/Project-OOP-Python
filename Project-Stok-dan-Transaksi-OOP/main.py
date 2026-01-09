from moduls import tampilan_barang,tambah_barang,update_data_barang,hapus_barang,cari_barang,load,tampilkan_riwayat_transaksi,do_transaksi
import os

def lj():
    input("Enter untuk lanjut...")

def clear():
    x = 'clear' if os.name == 'posix' else 'cls'
    os.system(x)

def menu_manage_barang(data):
    while True:
        clear()
        print("=========== Manage Stok ===========")
        print("1. Tampilkan data barang")
        print("2. Tambahkan data baru")
        print("3. Update data ")
        print("4. Cari data barang")
        print("5. Hapus data ")
        print("6. Kembali")
        pilihan_user = input("Input jawaban : ")
        match pilihan_user:
            case '1' : tampilan_barang(data)
            case '2' : tambah_barang(data)  
            case '3' : update_data_barang(data)
            case '4' : cari_barang(data)
            case '5' : hapus_barang(data)
            case '6' : break
            case  _ : print("Inputan tidak valid!")



def transaksi(data):
    while True:
        clear()
        print("=========== Menu transaksi ===========")
        print("1. Masuk sebagai kasir")
        print("2. Lihat riwayat transaksi")
        print("3. Kembali")
        pilihan_user = input("Input jawaban : ")
        match pilihan_user:
            case '1' : 
                do_transaksi(data)
                lj()
            case '2' : 
                tampilkan_riwayat_transaksi()  
                lj()
            case '3' : break
            case  _ : print("Inputan tidak valid!")



if __name__ == "__main__":
    while True:
        clear()
        data = load()
        print("=========== Menu Utama ===========")
        print("\n1. Masuk sebagai Stok managment")
        print("2. Masuk ke menu transaksi")
        print("3. Exit\n")
        pilihan_user = input("Input Jawaban : ")
        match pilihan_user:
            case '1' : menu_manage_barang(data)
            case '2' : transaksi(data)
            case '3':break
            case _:
                print("Inputan tidak valid !")
                lj()


