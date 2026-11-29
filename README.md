# Warung Rasa Nusantara — CLI Pemesanan Makanan & Minuman

> **Brand:** Warung Rasa Nusantara  
> **Tagline:** Rasa Rumah, Harga Ramah

Program Python berbasis command-line interface (CLI) untuk memesan makanan dan minuman.
Dibuat untuk tugas **Algoritma & Dasar Pemrograman** dengan syarat: memakai perintah
dari ketujuh modul materi sekaligus.

## Menjalankan

```bash
python warung_rasa_nusantara.py
```

Tidak memerlukan library pihak ketiga. Satu-satunya modul bawaan yang dipakai adalah
`datetime`, khusus untuk tanggal/waktu struk, waktu login, dan waktu transaksi.
Pembersihan layar, batas login, dan pengelolaan stok tetap memakai perintah Python dasar.

## Menu dan harga

| Kode | Nama         | Harga    | Kategori | Stok awal |
|------|--------------|----------|----------|----------:|
| N1   | Nasi Goreng  | Rp12.000 | Makanan  | 20        |
| N2   | Mie Goreng   | Rp12.000 | Makanan  | 20        |
| N3   | Pecel Ayam   | Rp10.000 | Makanan  | 20        |
| N4   | Soto Ayam    | Rp10.000 | Makanan  | 20        |
| N5   | Rawon        | Rp15.000 | Makanan  | 20        |
| N6   | Sate         | Rp20.000 | Makanan  | 20        |
| M1   | Es Teh       | Rp3.000  | Minuman  | 30        |
| M2   | Es Jeruk     | Rp5.000  | Minuman  | 30        |
| M3   | Air Mineral  | Rp4.000  | Minuman  | 30        |
| M4   | Es Campur    | Rp10.000 | Minuman  | 30        |  
| M5   | Es Milo      | Rp5.000  | Minuman  | 30        |
| M6   | Kopi         | Rp4.000  | Minuman  | 30        |

Daftar awal ada di `MENU_TUPLE` dengan lima kolom: `kode, nama, harga, kategori, stok`,
lalu disalin ke `MENU_AKTIF` yang bisa diubah lewat **menu admin**. Kode awal makanan
`N1`–`N6` dan minuman `M1`–`M6`; daftar kode pada prompt dibuat otomatis oleh
`daftar_kode_menu()`, jadi ikut berubah kalau admin menambah kode baru.

Metode pembayaran: **cash** (tunai) atau **qris / tf** (transfer, cukup konfirmasi `SUDAH`).
Saat pembayaran hanya ditampilkan **total bayar**; struk menampilkan `Tanggal/Waktu`
(format `DD/MM/YYYY HH:MM`), `Uang diterima`, `Kembalian` (khusus cash), dan `Status`.

## Fitur

- **Lihat menu + tambah pesanan digabung** dalam satu sesi. Setelah user menekan Enter,
  layar lama dihapus lalu ditampilkan ulang menu + **"PESANAN ANDA SEJAK INI"** yang sudah
  bertambah (dari 1 menu menjadi 2 menu, dst.). Jadi yang "terhapus" hanya tampilan lamanya,
  bukan datanya. Ketik `0` untuk menyimpan semua pesanan.
- Menu awal berisi **12 item** (6 makanan + 6 minuman). Tampilan dikelompokkan otomatis
  menurut kategori memakai `for judul in ("Makanan", "Minuman")`, jadi menambah menu tidak
  perlu mengubah angka slicing.
- **Stok:**
  - Setiap menu menampilkan `Stok <angka>` atau `HABIS` kalau stok 0.
  - Jumlah pesanan dicek terhadap `stok - jumlah yang sudah ada di keranjang`. Menu habis
    ditolak; kalau kelebihan, program menyebut sisa maksimal yang masih bisa dipesan.
  - `ubah_jumlah()` dan `ganti_item()` juga mengecek stok. Mengganti ke menu yang sudah ada
    di keranjang akan **digabung** dan tetap dicek total stoknya.
  - Sebelum lanjut bayar, `cek_stok_keranjang()` memastikan stok masih cukup. Kalau admin
    mengubah atau menghapus menu saat pesanan sudah masuk keranjang, user diminta mengubah
    atau menghapus pesanan dulu.
  - Stok baru dikurangi oleh `kurangi_stok()` **setelah pembayaran berhasil**, lalu keranjang
    dikosongkan. Jika transaksi dibatalkan, stok tidak berubah.
- **Admin (menu 7):** login dengan username `admin` dan password `admin123`. Isinya:
  **1** lihat semua menu, **2** tambah menu, **3** ubah menu, **4** hapus menu, dan
  **5** lihat semua member yang mendaftar (username, nama, point, total login, dan
  waktu login terakhir).
  - Tabel admin memuat `No, Kode, Nama, Harga, Kategori, Stok`.
  - Saat **tambah**, program menampilkan daftar kode yang sudah dipakai. Kode baru wajib
    diawali huruf dan tidak boleh duplikat; nama bebas; harga angka > 0; kategori dipilih
    dengan `1` (Makanan) atau `2` (Minuman); stok awal angka ≥ 0.
  - Saat **ubah/hapus**, tabel lengkap ditampilkan dulu. Ketik kode menu atau `0` untuk batal.
    Pada menu ubah, **Enter = nilai lama dipakai**, **`0` = batal**, dan ketik `habis` pada
    kolom stok untuk mengubahnya menjadi 0.
  - Perubahan langsung dipakai pemesanan karena `MENU_AKTIF` dibangun ulang menjadi
    dictionary `MENU` oleh `rebuild_menu()`. Data masih sementara di memori, jadi kembali
    ke nilai awal saat program ditutup.
- **Validasi ketat:** saat diminta kode, angka biasa ditolak (kecuali `0`); kode salah atau
  tidak ditemukan diulang. Saat diminta jumlah/harga/stok, huruf ditolak. Menu utama juga
  membedakan input bukan angka (`Pilihan menu harus berupa angka 0-7.`) dan angka yang tidak
  ada di daftar (`Pilihan tidak dikenal. Silakan coba lagi.`).
- **Menu hapus (menu 3)** adalah sesi berulang seperti pemesanan: menampilkan baris pesanan
  (nomor + kode), user ketik **nomor baris** untuk menghapus, layar di-refresh dengan sisa
  pesanan, dan diulang sampai ketik `0` untuk selesai.
- **Menu edit saat checkout** (tidak perlu memesan dari awal): ubah jumlah, ganti menu yang
  salah pesan, hapus item, tambah pesanan lagi, atau batalkan. Setiap baris menampilkan kode
  menu, sehingga user tinggal menyalin kode yang tersedia di prompt. Subtotal, diskon, dan
  total dihitung ulang setelah edit.
- **Diskon bertingkat dari total belanja** (tidak tergantung jenis/jumlah porsi):

  | Subtotal | Diskon |
  |---|---:|
  | `< Rp200.000` | 0% |
  | `≥ Rp200.000` | 5% |
  | `≥ Rp500.000` | 10% |
  | `≥ Rp1.000.000` | 15% |

  Yang dipakai **persentase tertinggi yang memenuhi**, tidak dijumlahkan.
  **Tidak ada biaya admin.**
- **Member (menu 6):** daftar member baru, login, lihat profil, dan logout. Saat daftar diisi
  **nama**, username, dan password (minimal 4 karakter). Setelah daftar berhasil, program
  **langsung lanjut ke login** (menu 2).
- Setiap **login berhasil** member mendapat **1.000 point**, maksimal **3 kali login
  per sesi program**. Login ke-4 dalam sesi yang sama ditolak dan tidak memberi point;
  hitungannya direset saat program dijalankan ulang. Setiap login berhasil juga mencatat
  dan menampilkan `Waktu login` (`DD/MM/YYYY HH:MM`).
- **Lihat profil (menu 3)** menampilkan **Nama**, **Point**, dan **Login terakhir**.
  Jika belum login, isinya kosong (`-`) dan ada pengingat untuk login dulu.
- Saat checkout, point yang dipakai **maksimal Rp500 per transaksi**. Kalau tidak punya
  point, tidak ada potongan point. Baris `Point dipakai` tampil di struk, dan point baru
  dikurangi setelah pembayaran berhasil.
- Data member dan point disimpan sementara di dictionary `MEMBER` (berjalan saat program
  aktif saja, belum tersimpan ke file).
- Kembalian per pecahan (Rp50.000 s.d. Rp500) ditampilkan **di struk**, bukan saat bayar.
  Untuk qris/tf, `Uang diterima` bernilai sama dengan total tagihan dan tidak ada kembalian.
- Struk dicetak setelah pembayaran berhasil. Jika uang tunai kurang, program meminta uang
  lagi sampai cukup, jadi struk belum muncul pada kondisi tersebut.
- Struk ditata berkolom dan menampilkan **Tanggal/Waktu**, **Total porsi**, serta
  **Point dipakai**. Riwayat transaksi bisa dilihat saja dan ikut menampilkan waktu transaksi.
- **Layar dibersihkan cukup dengan `print("\n" * 40)`** di
  `bersihkan_layar()`—dipanggil di tiap putaran sesi pemilihan menu, hapus item, checkout,
  member, dan admin (setelah Enter). Ini hanya menggeser tampilan ke bawah, **tidak**
  menghapus/mengulang `keranjang`, `RIWAYAT`, `MEMBER`, `MENU_AKTIF`, atau `nomor`. Di luar
  sesi tersebut, program menunggu Enter (`jeda()`) agar hasil/struk sempat dibaca.

## Pemetaan ke 7 modul

| Modul | Materi | Bukti penggunaan di program |
|---|---|---|
| I | Operator aritmatika & tipe data | `harga * jumlah`, `subtotal + ...`, `total - diskon - point`, `min(point, 500, sisa)`, `max(0, stok - jumlah)`, `stok // nilai`, `stok % nilai`, `subtotal * 5 // 100` (diskon), konstanta `REWARD_LOGIN`/`MAKS_POINT_TRANSAKSI`/`BATAS_LOGIN_HARIAN`/`ADMIN_USER`/`ADMIN_PASSWORD`, variabel `rupiah` (float/int/string), `datetime.now().strftime("%d/%m/%Y %H:%M")` untuk tanggal/waktu, f-string & `rjust()`/`ljust()` |
| II | Penyeleksian kondisi | `if-elif-else` di `hitung_diskon()`; validasi `if` di `daftar_member()`/`login_member()`/`pilih_pesanan()`; cek stok `jumlah > sisa`; pembatasan `login_hari_ini >= BATAS_LOGIN_HARIAN`; validasi admin `username != ADMIN_USER or password != ADMIN_PASSWORD`; if bersarang di `pilih_metode()`, `checkout()`, dan `main()`; ternary di `checkout()` |
| III | Perulangan | `for` di `tampilkan_menu()`/`hitung_subtotal()`/`daftar_kode_menu()`/`cek_stok_keranjang()`/`kurangi_stok()`; `while` di `pilih_pesanan()`, menu edit `checkout()`, `main()`, `pilih_metode()`, `menu_member()`, `menu_admin()`, dan validasi `tambah_menu_admin()`/`minta_kode_admin()`; `break` saat user ketik `0`, lanjut bayar, uang cukup, kode admin valid, & keluar program; `continue` pada input salah dan saat hapus masih berlanjut |
| IV | Pola & struktur perulangan | `nested loop` di `tampilkan_menu()` (kategori → menu), `daftar_kode_menu()` (kode → angka → rentang), dan `pilih_metode()` (`while` di dalam `while`); struk disusun berkolom memakai `ljust()`/`rjust()` |
| V | Fungsi | `def` + `return` pada semua fungsi; `lambda rupiah`; fungsi rekursif `total_porsi()`; fungsi waktu `waktu_sekarang()`; fungsi stok (`jumlah_di_keranjang()`, `cek_stok_keranjang()`, `kurangi_stok()`); fungsi CRUD admin (`admin_login()`, `tambah_menu_admin()`, `ubah_menu_admin()`, `hapus_menu_admin()`); variabel global `NAMA_WARUNG`, `SLOGAN`, `RIWAYAT`, `MEMBER`, `MEMBER_LOGIN`, `MENU` dengan `global` di `login_member()`/`logout_member()`/`rebuild_menu()` vs variabel lokal; docstring di `daftar_kode_menu()` |
| VI | List & Tuple | `MENU_TUPLE` (tuple 12 menu awal, 5 kolom) → `MENU_AKTIF` (list of list dari `list(baris)`), `keranjang` = list 2D `[kode, nama, harga, jumlah]`, `append()`/`pop()`/`del`, `len()`, `index()` di `cari_indeks()`/`cari_indeks_menu()`, `sorted()`, indexing `[indeks][4]` untuk stok, `for` + `if kategori` untuk mengelompokkan menu |
| VII | Dictionary, set, try-except | `MENU`, `RIWAYAT`, `MEMBER`, `KATEGORI` (dictionary), akses `MENU[kode]`/`MEMBER.get(username)`, `.update()`, `.items()`, `.setdefault()`; `METODE_TUNAI`/`METODE_NON_TUNAI` (set) dengan union `\|` dan `in`; `try-except ValueError` di `minta_angka()`, `minta_harga_default()`, `minta_stok_default()`, dan `cari_indeks_menu()`; validasi kode via `masukan not in MENU` |

## Contoh alur singkat

```text
Pilih menu [0-7]: 6
Pilih [0-4]: 1
Nama: Budi Santoso
Username baru: budi
Password (minimal 4 karakter): 1234
Member budi berhasil dibuat.
Lanjut ke login...
Username: budi
Password: 1234
Login berhasil. Selamat datang, Budi Santoso!
Reward login Rp1.000. Total point Rp1.000.
Login hari ini: 1/3.
Waktu login: 29/11/2026 14:35.

Pilih [0-4]: 3
Nama          : Budi Santoso
Point         : Rp1.000
Login terakhir: 29/11/2026 14:35

Pilih [0-4]: 0

Pilih menu [0-7]: 1
Kode menu (N1-N6/M1-M6) atau 0 untuk selesai: N1
Jumlah (wajib angka): 2
Nasi Goreng x2 ditambahkan ke keranjang.
Kode menu (N1-N6/M1-M6) atau 0 untuk selesai: 0
Semua pesanan tersimpan.

Pilih menu [0-7]: 4
Kode menu yang bisa Anda edit: N1
Periksa pesanan Anda:
  1. Lanjut ke pembayaran
  2. Ubah jumlah pesanan
  3. Ganti menu yang salah pesan
  4. Hapus item
  5. Tambah pesanan lagi
  6. Batalkan checkout
Pilih [1-6]: 2            <- misal mau mengubah jumlah
Kode menu yang diubah jumlahnya [N1] atau 0 untuk batal: N1
Jumlah baru (wajib angka): 17
Nasi Goreng sekarang 17 porsi.
Pilih [1-6]: 1
Total bayar: Rp193.300
Pilih [1/2]: 1
Uang diterima: 200000
```

Subtotal setelah edit Rp204.000 → diskon 5% (Rp10.200) → point dipakai Rp500 (maksimal)
→ total Rp193.300 → kembalian Rp6.700 (ditampilkan di struk). Point tersisa Rp500 dan
stok Nasi Goreng berkurang 17 (dari 20 menjadi 3).

Contoh lain: N2 x10 (Rp120.000) + M1 x10 (Rp30.000) → subtotal Rp150.000 →
**tidak ada diskon**. Kalau ditambah M4 x5 (Rp50.000) sehingga subtotal Rp200.000
→ diskon 5% (Rp10.000).

Contoh stok: setelah N1 x2 masuk keranjang, mencoba menambah N1 sebanyak 19 ditolak
karena sisa yang boleh ditambah hanya 18 porsi.

Contoh admin singkat:

```text
Pilih menu [0-7]: 7
Username admin: admin
Password admin: admin123
Login admin berhasil.
Pilih [0-5]: 2

Kode menu saat ini:
  N1   | Nasi Goreng    | Rp12.000
  N2   | Mie Goreng     | Rp12.000
  ...  | ...            | ...
  M6   | Kopi           | Rp4.000

Kode menu baru: N7
Nama menu: Ayam Geprek
Harga: 13000
Kategori: 1. Makanan  2. Minuman
Pilih kategori [1/2]: 1
Stok awal: 20
Ayam Geprek (Makanan, stok 20) ditambahkan ke menu.
...
Pilih [0-5]: 3

==========================================================
                       DATA MENU
==========================================================
No  Kode  Nama            Harga      Kategori  Stok
----------------------------------------------------------
1   N1    Nasi Goreng     Rp12.000   Makanan   20
...  ...   ...             ...        ...       ...
13  N7    Ayam Geprek     Rp13.000   Makanan   20
==========================================================
Kode menu yang diubah (0 untuk batal): N7

Mengubah menu: Ayam Geprek
Tekan Enter jika tidak ingin diubah, ketik 0 untuk batal.
Nama [Ayam Geprek] (Enter=tetap, 0=batal):
Harga [13000] (Enter=tetap, 0=batal): 15000
Kategori: 1. Makanan  2. Minuman
Kategori [Makanan] (Enter=tetap, 0=batal):
Stok [20] (Enter=tetap, 0=batal), ketik 'habis' untuk stok 0:
Menu N7 diperbarui.
...
Pilih [0-5]: 5

                                      DATA MEMBER
======================================================================
Username     Nama               Point      Login  Login terakhir
----------------------------------------------------------------------
budi         Budi Santoso       Rp1.000    1      29/11/2026 14:35
======================================================================
```

Contoh validasi: mengetik `1` saat diminta kode ditolak, mengetik `dua` saat diminta
jumlah juga ditolak; program mengulang pertanyaan sampai input benar. Begitu pula kategori
admin hanya menerima `1` atau `2`, dan `0` pada menu ubah/hapus membatalkan proses.
