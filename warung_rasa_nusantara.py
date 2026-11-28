NAMA_WARUNG = "Warung Rasa Nusantara"
SLOGAN = "Rasa Rumah, Harga Ramah"
REWARD_LOGIN = 1000
MAKS_POINT_TRANSAKSI = 500
BATAS_LOGIN_HARIAN = 3
MEMBER = {}
MEMBER_LOGIN = None
ADMIN_USER = "admin"
ADMIN_PASSWORD = "admin123"
MENU_TUPLE = (
    ("N1", "Nasi Goreng", 12000, "Makanan"),
    ("N2", "Mie Goreng", 12000, "Makanan"),
    ("N3", "Pecel Ayam", 10000, "Makanan"),
    ("N4", "Soto Ayam", 10000, "Makanan"),
    ("N5", "Rawon", 15000, "Makanan"),
    ("N6", "Sate", 20000, "Makanan"),
    ("M1", "Es Teh", 3000, "Minuman"),
    ("M2", "Es Jeruk", 5000, "Minuman"),
    ("M3", "Air Mineral", 4000, "Minuman"),
    ("M4", "Es Campur", 10000, "Minuman"),
    ("M5", "Es Milo", 5000, "Minuman"),
    ("M6", "Kopi", 4000, "Minuman"),
)
MENU_AKTIF = [list(baris) for baris in MENU_TUPLE]
MENU = {}

METODE_TUNAI = {"cash"}
METODE_NON_TUNAI = {"qris", "tf"}
METODE_PEMBAYARAN = METODE_TUNAI | METODE_NON_TUNAI
RIWAYAT = {}

rupiah = lambda nilai: "Rp" + f"{nilai:,}".replace(",", ".")

def rebuild_menu():
    global MENU
    MENU = {
        kode: {"nama": nama, "harga": harga, "kategori": kategori}
        for kode, nama, harga, kategori in MENU_AKTIF
    }

rebuild_menu()

def bersihkan_layar():
    print("\n" * 40)

def jeda():
    input("\nTekan Enter untuk melanjutkan...")

def garis(panjang=40, karakter="-"):
    return karakter * panjang

def total_porsi(keranjang, indeks=0):
    if indeks >= len(keranjang):
        return 0
    return keranjang[indeks][3] + total_porsi(keranjang, indeks + 1)

def minta_angka(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("  Input harus berupa angka. Huruf tidak diperbolehkan.")

def minta_teks(pesan):
    while True:
        nilai = input(pesan).strip()
        if nilai:
            return nilai
        print("  Input tidak boleh kosong.")

def hitung_subtotal(keranjang):
    subtotal = 0
    for baris in keranjang:
        subtotal = subtotal + baris[2] * baris[3]
    return subtotal

def hitung_diskon(subtotal):
    if subtotal >= 1_000_000:
        return subtotal * 15 // 100
    elif subtotal >= 500_000:
        return subtotal * 10 // 100
    elif subtotal >= 200_000:
        return subtotal * 5 // 100
    else:
        return 0

def pecahan_kembalian(kembalian):
    daftar_pecahan = [50000, 20000, 10000, 5000, 2000, 1000, 500]
    hasil = []
    sisa = kembalian
    for nilai in daftar_pecahan:
        banyak = sisa // nilai
        if banyak > 0:
            hasil.append((nilai, banyak))
        sisa = sisa % nilai
    return hasil

def tampilkan_menu():
    print()
    print(garis(40, "="))
    print("MENU MAKANAN & MINUMAN".center(40))
    print(garis(40, "="))
    print("MAKANAN")
    for kode, nama, harga, kategori in MENU_AKTIF:
        if kategori == "Makanan":
            print(f"  {kode} | {nama:<14} | {rupiah(harga)}")
    print("MINUMAN")
    for kode, nama, harga, kategori in MENU_AKTIF:
        if kategori == "Minuman":
            print(f"  {kode} | {nama:<14} | {rupiah(harga)}")
    print("Ketik 0 untuk menyimpan semua pesanan dan keluar dari pemilihan.")
    print(garis(40, "="))

def minta_kode_menu(pesan="Kode menu (N1-N6/M1-M6) atau 0 untuk selesai: "):
    while True:
        masukan = input(pesan).strip().upper()

        if masukan == "0":
            return None
        if masukan.isdigit():
            print("Kode menu tidak boleh angka. Gunakan N1-N6 atau M1-M6 atau 0.")
            continue
        if not masukan or not masukan[0].isalpha():
            print("Kode menu harus diawali huruf, contohnya N1.")
            continue
        if masukan not in MENU:
            print("Kode tidak ditemukan. Pilih N1-N6 atau M1-M6.")
            continue
        return masukan

def tampilkan_ringkasan(keranjang):
    print("PESANAN ANDA SEJAK INI:")
    if len(keranjang) == 0:
        print("  (belum ada pesanan)")
    else:
        for i, baris in enumerate(keranjang, start=1):
            print(
                f"  {i}. [{baris[0]}] {baris[1]:<14} x{baris[3]:<3} "
                f"{rupiah(baris[2] * baris[3])}"
            )
        print("  Subtotal:", rupiah(hitung_subtotal(keranjang)))
    print(garis())

def pilih_pesanan(keranjang):
    while True:
        bersihkan_layar()
        tampilkan_menu()
        tampilkan_ringkasan(keranjang)
        kode = minta_kode_menu()

        if kode is None:
            print("Semua pesanan tersimpan.")
            break

        jumlah = minta_angka("Jumlah (wajib angka): ")
        if jumlah <= 0:
            print("Jumlah harus minimal 1. Silakan ulangi.")
            continue

        data = MENU[kode]
        for baris in keranjang:
            if baris[0] == kode:
                baris[3] = baris[3] + jumlah
                print(f"{data['nama']} diperbarui menjadi {baris[3]} porsi.")
                break
        else:
            keranjang.append([kode, data["nama"], data["harga"], jumlah])
            print(f"{data['nama']} x{jumlah} ditambahkan ke keranjang.")

def lihat_keranjang(keranjang):
    print()
    print(garis())
    if len(keranjang) == 0:
        print("Keranjang masih kosong.")
        print(garis())
        return

    for i, baris in enumerate(keranjang, start=1):
        subtotal_baris = baris[2] * baris[3]
        print(
            f"{i}. [{baris[0]}] {baris[1]:<14} x{baris[3]:<3} "
            f"{rupiah(subtotal_baris)}"
        )
    print(garis())
    print("Subtotal sementara:", rupiah(hitung_subtotal(keranjang)))
    print(garis())

def hapus_item(keranjang):
    if len(keranjang) == 0:
        print("Keranjang masih kosong, tidak ada yang bisa dihapus.")
        return

    while True:
        bersihkan_layar()
        print("PESANAN YANG ANDA PILIH:")
        for i, baris in enumerate(keranjang, start=1):
            print(
                f"  {i}. [{baris[0]}] {baris[1]:<14} x{baris[3]:<3} "
                f"{rupiah(baris[2] * baris[3])}"
            )
        print(garis())
        print("Ketik 0 setelah selesai menghapus.")

        nomor = minta_angka("Nomor baris yang dihapus (0 untuk selesai): ")
        if nomor == 0:
            print("Penghapusan selesai.")
            return
        if 1 <= nomor <= len(keranjang):
            item = keranjang.pop(nomor - 1)
            print(f"{item[1]} dihapus. Sisa {len(keranjang)} menu.")
            if len(keranjang) == 0:
                print("Keranjang sudah kosong.")
                return
            continue
        print(f"Nomor harus antara 1 sampai {len(keranjang)}.")

def daftar_kode(keranjang):
    return ", ".join(baris[0] for baris in keranjang)

def cari_indeks(keranjang, kode):
    try:
        return [baris[0] for baris in keranjang].index(kode)
    except ValueError:
        return None

def ubah_jumlah(keranjang):
    if len(keranjang) == 0:
        print("Keranjang masih kosong.")
        return

    kode = minta_kode_menu(
        f"Kode menu yang diubah jumlahnya [{daftar_kode(keranjang)}] atau 0 untuk batal: "
    )
    if kode is None:
        return

    indeks = cari_indeks(keranjang, kode)
    if indeks is None:
        print("Item dengan kode itu belum ada di keranjang.")
        return

    jumlah_baru = minta_angka("Jumlah baru (wajib angka): ")
    if jumlah_baru <= 0:
        print("Jumlah harus minimal 1.")
        return

    keranjang[indeks][3] = jumlah_baru
    print(f"{keranjang[indeks][1]} sekarang {jumlah_baru} porsi.")

def ganti_item(keranjang):
    if len(keranjang) == 0:
        print("Keranjang masih kosong.")
        return

    kode_lama = minta_kode_menu(
        f"Kode menu yang diganti [{daftar_kode(keranjang)}] atau 0 untuk batal: "
    )
    if kode_lama is None:
        return

    indeks = cari_indeks(keranjang, kode_lama)
    if indeks is None:
        print("Item dengan kode itu belum ada di keranjang.")
        return

    kode_baru = minta_kode_menu(
        "Kode menu pengganti (N1-N6/M1-M6) atau 0 untuk batal: "
    )
    if kode_baru is None:
        return

    data = MENU[kode_baru]
    jumlah_lama = keranjang[indeks][3]

    for i, baris in enumerate(keranjang):
        if i != indeks and baris[0] == kode_baru:
            baris[3] = baris[3] + jumlah_lama
            del keranjang[indeks]
            print(f"Digabung dengan {data['nama']}, sekarang {baris[3]} porsi.")
            return

    keranjang[indeks][0] = kode_baru
    keranjang[indeks][1] = data["nama"]
    keranjang[indeks][2] = data["harga"]
    print(f"{kode_lama} diganti menjadi {data['nama']} ({jumlah_lama} porsi).")

def daftar_member():
    nama = minta_teks("Nama: ")
    username = minta_teks("Username baru: ").lower()
    if username in MEMBER:
        print("Username sudah terdaftar. Silakan login.")
        return

    password = minta_teks("Password (minimal 4 karakter): ")
    if len(password) < 4:
        print("Password minimal 4 karakter.")
        return

    MEMBER[username] = {
        "nama": nama, "password": password, "point": 0,
        "login": 0, "login_hari_ini": 0
    }
    print(f"Member {username} berhasil dibuat.")
    print("Lanjut ke login...")
    login_member()

def login_member():
    global MEMBER_LOGIN
    username = minta_teks("Username: ").lower()
    password = minta_teks("Password: ")
    data = MEMBER.get(username)

    if data is None or data["password"] != password:
        print("Username atau password salah.")
        return

    if data["login_hari_ini"] >= BATAS_LOGIN_HARIAN:
        print(
            f"Login sudah {BATAS_LOGIN_HARIAN} kali pada sesi ini. "
            "Coba lagi setelah program dijalankan ulang."
        )
        return

    MEMBER_LOGIN = username
    data["login"] = data["login"] + 1
    data["login_hari_ini"] = data["login_hari_ini"] + 1
    data["point"] = data["point"] + REWARD_LOGIN
    print(f"Login berhasil. Selamat datang, {data['nama']}!")
    print(f"Reward login {rupiah(REWARD_LOGIN)}. Total point {rupiah(data['point'])}.")
    print(f"Login hari ini: {data['login_hari_ini']}/{BATAS_LOGIN_HARIAN}.")

def logout_member():
    global MEMBER_LOGIN
    if MEMBER_LOGIN is None:
        print("Belum ada member yang login.")
        return

    sisa = MEMBER[MEMBER_LOGIN]["point"]
    print(f"{MEMBER[MEMBER_LOGIN]['nama']} logout. Point tersimpan {rupiah(sisa)}.")
    MEMBER_LOGIN = None

def lihat_profil_member():
    if MEMBER_LOGIN is None:
        print("Nama  : -")
        print("Point : -")
        print("(Login dulu untuk melihat profil.)")
        return

    data = MEMBER[MEMBER_LOGIN]
    print(f"Nama  : {data['nama']}")
    print(f"Point : {rupiah(data['point'])}")

def menu_member():
    while True:
        bersihkan_layar()
        print()
        print(garis(40, "="))
        print("MEMBER".center(40))
        print(garis(40, "="))
        if MEMBER_LOGIN is not None:
            print(f"Login sebagai: {MEMBER_LOGIN}")
        print("1. Daftar member baru")
        print("2. Login")
        print("3. Lihat profil")
        print("4. Logout")
        print("0. Kembali")
        print(garis(40, "="))

        pilihan = input("Pilih [0-4]: ").strip()
        if pilihan == "1":
            daftar_member()
        elif pilihan == "2":
            login_member()
        elif pilihan == "3":
            lihat_profil_member()
        elif pilihan == "4":
            logout_member()
        elif pilihan == "0":
            break
        else:
            print("Pilihan harus angka 0-4.")
        jeda()

def admin_login():
    username = minta_teks("Username admin: ")
    password = minta_teks("Password admin: ")
    if username != ADMIN_USER or password != ADMIN_PASSWORD:
        print("Login admin gagal.")
        return False
    print("Login admin berhasil.")
    return True

def cari_indeks_menu(kode):
    try:
        return [baris[0] for baris in MENU_AKTIF].index(kode)
    except ValueError:
        return None

def minta_harga(pesan):
    while True:
        harga = minta_angka(pesan)
        if harga > 0:
            return harga
        print("Harga harus lebih dari 0.")

def minta_kategori():
    while True:
        kategori = minta_teks("Kategori (Makanan/Minuman): ")
        if kategori in {"Makanan", "Minuman"}:
            return kategori
        print("Kategori harus Makanan atau Minuman.")

def minta_teks_default(pesan, lama):
    masukan = input(f"{pesan} [{lama}]: ").strip()
    return masukan if masukan else lama

def minta_harga_default(pesan, lama):
    while True:
        masukan = input(f"{pesan} [{lama}]: ").strip()
        if not masukan:
            return lama
        try:
            nilai = int(masukan)
            if nilai > 0:
                return nilai
            print("Harga harus lebih dari 0.")
        except ValueError:
            print("Harga harus berupa angka.")

def minta_kategori_default(lama):
    masukan = input(f"Kategori (Makanan/Minuman) [{lama}]: ").strip()
    if not masukan:
        return lama
    if masukan in {"Makanan", "Minuman"}:
        return masukan
    print("Kategori tidak valid. Kategori lama dipakai.")
    return lama

def tampilkan_menu_admin():
    print()
    print(garis(50, "="))
    print("DATA MENU".center(50))
    print(garis(50, "="))
    print(f"{'No':<3} {'Kode':<5} {'Nama':<15} {'Harga':<10} Kategori")
    print(garis(50))
    for i, baris in enumerate(MENU_AKTIF, start=1):
        print(f"{i:<3} {baris[0]:<5} {baris[1]:<15} {rupiah(baris[2]):<10} {baris[3]}")
    print(garis(50, "="))

def tampilkan_kode_menu_admin():
    print()
    print("Kode menu saat ini:")
    for baris in MENU_AKTIF:
        print(f"  {baris[0]:<4} | {baris[1]:<15} | {rupiah(baris[2])}")

def tambah_menu_admin():
    tampilkan_kode_menu_admin()
    while True:
        kode = minta_teks("Kode menu baru: ").upper()
        if not kode.isdigit() and kode[0].isalpha():
            break
        print("Kode harus diawali huruf, contohnya N7 atau M7.")

    if cari_indeks_menu(kode) is not None:
        print("Kode sudah dipakai. Pilih kode lain:")
        tampilkan_kode_menu_admin()
        return

    nama = minta_teks("Nama menu: ")
    harga = minta_harga("Harga: ")
    kategori = minta_kategori()
    MENU_AKTIF.append([kode, nama, harga, kategori])
    rebuild_menu()
    print(f"{nama} ditambahkan ke menu.")

def ubah_menu_admin():
    tampilkan_kode_menu_admin()
    kode = minta_teks("Kode menu yang diubah: ").upper()
    indeks = cari_indeks_menu(kode)
    if indeks is None:
        print("Kode tidak ditemukan. Pilih kode di atas.")
        return

    baris = MENU_AKTIF[indeks]
    baris[1] = minta_teks_default("Nama", baris[1])
    baris[2] = minta_harga_default("Harga", baris[2])
    baris[3] = minta_kategori_default(baris[3])
    rebuild_menu()
    print(f"Menu {kode} diperbarui.")

def hapus_menu_admin():
    kode = minta_teks("Kode menu yang dihapus: ").upper()
    indeks = cari_indeks_menu(kode)
    if indeks is None:
        print("Kode tidak ditemukan.")
        return

    nama = MENU_AKTIF[indeks][1]
    del MENU_AKTIF[indeks]
    rebuild_menu()
    print(f"{nama} dihapus dari menu.")

def lihat_semua_member_admin():
    print()
    print(garis(50, "="))
    print("DATA MEMBER".center(50))
    print(garis(50, "="))
    if not MEMBER:
        print("Belum ada member terdaftar.")
    else:
        print(f"{'Username':<12} {'Nama':<18} {'Point':<10} Login")
        print(garis(50))
        for username, data in MEMBER.items():
            print(
                f"{username:<12} {data['nama']:<18} "
                f"{rupiah(data['point']):<10} {data['login']}"
            )
    print(garis(50, "="))

def menu_admin():
    if not admin_login():
        return

    while True:
        bersihkan_layar()
        print()
        print(garis(40, "="))
        print("ADMIN".center(40))
        print(garis(40, "="))
        print("1. Lihat semua menu")
        print("2. Tambah menu")
        print("3. Ubah menu")
        print("4. Hapus menu")
        print("5. Lihat semua member")
        print("0. Kembali")
        print(garis(40, "="))

        pilihan = input("Pilih [0-5]: ").strip()
        if pilihan == "1":
            tampilkan_menu_admin()
        elif pilihan == "2":
            tambah_menu_admin()
        elif pilihan == "3":
            ubah_menu_admin()
        elif pilihan == "4":
            hapus_menu_admin()
        elif pilihan == "5":
            lihat_semua_member_admin()
        elif pilihan == "0":
            break
        else:
            print("Pilihan harus angka 0-5.")
        jeda()

def pilih_metode():
    print()
    print("Metode pembayaran:")
    print(f"  Tersedia: {', '.join(sorted(METODE_PEMBAYARAN))}")
    print("  1. Cash (tunai)")
    print("  2. QRIS / Transfer")

    while True:
        pilihan = input("Pilih [1/2]: ").strip()
        if pilihan == "1":
            return "cash"
        elif pilihan == "2":
            while True:
                jenis = input("Jenis [qris/tf]: ").strip().lower()
                if jenis in METODE_NON_TUNAI:
                    return jenis
                print("Jenis harus 'qris' atau 'tf'.")
        else:
            print("Pilihan harus 1 atau 2.")

def konfirmasi_non_tunai(metode):
    print(f"Silakan bayar melalui {metode.upper()}.")
    print("Ketik SUDAH bila pembayaran berhasil, atau BATAL untuk membatalkan.")
    while True:
        jawaban = input("Status: ").strip().upper()
        if jawaban == "SUDAH":
            return True
        elif jawaban == "BATAL":
            return False
        print("Jawaban harus SUDAH atau BATAL.")

def cetak_struk(keranjang, nomor, subtotal, diskon, point, total, metode, bayar, status):
    bersihkan_layar()
    print()
    print(garis(40, "="))
    print(NAMA_WARUNG.upper().center(40))
    print(SLOGAN.center(40))
    print(garis(40, "="))
    print(f"STRUK PEMESANAN #2601100003{nomor}".center(40))
    print("Metode bayar : ".ljust(25) + metode.upper().rjust(15))
    print(garis())

    for baris in keranjang:
        print(baris[1].ljust(15) + str(baris[3]).ljust(3) + rupiah(baris[2] * baris[3]).rjust(22))
    print(garis())

    if bayar is not None:
        kembalian = bayar - total
        print("Uang diterima  : ".ljust(25) + rupiah(bayar).rjust(15))
        print("Kembalian      : ".ljust(25) + rupiah(kembalian).rjust(15))

    print(garis())
    print("Subtotal       : ".ljust(25) + rupiah(subtotal).rjust(15))
    print("Diskon         : ".ljust(25) + rupiah(diskon).rjust(15))
    print("Point dipakai  : ".ljust(25) + rupiah(point).rjust(15))
    print("TOTAL          : ".ljust(25) + rupiah(total).rjust(15))
    print("Total porsi    : ".ljust(25) + str(total_porsi(keranjang)).rjust(15))
    print("Status         : ".ljust(25) + status.rjust(15))
    print(garis(40, "="))

def checkout(keranjang, nomor):
    while True:
        bersihkan_layar()
        lihat_keranjang(keranjang)
        print(f"Kode menu yang bisa Anda edit: {daftar_kode(keranjang)}")
        print()
        print("Periksa pesanan Anda:")
        print("  1. Lanjut ke pembayaran")
        print("  2. Ubah jumlah pesanan")
        print("  3. Ganti menu yang salah pesan")
        print("  4. Hapus item")
        print("  5. Tambah pesanan lagi")
        print("  6. Batalkan checkout")
        pilihan = input("Pilih [1-6]: ").strip()

        if pilihan == "1":
            if len(keranjang) == 0:
                print("Keranjang kosong. Tambah pesanan dulu atau batalkan.")
                jeda()
                continue
            break
        elif pilihan == "2":
            ubah_jumlah(keranjang)
        elif pilihan == "3":
            ganti_item(keranjang)
        elif pilihan == "4":
            hapus_item(keranjang)
        elif pilihan == "5":
            pilih_pesanan(keranjang)
        elif pilihan == "6":
            print("Checkout dibatalkan.")
            return False
        else:
            print("Pilihan harus angka 1-6.")
        jeda()

    subtotal = hitung_subtotal(keranjang)
    diskon = hitung_diskon(subtotal)
    point = 0
    if MEMBER_LOGIN is not None:
        point = min(
            MEMBER[MEMBER_LOGIN]["point"],
            MAKS_POINT_TRANSAKSI,
            subtotal - diskon
        )
    total = subtotal - diskon - point

    print(f"\nTotal bayar: {rupiah(total)}")
    metode = pilih_metode()

    bayar = None
    if metode in METODE_TUNAI:
        while True:
            bayar = minta_angka("Uang diterima: ")
            if bayar < total:
                print("Uang belum cukup, silakan masukkan nominal yang cukup.")
                continue
            break
        status = "Lunas"
    else:
        status = "Lunas" if konfirmasi_non_tunai(metode) else "Belum Lunas"
        if status != "Lunas":
            print("Pembayaran dibatalkan.")
            return False

    if point > 0:
        MEMBER[MEMBER_LOGIN]["point"] = MEMBER[MEMBER_LOGIN]["point"] - point

    RIWAYAT.update({
        str(nomor): {
            "total": total, "metode": metode, "status": status,
            "member": MEMBER_LOGIN, "point": point
        }
    })

    cetak_struk(keranjang, nomor, subtotal, diskon, point, total, metode, bayar, status)
    keranjang.clear()
    return True

def lihat_riwayat():
    print()
    print(garis())
    if not RIWAYAT:
        print("Belum ada transaksi.")
    else:
        for no, trx in RIWAYAT.items():
            print(
                f"#{no:<3} | {rupiah(trx['total']):<12} | "
                f"{trx['metode']:<5} | {trx['status']}"
            )
    print(garis())

def menu_utama():
    bersihkan_layar()
    print()
    print(garis(40, "="))
    print(NAMA_WARUNG.upper().center(40))
    print(SLOGAN.center(40))
    print(garis(40, "="))
    print("PEMESANAN MAKANAN & MINUMAN".center(40))
    print(garis(40, "="))
    print(f"Member: {MEMBER_LOGIN or '-'}")
    print("1. Pilih menu & tambah pesanan")
    print("2. Lihat keranjang")
    print("3. Hapus item dari keranjang")
    print("4. Checkout / bayar")
    print("5. Lihat riwayat transaksi")
    print("6. Member (daftar/login)")
    print("7. Admin")
    print("0. Keluar")
    print(garis(40, "="))

def main():
    keranjang = []
    nomor = 1

    while True:
        menu_utama()
        pilihan = input("Pilih menu [0-7]: ").strip()

        if pilihan == "1":
            pilih_pesanan(keranjang)
        elif pilihan == "2":
            lihat_keranjang(keranjang)
        elif pilihan == "3":
            hapus_item(keranjang)
        elif pilihan == "4":
            if len(keranjang) == 0:
                print("Keranjang masih kosong. Tambahkan pesanan terlebih dahulu.")
            else:
                if checkout(keranjang, nomor):
                    nomor = nomor + 1
        elif pilihan == "5":
            lihat_riwayat()
        elif pilihan == "6":
            menu_member()
        elif pilihan == "7":
            menu_admin()
        elif pilihan == "0":
            print("Terima kasih telah memesan. Sampai jumpa!")
            break
        else:
            if not pilihan.isdigit():
                print("Pilihan menu harus berupa angka 0-7.")
            else:
                print("Pilihan tidak dikenal. Silakan coba lagi.")
        jeda()

if __name__ == "__main__":
    main()