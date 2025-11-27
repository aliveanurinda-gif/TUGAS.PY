import os
import pandas as pd
from tabulate import tabulate
from datetime import datetime
import csv

# HALAMAN UTAMA
def headerrole():
    print("""\033[92m

 ██████╗ ██████╗ ███████╗███████╗███╗   ██╗███╗   ███╗ █████╗ ██████╗ ████████╗
██╔════╝ ██╔══██╗██╔════╝██╔════╝████╗  ██║████╗ ████║██╔══██╗██╔══██╗╚══██╔══╝
██║  ███╗██████╔╝█████╗  █████╗  ██╔██╗ ██║██╔████╔██║███████║██████╔╝   ██║   
██║   ██║██╔══██╗██╔══╝  ██╔══╝  ██║╚██╗██║██║╚██╔╝██║██╔══██║██╔══██╗   ██║   
╚██████╔╝██║  ██║███████╗███████╗██║ ╚████║██║ ╚═╝ ██║██║  ██║██║  ██║   ██║   
 ╚═════╝ ╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═══╝╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝                                                                 
 \033[0m"""
)
    print("・。.・゜✭・・。.・。.・゜✭・・。.・。.・゜✭・・。.・。.・゜✭・・。.・。.・゜✭・")
    print("═"*80)
    print("\nSenang bertemu Anda!")
    print("Silakan pilih role yang akan anda inginkan!")

def header():
    os.system('cls')
    print("╔══════════════════ .🍱. ══════════════════╗")
    print("✨ 〖 G R E E N M A R T 〗 ✨".center(43))
    print("╚══════════════════ .🍱. ══════════════════╝")

def enteruntukkembali():
    print("\n╔.★.═══════════════════════.★.╗")
    print("║" + "ENTER UNTUK KEMBALI".center(29) + "║")        
    input("╚.★.═══════════════════════.★.╝")

def read():
    df = pd.read_csv('dataproduk.csv')
    print(tabulate(df, headers='keys', tablefmt='pretty'))
    return df

# ====================== REGISTRASI & LOGIN PEMBELI ======================

def registrasi():
    usn = input("Masukkan username: ")
    pw = input("Masukkan password: ")

    try:
        df = pd.read_csv('datapembeli.csv')
    except FileNotFoundError:
        df = pd.DataFrame(columns=['username','password'])

    df = pd.concat([df, pd.DataFrame({'username':[usn],'password':[pw]})], ignore_index=True)
    df.to_csv('datapembeli.csv', index=False)
    print(" ̗̀➛ Registrasi berhasil!")
    halamanutamapembeli(usn)

import os
import pandas as pd

def login_pembeli():
    usn = input("Username: ")
    pw = input("Password: ")

    if not os.path.exists("datapembeli.csv"):
        print(" ̗̀➛ Belum ada akun terdaftar. Silakan registrasi terlebih dahulu.")
        return

    df = pd.read_csv("datapembeli.csv")
    cek = df[(df['username'] == usn) & (df['password'] == pw)]
    if len(cek) == 1:
        print(" ̗̀➛ Login berhasil!")
        halamanutamapembeli(usn)
    else:
        print(" ̗̀➛ Username atau password salah.")


def loginpenjual():
    os.system('cls')
    header()
    print("✎ Penjual")
    print("═══════════════════════════════════════════\n")
    print("Penjual".center(43))
    print('╰╼|═════════════|╾╯'.center(43))
    usnp = input('Username: ')
    pwp = input('Password: ')
    sandipenjual = {'tim3':'bismillah'}
    if {usnp:pwp} == sandipenjual:
        halamanpenjual()
    else:
        print(' ̗̀➛ Username atau sandi anda salah.')
        enteruntukkembali()

def masukpembeli ():
    os.system('cls')
    header()
    print("✎ Pembeli")
    print("═══════════════════════════════════════════\n")
    print("Pembeli".center(43))
    print('╰╼|═════════════|╾╯'.center(43))
    print("1. Login\n2. Registrasi\n0. Kembali")
    masuk = input('Masukkan pilihan (1/2/0): ')

    if masuk == '1':
        os.system('cls')
        header()
        print("✎ Pembeli ✎ Login")
        print("═══════════════════════════════════════════\n")
        print("Login".center(43))
        print('╰╼|═════════════|╾╯'.center(43))
        login_pembeli()
        enteruntukkembali()
    elif masuk == '2':
        os.system('cls')
        header()
        print("✎ Pembeli ✎ Registrasi")
        print("═══════════════════════════════════════════\n")
        print("Registrasi".center(43))
        print('╰╼|═════════════|╾╯'.center(43))
        registrasi()
        enteruntukkembali()
    elif masuk == '0':
        return
    else:
        print(" ̗̀➛ Masukkan angka 1/2/0.")
        enteruntukkembali()

# HALAMAN PENJUAL

def add():
    try:
        df = pd.read_csv('dataproduk.csv')
        produk = (input("Nama Produk : "))
        stok = int(input("Stok Produk (tanpa titik): "))
        keterangan = str(input('Keterangan : '))
        harga = int(input("Harga Produk (tanpa titik): Rp"))

        df = pd.read_csv('dataproduk.csv')
        df = pd.concat([df, pd.DataFrame({'Nama Produk': [produk], 'Stok Produk': [stok], 'Keterangan': [keterangan], 'Harga Produk (Rp)':[harga]})], ignore_index = True)
        df.to_csv('dataproduk.csv', index=False)
        print(" ̗̀➛ Data tersimpan!")
    except ValueError:
        print("➛ Masukkan data yang valid!")

def update():
    while True:
        read()
        df = pd.read_csv('dataproduk.csv')
        try:
            inputan = int(input("Pilih index data : "))
        except ValueError:
            print("➛ Masukkan angka yang valid!")
            continue
        if inputan < 0 or inputan >= len(df):
                print("➛ Masukkan index yang tersedia!")
                continue
        produk = input("Nama Produk : ").strip()
        try:
            stok = int(input("Stok Produk : "))
        except ValueError:
            print("➛ Stok harus berupa angka!")
            continue
        keterangan = input("Keterangan : ").strip()

        try:
            harga = int(input("Harga : Rp"))
        except ValueError:
            print("➛ Harga harus berupa angka!")
            continue

        df.iloc[inputan, 0] = produk
        df.iloc[inputan, 1] = stok
        df.iloc[inputan, 2] = keterangan
        df.iloc[inputan, 3] = harga

        df.to_csv("dataproduk.csv", index=False)
        print("➛ Data telah diubah!")
        break

def delete():
    while True:
        read()
        df = pd.read_csv('dataproduk.csv')
        inputan = int(input("Pilih index data :"))
        if inputan > len(df) or inputan < 0:
            print(" ̗̀➛ Masukkan index yang tersedia")
            break
        else:
            df = pd.read_csv('dataproduk.csv')
            df = df.drop(inputan)
            df = df.reset_index(drop=True)
            df.to_csv('dataproduk.csv', index=False)
            break

def dataterbaru():
    try:
        while True:
            df = pd.read_csv('dataproduk.csv')
            
            panjang = len(df)
            inputan = int(input(f"Masukkan jumlah data terbaru yang diinginkan, total {panjang} data:"))
            
            if inputan > len(df) or inputan < 0:
                print(" ̗̀➛ Masukkan index yang tersedia")
            print(tabulate(df.tail(inputan), headers='keys', tablefmt='pretty'))
            return
    except ValueError:
        return

def lihat_riwayat():
    try:
        df = pd.read_csv('orderan.csv')
        print("\n════════════════════════ RIWAYAT PENJUALAN ════════════════════════")
        riwayat = df[df["Status"] == "Selesai"]
        print(tabulate(riwayat, headers='keys', tablefmt='pretty'))

    except ValueError:
        print(" ̗̀➛ Belum ada pesanan yang selesai!")   

def lihat_total_uang():
    try:
        df = pd.read_csv('orderan.csv')
        print(tabulate(df, headers='keys', tablefmt='pretty'))
        print("\nTotal Keseluruhan: Rp", df['Total Bayar'].sum())
    except ValueError:
        print(" ̗̀➛ Belum ada pesanan yang masuk!")

def lihat_order_masuk():
    try:
        header()
        print("✎ Penjual ✎ Menu Utama ✎ Data Order ✎ Order Masuk".center(54))
        print("══════════════════════════════════════════════════════\n")
        print("Data Order".center(43))
        print('╰╼|═════════════|╾╯'.center(43))
        df = pd.read_csv('orderan.csv')
        riwayat = df[df["Status"] == "Belum Diproses"]
        if riwayat.empty:
            print(" ̗̀➛ Belum ada permintaan barang!")
        else:
            print(riwayat)
    except ValueError:
        print(" ̗̀➛ Masukkan input yang sesuai.")

def ubah_status_order():
    header()
    print("✎ Penjual ✎ Menu Utama ✎ Data Order ✎ Ubah Status".center(43))
    print("═══════════════════════════════════════════\n")
    print("Data Order".center(43))
    print('╰╼|═════════════|╾╯'.center(43))
    df = pd.read_csv('orderan.csv')
    print(df)
    try:
        idx = int(input("\nPilih index pesanan yang ingin diubah statusnya: "))
        if idx < 0 or idx > len(df):
            print(" ̗̀➛ Masukkan index yang tersedia")
            return
    except ValueError:
        print(" ̗̀➛ Input harus berupa angka.")
        return

    print("\nStatus saat ini:", df.loc[idx, 'Status'])
    status_baru = input("Masukkan status baru (Belum Diproses/Selesai): ")

    df.loc[idx, 'Status'] = status_baru
    df.to_csv('orderan.csv', index=False)
    print("\n ̗̀➛ Status berhasil diperbarui!")

def orderan():
    inputan = int(input("[1] Lihat orderan masuk\n[2] Ubah status orderan\n[0] Kembali\nMasukkan angka 1/2/0: "))
    if inputan == 1:
        lihat_order_masuk()
    elif inputan == 2:
        ubah_status_order()
    elif inputan == 0:
        return
    else:
        print(" ̗̀➛ Masukkan angka 1/2/0!")

# PEMBELI
def check_out(usn):
    read()
    header()
    print("✎ Pembeli ✎ Menu Utama ✎ Pemesanan ✎ Pesan Produk".center(24))
    print("════════════════════════\n")
    print("Pesan Produk".center(43))
    print('╰╼|═════════════|╾╯'.center(43))
    df = pd.read_csv('dataproduk.csv')
    print(tabulate(df, headers='keys', tablefmt='pretty'))
    keranjang = {}

    while True:
        os.system("cls")
        header()
        print("✎ Pembeli ✎ Menu Utama ✎ Pemesanan ✎ Pesan Produk".center(24))
        print("════════════════════════\n")
        print("Pesan Produk".center(43))
        print('╰╼|═════════════|╾╯'.center(43))    
        print("\n════════════════════════ DAFTAR PRODUK ════════════════════════")
        print(tabulate(df, headers='keys', tablefmt='pretty'))

        barang = input("\nMasukkan nama produk yang ingin anda beli: ")

        if barang not in list(df["Nama Produk"]):
            input(" ̗̀➛ Produk tidak ditemukan! Enter untuk mengulang.")
            continue

        idx = df.index[df['Nama Produk'] == barang][0]
        stok = int(df["Stok Produk"][idx])
        harga = int(df["Harga Produk (Rp)"][idx])
        satuan = df["Keterangan"][idx]

        try:
            jumlah = int(input(f"Masukkan jumlah {satuan}, stok tersedia {stok}: "))
            if stok < jumlah:
                print(" ̗̀➛ Maaf stok tidak mencukupi!")
                enteruntukkembali()
        except ValueError:
            print(" ̗̀➛ Masukkan angka!")
            continue

        if jumlah > stok:
            print(" ̗̀➛ Stok tidak tersedia!")
            continue

        keranjang[barang] = {
            "jumlah": jumlah,
            "harga": harga,
            "total": jumlah * harga,
            "satuan": satuan\
        }

        for barang, info in keranjang.items():
            idx = df.index[df['Nama Produk'] == barang][0]
            df.at[idx, 'Stok Produk'] -= info['jumlah']

        df.to_csv('dataproduk.csv', index=False)

        lanjut = input("Tambah produk lain? (y/t): ").lower()
        if lanjut == 't':
            break
    
    subtotal = sum(i["total"] for i in keranjang.values())

    print("\n════════════════════════ PILIH KECAMATAN ════════════════════════")
    kecamatan = {
        1: ("Sumbersari", 5000),
        2: ("Patrang", 10000),
        3: ("Kaliwates", 15000),
        4: ("Jelbuk", 20000)
    }

    tabel_kec = [[no, nama, ongkir] for no, (nama, ongkir) in kecamatan.items()]
    print(tabulate(tabel_kec, headers=["No", "Kecamatan", "Ongkir"], tablefmt="grid"))

    while True:
        try:
            pilih = int(input("Pilih kecamatan: "))
            if pilih in kecamatan:
                nama_kec, ongkir = kecamatan[pilih]
                break
            print("Nomor tidak valid.")
        except ValueError:
            print("Masukkan angka!")

    print("\n════════════════════════ METODE PEMBAYARAN ════════════════════════")
    metode_bayar = {
        1: "Transfer Bank",
        2: "QRIS",
        3: "Tunai"
    }

    tabel_bayar = [[no, mb] for no, mb in metode_bayar.items()]
    print(tabulate(tabel_bayar, headers=["No", "Metode"], tablefmt="grid"))

    while True:
        try:
            bayar = int(input("Pilih metode pembayaran: "))
            if bayar in metode_bayar:
                metode = metode_bayar[bayar]
                break
            print(" ̗̀➛ Masukkan 1, 2, atau 3!")
        except ValueError:
            print(" ̗̀➛ Masukkan angka!")

    print("\n════════════════════════ PILIH OPSI PENGIRIMAN ════════════════════════")
    pengiriman = {
        1: {"nama": "Reguler", "ongkir": 5000, "estimasi": "2–4 hari"},
        2: {"nama": "Kilat", "ongkir": 10000, "estimasi": "1–2 hari"},
        3: {"nama": "Same Day", "ongkir": 15000, "estimasi": "Tiba hari ini"},
        4: {"nama": "Ambil Sendiri", "ongkir": 0, "estimasi": "-"}
    }

    tabel_pengiriman = [
        [no, info["nama"], info["ongkir"], info["estimasi"]]
        for no, info in pengiriman.items()
    ]
    print(tabulate(tabel_pengiriman, headers=["No", "Jenis Pengiriman", "Ongkir", "Estimasi"], tablefmt="grid"))

    while True:
        try:
            pilihan = int(input("\nMasukkan nomor opsi pengiriman: "))
            if pilihan in pengiriman:
                opsi_pengiriman = pengiriman[pilihan]
                break
            print(" ̗̀➛ Pilihan tidak valid.")
        except ValueError:
            print(" ̗̀➛ Masukkan angka!")

    alamat = str(input('Masukkan alamat lengkap: '))
    hp = str(input('Masukkan nomor HP: '))
    total = subtotal + ongkir + opsi_pengiriman["ongkir"]

    now = datetime.now()
    tanggal = now.strftime("%d-%m-%Y")
    jam = now.strftime("%H:%M:%S")

    print("\n")
    print("=============================================")
    print("                 GREENMART")
    print("      Jl. Kalimantan No. 12 - Sumbersari")
    print("=============================================")
    print("              STRUK BELANJA")
    print("---------------------------------------------")
    print(f"Tanggal : {tanggal}       Jam : {jam}")
    print(f"Kecamatan: {nama_kec}")
    print(f"Pengiriman: {opsi_pengiriman['nama']}")

    for barang, info in keranjang.items():
        print(f"{barang:<15} x{info['jumlah']} {info['satuan']}  Rp{info['total']}")

    print("---------------------------------------------")
    print(f"Subtotal        : Rp{subtotal}")
    print(f"Ongkir Kecamatan: Rp{ongkir}")
    print(f"Ongkir Kurir    : Rp{opsi_pengiriman['ongkir']}")
    print("---------------------------------------------")
    print(f"TOTAL BAYAR     : Rp{total}")
    print(f"Pembayaran      : {metode}")
    print("=============================================")
    print("Terima kasih telah berbelanja di GREENMART!")
    print("=============================================\n")

    if metode == "Transfer Bank":
        print("\n=== SILAKAN TRANSFER KE REKENING ===")
        print("Bank: BRI")
        print("No. Rekening: 1234-5678-9999")
        print("Atas Nama: GREENMART")
        print("Kirim bukti transfer ke kasir.")

    elif metode == "QRIS":
        print("\n=== SCAN QRIS UNTUK PEMBAYARAN ===")
        print("""
        ███████████████████
        █ ▄▄▄▄▄ █▀█ ▄▄▄▄▄ █
        █ █   █ █ █ █   █ █
        █ █▄▄▄█ █▄█ █▄▄▄█ █
        █▄▄▄▄▄▄▄█▄█▄▄▄▄▄▄▄█
        █▄█ █▀▀ █▄▀▄▀█▀▄█▀█
        █▀▄ ▄▄▀▄█ ▀▄█ ▄▄ ▀█
        █ ▀▀▀▀▀ █▀█▀█ █ ▀▀█
        ███████████████████
        """)
        print("Silakan scan QR. Kirim bukti pembayaran melalui WhatsApp 0822-3333-0000")

    else:
        print("+-------------------------------------------+")
        print("|   Silahkan ambil pesanan Anda di toko!    |")
        print("|  Tunjukkan struk belanja kepada petugas!  |")
        print("+-------------------------------------------+")

    data_order = []

    for barang, info in keranjang.items():
        data_order.append({
            "username": [usn],
            "Tanggal": tanggal,
            "Produk": barang,
            "Jumlah": info["jumlah"],
            "Kecamatan": nama_kec,
            "Alamat": alamat,
            "Nomor": hp,
            "Jenis Pengiriman": opsi_pengiriman["nama"],
            "Metode Pembayaran": metode,
            "Total Bayar": total,
            "Status": "Belum Diproses"
        })

    df_order = pd.DataFrame(data_order)

    if os.path.exists("orderan.csv"):
        df_lama = pd.read_csv("orderan.csv")
        df_baru = pd.concat([df_lama, df_order], ignore_index=True)
    else:
        df_baru = df_order

    df_baru.to_csv("orderan.csv", index=False)
    print(" ̗̀➛ Order berhasil!")
    enteruntukkembali()


def pembeli(usn):
    os.system("cls")
    while True:
        header()
        print("✎ Pembeli ✎ Menu Utama ✎ Pemesanan".center(24))
        print("════════════════════════\n")
        print("Pemesanan".center(43))
        print('╰╼|═════════════|╾╯'.center(43))
        print("[1] Lihat Produk")
        print("[2] Pesan Produk")
        print("[3] Kembali")

        try:
            pilih = int(input("Pilih menu: "))
        except ValueError:
            print(" ̗̀➛ Masukkan angka!")
            continue

        if pilih == 1:
            header()
            print("✎ Pembeli ✎ Menu Utama ✎ Pemesanan ✎ Lihat Produk".center(54))
            print("══════════════════════════════════════════════════════\n")
            print("Lihat Produk".center(43))
            print('╰╼|═════════════|╾╯'.center(43))
            read()
        elif pilih == 2:
            check_out(usn)
        elif pilih == 3:
            break
        else:
            print(" ̗̀➛ Pilihan tidak valid.")

def halamanutamapembeli(usn):
    os.system("cls")
    while True:
        header()
        print("✎ Pembeli ✎ Menu Utama".center(24))
        print("════════════════════════\n")
        print("Menu Utama".center(43))
        print('╰╼|═════════════|╾╯'.center(43))
        print("[1] Lihat produk dan pesan")
        print("[0] Keluar")

        try:
            pilih = int(input("Pilih menu: "))
        except ValueError:
            print(" ̗̀➛ Masukkan angka!")
            continue

        if pilih == 1:
            check_out(usn)
        elif pilih == 0:
            print("Terima kasih telah menggunakan GreenMart!")
            break
        else:
            print(" ̗̀➛ Pilihan tidak valid.")

# PENJUAL
def halamanpenjual():
    while True :
        header()
        print("✎ Penjual ✎ Menu Utama".center(24))
        print("════════════════════════\n")
        print("Menu Utama".center(43))
        print('╰╼|═════════════|╾╯'.center(43))
        print("1. Tambah Produk")
        print("2. Tampilkan Produk")
        print("3. Ubah Produk")
        print("4. Hapus Produk")
        print("5. Lihat Produk Terbaru")
        print("6. Data Order Masuk")
        print("7. Lihat Riwayat Penjualan")
        print("8. Lihat Total Uang Diterima")
        print("0. Logout")

        pilihan = str(input("Pilih menu (1/2/3/4/5/6/7/8/0):"))
        if pilihan == '1':
            os.system('cls')
            header()
            print("✎ Penjual ✎ Menu Utama ✎ Tambah Produk".center(41))
            print("═════════════════════════════════════════\n")
            print("Tambah Produk".center(43))
            print('╰╼|═════════════|╾╯'.center(43))
            add()
            enteruntukkembali()
        elif pilihan == '2':
            os.system('cls')
            header()
            print("✎ Penjual ✎ Menu Utama ✎ Tampilkan Produk".center(41))
            print("═════════════════════════════════════════\n")
            print("Tampilkan Produk".center(43))
            print('╰╼|═════════════|╾╯'.center(43))
            read()
            enteruntukkembali()
        elif pilihan == '3':
            os.system('cls')
            header()
            print("✎ Penjual ✎ Menu Utama ✎ Ubah Produk".center(41))
            print("═════════════════════════════════════════\n")
            print("Ubah Produk".center(43))
            print('╰╼|═════════════|╾╯'.center(43))
            update()
            enteruntukkembali()
        elif pilihan == '4':
            os.system('cls')
            header()
            print("✎ Penjual ✎ Menu Utama ✎ Hapus Produk".center(41))
            print("═════════════════════════════════════════\n")
            print("Hapus Produk".center(43))
            print('╰╼|═════════════|╾╯'.center(43))
            delete()
            print(" ̗̀➛ Data telah dihapus!")
            enteruntukkembali()
        elif pilihan == '5':
            os.system('cls')
            header()
            print("✎ Penjual ✎ Menu Utama ✎ Produk Terbaru".center(41))
            print("═════════════════════════════════════════\n")
            print("Produk Terbaru".center(43))
            print('╰╼|═════════════|╾╯'.center(43))
            dataterbaru()
            enteruntukkembali()
        elif pilihan == '6':
            os.system('cls')
            header()
            print("✎ Penjual ✎ Menu Utama ✎ Data Order".center(41))
            print("═════════════════════════════════════════\n")
            print("Data Order".center(43))
            print('╰╼|═════════════|╾╯'.center(43))
            orderan()
            enteruntukkembali()
        elif pilihan == '7':
            os.system('cls')
            header()
            print("✎ Penjual ✎ Menu Utama ✎ Riwayat Penjualan".center(41))
            print("═════════════════════════════════════════\n")
            print("Riwayat Penjualan".center(43))
            print('╰╼|═════════════|╾╯'.center(43))
            lihat_riwayat()
            enteruntukkembali()
        elif pilihan == '8':
            os.system('cls')
            header()
            print("✎ Penjual ✎ Menu Utama ✎ Total Uang Diterima".center(41))
            print("═════════════════════════════════════════\n")
            print("Total Uang".center(43))
            print('╰╼|═════════════|╾╯'.center(43))
            lihat_total_uang()
            enteruntukkembali()
        elif pilihan == '0':
            break
        else:
            print(" ̗̀➛ Masukkan pilihan yang tersedia.")
            print("\n╔.★.═══════════════════════.★.╗")
            print("║" + "ENTER UNTUK KEMBALI".center(29) + "║")        
            input("╚.★.═══════════════════════.★.╝")

# MAIN
def main():
    while True:
        os.system('cls')
        headerrole()
        print('1. Penjual\n2. Pembeli\n0. Tutup aplikasi\n')
        role = input('Pilih menu 1/2/0: ')
        if role == '1':
            loginpenjual()
        elif role == '2':
            masukpembeli()
        elif role == '0':
            break
        else:
            print(" ̗̀➛ Masukkan pilihan yang tersedia.")
            enteruntukkembali()

main()