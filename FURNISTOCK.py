# FURNISTOCK
# 25 - DESEMBER - 2025
# KELOMPOK 5
# 1. RIFKA AULIA PUTRI  
# 2. SONY IMAN KURNIA
# 3. TATAN RAMDANI

FILE = "stock barang.txt"

def auto_create_file():
    open(FILE, "a").close()

def garis():
    print("=" * 60)

def judul(teks):
    garis()
    print(teks.center(60))
    garis()

def tambah_barang():
    judul("TAMBAH BARANG")
    nama = input("Nama Barang : ")
    stok = input("Stok        : ")
    harga = input("Harga       : ")
    with open(FILE, "a") as file:
        file.write(f"{nama},{stok},{harga}\n")
    print("\n[✓] Barang berhasil ditambahkan\n")

def daftar_barang():
    judul("DAFTAR BARANG (A - Z)")
    with open(FILE, "r") as file:
        data = file.readlines()
    if not data:
        print("Data inventori masih kosong\n")
        return
    data.sort(key=lambda x: x.split(",")[0].lower())
    print(f"{'NO':<4}{'NAMA BARANG':<25}{'STOK':<10}{'HARGA':<10}")
    print("-" * 60)
    total_stok = 0

    for i, baris in enumerate(data, start=1):
        nama, stok, harga = baris.strip().split(",")
        total_stok += int(stok)
        print(f"{i:<4}{nama:<25}{stok:<10}{harga:<10}")
    print("-" * 60)
    print(f"{'TOTAL BARANG':<29}: {total_stok} unit\n")

def cari_barang():
    judul("CARI BARANG")
    keyword = input("Masukkan nama barang : ")
    ditemukan = False
    with open(FILE, "r") as file:
        print(f"\n{'NAMA BARANG':<25}{'STOK':<10}{'HARGA':<10}")
        print("-" * 60)
        for baris in file:
            nama, stok, harga = baris.strip().split(",")
            if keyword.lower() in nama.lower():
                print(f"{nama:<25}{stok:<10}{harga:<10}")
                ditemukan = True
    if not ditemukan:
        print("Barang tidak ditemukan")
    print()

def edit_barang():
    judul("EDIT BARANG")
    nama_cari = input("Masukkan nama barang : ")
    data_baru = []
    ditemukan = False

    with open(FILE, "r") as file:
        for baris in file:
            nama, stok, harga = baris.strip().split(",")
            if nama.lower() == nama_cari.lower():
                print("\nData ditemukan")
                stok = input("Stok baru  : ")
                harga = input("Harga baru : ")
                ditemukan = True
            data_baru.append(f"{nama},{stok},{harga}\n")
    with open(FILE, "w") as file:
        file.writelines(data_baru)

    if ditemukan:
        print("\n[✓] Data berhasil diperbarui\n")
    else:
        print("\n[!] Barang tidak ditemukan\n")

def hapus_barang():
    judul("HAPUS BARANG")
    nama_hapus = input("Masukkan nama barang : ")
    data_baru = []
    ditemukan = False

    with open(FILE, "r") as file:
        for baris in file:
            nama, stok, harga = baris.strip().split(",")
            if nama.lower() != nama_hapus.lower():
                data_baru.append(baris)
            else:
                ditemukan = True
    with open(FILE, "w") as file:
        file.writelines(data_baru)
    if ditemukan:
        print("\n[✓] Barang berhasil dihapus\n")
    else:
        print("\n[!] Barang tidak ditemukan\n")

def menu():
    while True:
        judul("FURNISTOCK")
        print("1. Tambah Barang")
        print("2. daftar Barang")
        print("3. Cari Barang")
        print("4. Edit Barang")
        print("5. Hapus Barang")
        print("6. Keluar")
        garis()

        pilihan = input("Pilih menu [1-6] : ")
        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            daftar_barang()
        elif pilihan == "3":
            cari_barang()
        elif pilihan == "4":
            edit_barang()
        elif pilihan == "5":
            hapus_barang()
        elif pilihan == "6":
            print("\nTerima kasih, program selesai.")
            break
        else:
            print("\n[!] Pilihan tidak valid\n")


auto_create_file()
menu()
