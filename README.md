# Warung Rasa Nusantara — CLI Pemesanan Makanan & Minuman

> **Brand:** Warung Rasa Nusantara  
> **Tagline:** Rasa Rumah, Harga Ramah

Program Python berbasis command-line interface (CLI) untuk memesan makanan dan minuman.
Dibuat untuk tugas **Algoritma & Dasar Pemrograman** dengan syarat: memakai perintah
dari ketujuh modul materi sekaligus.

## Menjalankan

```bash
python pemesanan_makanan_minuman.py
```

Tidak memerlukan library pihak ketiga **dan tidak memakai `import` sama sekali**.
Pembersihan layar serta batas login dibuat memakai perintah Python dasar saja.

## Menu dan harga

| Kode | Nama         | Harga    | Kategori |
|------|--------------|----------|----------|
| N1   | Nasi Goreng  | Rp12.000 | Makanan  |
| N2   | Mie Goreng   | Rp12.000 | Makanan  |
| N3   | Pecel Ayam   | Rp10.000 | Makanan  |
| N4   | Soto Ayam    | Rp10.000 | Makanan  |
| N5   | Rawon        | Rp15.000 | Makanan  |
| N6   | Sate         | Rp20.000 | Makanan  |
| M1   | Es Teh       | Rp3.000  | Minuman  |
| M2   | Es Jeruk     | Rp5.000  | Minuman  |
| M3   | Air Mineral  | Rp4.000  | Minuman  |
| M4   | Es Campur    | Rp10.000 | Minuman  |
| M5   | Es Milo      | Rp5.000  | Minuman  |
| M6   | Kopi         | Rp4.000  | Minuman  |

Daftar awal ada di `MENU_TUPLE`, lalu disalin ke `MENU_AKTIF` yang bisa diubah lewat
**menu admin**. Kode makanan awal `N1`–`N6`, kode minuman awal `M1`–`M6`; admin bisa
menambah kode lain asal diawali huruf.

Metode pembayaran: **cash** (tunai) atau **qris / tf** (transfer, cukup konfirmasi `SUDAH`).
Saat pembayaran hanya ditampilkan **total bayar**; kembalian cash dicantumkan di struk.

## Fitur

- **Lihat menu + tambah pesanan digabung** dalam satu sesi. Setelah user menekan Enter,
  layar lama dihapus lalu ditampilkan ulang menu + **"PESANAN ANDA SEJAK INI"** yang sudah
  bertambah (dari 1 menu menjadi 2 menu, dst.). Jadi yang "terhapus" hanya tampilan lamanya,
  bukan datanya. Ketik `0` untuk menyimpan semua pesanan.
- Menu awal berisi **12 item** (6 makanan + 6 minuman). Tampilan dikelompokkan otomatis
  berdasarkan kolom `kategori`, jadi menambah menu tidak perlu mengubah angka slicing.
- **Admin (menu 7):** login dengan username `admin` dan password `admin123`. Isinya:
  **1** lihat semua menu, **2** tambah menu, **3** ubah menu, **4** hapus menu, dan
  **5** lihat semua member yang sudah mendaftar (username, nama, point, total login).
  Kolom yang bisa diubah: kode saat tambah; nama, harga, dan kategori saat ubah.
  Kode harus diawali huruf dan tidak boleh duplikat; harga wajib angka lebih dari 0;
  kategori hanya `Makanan` atau `Minuman`.
  Sebelum memasukkan kode pada menu **2/3/4**, program otomatis menampilkan daftar
  **kode + nama + harga** menu saat ini (`tampilkan_kode_menu_admin()`). Daftar ini
  juga muncul lagi kalau kode duplikat atau kode tidak ditemukan.
- Perubahan admin langsung dipakai pemesanan karena `MENU_AKTIF` dibangun ulang menjadi
  dictionary `MENU` oleh `rebuild_menu()`. Data masih sementara di memori, jadi kembali
  ke nol saat program ditutup.
- Validasi ketat: saat diminta kode, angka biasa ditolak (kecuali `0`); saat diminta
  jumlah, huruf ditolak. Kode salah atau jumlah ≤ 0 juga ditolak.
- **Menu hapus (menu 3)** adalah sesi berulang seperti pemesanan: menampilkan hanya
  baris pesanan yang dipilih (nomor + kode), user ketik **nomor baris** untuk menghapus,
  layar di-refresh dengan sisa pesanan, dan diulang sampai ketik `0` untuk selesai.
- **Menu edit saat checkout** (tidak perlu memesan dari awal): ubah jumlah, ganti menu
  yang salah pesan, hapus item, tambah pesanan lagi, atau batalkan. Setiap baris pesanan
  menampilkan **kode menu**, dan promp pengeditan juga mencantumkan kode yang tersedia,
  jadi user tidak bingung harus mengetik apa. Subtotal, diskon, dan total dihitung ulang
  setelah edit.
- **Diskon bertingkat dari total belanja** (tidak tergantung jenis/jumlah porsi):

  | Subtotal | Diskon |
  |---|---:|
  | `< Rp200.000` | 0% |
  | `≥ Rp200.000` | 5% |
  | `≥ Rp500.000` | 10% |
  | `≥ Rp1.000.000` | 15% |

  Yang dipakai **persentase tertinggi yang memenuhi**, tidak dijumlahkan.
  **Tidak ada biaya admin.**
- **Member (menu 6):** daftar member baru, login, lihat profil, dan logout.
  Saat daftar diisi **nama**, username, dan password. Setelah daftar berhasil, program
  **langsung lanjut ke login** (menu 2).
- Setiap **login berhasil** member mendapat **1.000 point**, maksimal **3 kali login
  per sesi program**. Karena program tidak memakai `import`, "hari" di sini diwakili oleh
  satu kali menjalankan program. Login ke-4 dalam sesi yang sama ditolak dan tidak memberi
  point; hitungannya direset saat program dijalankan ulang.
- **Lihat profil (menu 3)** menampilkan **Nama** dan **Point** yang sudah dikumpulkan.
  Jika belum login, isinya kosong (`-`) dan ada pengingat untuk login dulu.
- Saat checkout, point yang dipakai **maksimal Rp500 per transaksi**. Kalau tidak punya
  point, tidak ada potongan point. Baris `Point dipakai` tampil di struk, dan point
  baru dikurangi setelah pembayaran berhasil.
- Data member dan point disimpan sementara di dictionary `MEMBER` (berjalan saat program
  aktif saja, belum tersimpan ke file).
- Kembalian per pecahan (Rp50.000 s.d. Rp500) ditampilkan **di struk**, bukan saat bayar.
- Struk dicetak setelah pembayaran berhasil. Jika uang tunai kurang, program meminta
  uang lagi sampai cukup, jadi struk belum muncul pada kondisi tersebut.
- Struk ditata berkolom dan menampilkan **Total porsi** serta **Point dipakai**, dan riwayat
  transaksi bisa dilihat saja.
- **Layar dibersihkan tanpa `import`**, cukup dengan `print("\n" * 40)` di
  `bersihkan_layar()`—dipanggil di **tiap putaran sesi pemilihan** (setelah Enter) dan
  tiap putaran menu edit checkout. Ini hanya menggeser tampilan ke bawah, **tidak**
  menghapus/mengulang `keranjang`, `RIWAYAT`, `MEMBER`, atau `nomor`. Di luar sesi pemilihan,
  program menunggu Enter (`jeda()`) agar hasil/struk sempat dibaca.

## Pemetaan ke 7 modul

| Modul | Materi | Bukti penggunaan di program |
|---|---|---|
| I | Operator aritmatika & tipe data | `harga * jumlah`, `subtotal + ...`, `total - diskon - point`, `min(point, 500, sisa)`, `subtotal / jumlah`, `subtotal * 5 // 100` (diskon), `sisa // nilai`, `sisa % nilai`, konstanta `REWARD_LOGIN`/`MAKS_POINT_TRANSAKSI`/`BATAS_LOGIN_HARIAN`/`ADMIN_PASSWORD`, variabel `rupiah` (float/int/string) |
| II | Penyeleksian kondisi | `if-elif-else` di `hitung_diskon()`; validasi `if` di `daftar_member()`/`login_member()`; pembatasan `login_hari_ini >= BATAS_LOGIN_HARIAN`; validasi admin `username != ADMIN_USER or password != ADMIN_PASSWORD`; if bersarang di `pilih_metode()`, `checkout()`, dan `main()`; ternary di `checkout()` |
| III | Perulangan | `for` di `tampilkan_menu()`/`hitung_subtotal()`; `while` di `pilih_pesanan()`, menu edit `checkout()`, `main()`, `pilih_metode()`, `menu_member()`, `menu_admin()`, dan validasi `tambah_menu_admin()`; `break` saat user ketik `0`, lanjut bayar, uang cukup, kode admin valid, & keluar program; `continue` pada input salah dan saat hapus masih berlanjut |
| IV | Pola & struktur perulangan | `nested loop` di `pilih_metode()` (`while` di dalam `while`), serta struk disusun berkolom memakai `ljust()`/`rjust()` |
| V | Fungsi | `def` + `return` pada semua fungsi; `lambda rupiah`; fungsi rekursif `total_porsi()`; fungsi CRUD admin (`admin_login()`, `tambah_menu_admin()`, `ubah_menu_admin()`, `hapus_menu_admin()`); variabel global `NAMA_WARUNG`, `SLOGAN`, `RIWAYAT`, `MEMBER`, `MEMBER_LOGIN`, `MENU` dengan `global` di `login_member()`/`logout_member()`/`rebuild_menu()` vs variabel lokal |
| VI | List & Tuple | `MENU_TUPLE` (tuple 12 menu awal) → `MENU_AKTIF` (list of list, hasil `list(baris)`), `keranjang` = list 2D `[kode, nama, harga, jumlah]`, `append()` di `tambah_menu_admin()`, `len()`, perulangan `for` + `if kategori` untuk mengelompokkan menu, `index()` di `cari_indeks()`/`cari_indeks_menu()`, `pop()`, `del` di `hapus_menu_admin()`, indexing `[indeks][3]` di `ubah_jumlah()` |
| VII | Dictionary, set, try-except | `MENU`, `RIWAYAT`, `MEMBER` (dictionary), akses `MENU[kode]`/`MEMBER.get(username)`, `.update()`, `.items()`; `METODE_TUNAI`/`METODE_NON_TUNAI` (set) dengan union `|` dan `in`; `try-except ValueError` di `minta_angka()`, `minta_harga_default()`, dan `cari_indeks_menu()`; validasi kode via `masukan not in MENU`; set juga dipakai di `minta_kategori()`/`minta_kategori_default()` |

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

Pilih [0-4]: 3
Nama  : Budi Santoso
Point : Rp1.000

Pilih [0-4]: 0

Pilih menu [0-7]: 1
Kode menu (N1-N6/M1-M6) atau 0 untuk selesai: N1
Jumlah (wajib angka): 2
PESANAN ANDA SEJAK INI:
  1. [N1] Nasi Goreng    x2   Rp24.000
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
Jumlah baru: 17
Pilih [1-6]: 1
Total bayar: Rp193.300
Pilih [1/2]: 1
Uang diterima: 200000
```

Subtotal setelah edit Rp204.000 → diskon 5% (Rp10.200) → point dipakai Rp500 (maksimal)
→ total Rp193.300 → kembalian Rp6.700 (ditampilkan di struk). Point tersisa Rp500.

Contoh lain: N2 x10 (Rp120.000) + M1 x10 (Rp30.000) → subtotal Rp150.000 →
**tidak ada diskon**. Kalau ditambah M4 x5 (Rp50.000) sehingga subtotal Rp200.000
→ diskon 5% (Rp10.000).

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
Kategori (Makanan/Minuman): Makanan
Ayam Geprek ditambahkan ke menu.
...
Pilih [0-5]: 5

                   DATA MEMBER
==================================================
Username     Nama               Point      Login
--------------------------------------------------
budi         Budi Santoso       Rp1.000    1
==================================================
```

Contoh validasi: mengetik `1` saat diminta kode ditolak, mengetik `dua` saat diminta
jumlah juga ditolak; program akan mengulang pertanyaan sampai input benar.
