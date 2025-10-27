# Laporan Pratikum 2


## PENGATURAN SUHU
Program ini mensimulasikan sistem pengatur suhu dan kelembapan ruangan secara otomatis menggunakan bahasa Python.
Program berjalan dengan perulangan for i in range() dan struktur kondisi if-elif-else untuk menentukan apakah sistem perlu 
menyalakan pemanas, pendingin, pelembap,atau pengering.

### Alur Program
1. Membaca suhu dan kelembapan secara otomatis dari nilai minimum hingga maksimum.
2. Menggunakan logika kondisi untuk menentukan tindakan sistem.
4. Mengulangi pembacaan sensor secara terus menerus (loop otomatis).
5. Menampilkan waktu simulasi setiap pembacaan.
   
### Logika Utama
1. Jika suhu > standar → Hidupkan Pendingin
2. Jika suhu < standar → Hidupkan Pemanas
3. Jika kelembapan > standar → Hidupkan Pengering
4. Jika kelembapan < standar → Hidupkan Pelembap
5. Jika suhu/kelembapan mencapai batas maksimum → Sistem berhenti 5 detik, lalu mulai ulang.
   
### Struktur Program
Menggunakan:
1. for i in range() untuk perulangan suhu dan kelembapan.
2. if, elif, else untuk kondisi logika.
3. while True agar program berjalan berulang terus.



## PERULANGAN
### LATIHAN 1 
Program Latihan 1 ini digunakan untuk menampilkan pola kotak angka dengan menggunakan perulangan bertingkat (nested loop) pada Python.
Pengguna diminta memasukkan jumlah baris dan kolom, kemudian program mencetak angka berurutan dari 1 sampai jumlah kolom di setiap baris, 
sehingga membentuk pola kotak.

### Alur Program
1. Program meminta input jumlah baris dan kolom dari pengguna.
2. Menggunakan dua perulangan for:
     for i in range(1, baris + 1) → mengatur jumlah baris.
     for j in range(1, kolom + 1) → mengatur jumlah angka di setiap baris.
3. Setiap angka dicetak dengan jarak sejajar agar hasilnya rapi membentuk persegi.
4. Setelah satu baris selesai, program pindah ke baris berikutnya.

Contoh Hasil Program
Masukkan jumlah baris: 3
Masukkan jumlah kolom: 5

   1   2   3   4   5
   1   2   3   4   5
   1   2   3   4   5

### Kesimpulan
Program ini membantu memahami bagaimana struktur perulangan bertingkat bekerja dalam Python.
Dengan nested loop, kita dapat membuat berbagai pola seperti kotak angka, segitiga, atau piramida angka hanya dengan mengubah logika di dalam loop.


### LATIHAN 2 (Tampilkan n bilangan acak yang lebih kecil dari 0.5
Program ini digunakan untuk menampilkan sejumlah bilangan acak yang memiliki nilai kurang dari 0.5.
Program memanfaatkan modul random untuk menghasilkan bilangan acak dan perulangan while untuk mengontrol jumlah bilangan yang ditampilkan.

### Alur Program
1. Program menampilkan judul:
2. === Program Menampilkan Bilangan Acak < 0.5 ===
3. Pengguna diminta memasukkan nilai n, yaitu jumlah bilangan acak yang ingin ditampilkan.
4. Program menggunakan:
  a. random.random() untuk menghasilkan bilangan acak antara 0 dan 1.
  b. while i < num untuk mengulang hingga jumlah bilangan yang ditampilkan mencapai n.
Hanya bilangan yang kurang dari 0.5 yang akan ditampilkan ke layar.
Variabel penghitung i hanya bertambah jika bilangan memenuhi kondisi (< 0.5).

### Contoh Kode Program
import random

print("=== Program Menampilkan Bilangan Acak < 0.5 ===")

num = int(input("Masukkan jumlah n: "))

i = 0
while i < num:                     # perulangan while untuk menghitung jumlah data
    bilangan = random.random()    # menghasilkan bilangan acak antara 0 dan 1
    if bilangan < 0.5:            # hanya tampilkan jika lebih kecil dari 0.5
        print(bilangan)
        i += 1                    # tambah 1 hanya jika memenuhi syarat

### Contoh Hasil Program
=== Program Menampilkan Bilangan Acak < 0.5 ===
Masukkan jumlah n: 5
0.3726173830635494
0.06642288078209518
0.4428033649679348
0.13927553384710997
0.2291184367895277

### Kesimpulan
Program ini memperlihatkan bagaimana Python dapat digunakan untuk menghasilkan dan memfilter bilangan acak sesuai kondisi tertentu.
Konsep ini sering digunakan dalam simulasi, permainan, dan sistem pengujian otomatis yang melibatkan nilai acak dengan batasan tertentu.


## STRUKTUR KONDISI
#### LATIHAN MODUL PRATIKUM

### LATIHAN 1 (Membuat program menentukan nilai akhir)
Program Latihan 2 ini digunakan untuk mengurutkan sejumlah data angka yang dimasukkan oleh pengguna, 
kemudian menampilkan hasilnya secara berurutan dari nilai terkecil hingga terbesar.
Program ini membantu memahami cara penggunaan struktur kondisi (if) dan perulangan (for) untuk mengolah kumpulan data.

### Alur Program
1. Pengguna memasukkan jumlah data yang ingin diurutkan.
2. Program meminta pengguna menginput setiap angka satu per satu.
3. Data yang sudah dimasukkan disimpan dalam list.
4. Program menggunakan fungsi sort() atau logika perulangan untuk mengurutkan data dari kecil ke besar.
5. Hasil akhir ditampilkan ke layar.

### Contoh Kode Program
Program Mengurutkan Data
data = []

jumlah = int(input("Masukkan jumlah data: "))
for i in range(jumlah):
    angka = int(input(f"Data ke-{i+1}: "))
    data.append(angka)

data.sort()  # urutkan dari terkecil ke terbesar

print("\nData setelah diurutkan:")
for nilai in data:
    print(nilai, end=" ")

### Contoh Hasil Program
Masukkan jumlah data: 5
Data ke-1: 10
Data ke-2: 3
Data ke-3: 7
Data ke-4: 1
Data ke-5: 5

Data setelah diurutkan:
1 3 5 7 10

### Kesimpulan
Program ini menunjukkan bahwa dengan logika sederhana menggunakan loop dan kondisi, data numerik bisa diurutkan secara efisien.
Konsep ini menjadi dasar untuk memahami algoritma sorting yang lebih kompleks di tahap pembelajaran berikutnya.


### LATIHAN 2 (Membuat program menampilkan status gaji karyawan)
Program ini digunakan untuk menentukan kewajiban seseorang berdasarkan gaji, status keluarga, dan kepemilikan rumah.
Program menggunakan struktur kondisi bertingkat (if, elif, else) untuk memberikan keputusan logis berdasarkan input pengguna.

### Alur Program
Pengguna memasukkan:
1. Besar gaji
2. Status berkeluarga (Y untuk ya, T untuk tidak)
3. Status punya rumah (Y untuk ya, T untuk tidak`)
Program mengevaluasi:
1. Apakah gaji sudah di atas UMR (Rp3.000.000)
2. Jika ya, maka dicek:
3. Jika berkeluarga → Wajib ikut asuransi dan menabung pensiun.
4. Jika belum berkeluarga → Tidak wajib ikut asuransi.
5. Jika punya rumah → Wajib bayar pajak rumah.
6. Jika tidak punya rumah → Tidak wajib bayar pajak rumah.
7. Jika gaji di bawah UMR, maka akan muncul pesan “Gaji belum UMR”.

### Contoh Kode Program
gaji = int(input("Masukan gaji: "))
berkeluarga = (False, True)[input("Sudah berkeluarga? (Y/T): ") == "Y"]
punya_rumah = (False, True)[input("Punya rumah? (Y/T): ") == "Y"]

if gaji > 3000000:
    print("Gaji sudah diatas UMR")
    if berkeluarga:
        print("Wajib ikutan asuransi dan menabung untuk pensiun")
    else:
        print("Tidak perlu ikutan asuransi")

    if punya_rumah:
        print("Wajib bayar pajak rumah")
    else:
        print("Tidak wajib bayar pajak rumah")
else:
    print("Gaji belum UMR")

### Contoh Hasil Program
Masukan gaji: 4500000
Sudah berkeluarga? (Y/T): Y
Punya rumah? (Y/T): T

Gaji sudah diatas UMR
Wajib ikutan asuransi dan menabung untuk pensiun
Tidak wajib bayar pajak rumah

### Kesimpulan
Program ini membantu memahami penerapan struktur kondisi dalam menentukan keputusan otomatis berdasarkan data pengguna.
Konsep ini penting untuk membuat sistem logika seperti perhitungan pajak, kelayakan bantuan, atau keputusan administratif lainnya.


### LATIHAN 3
### Kasus 1 (Program Pemesanan Tiket Bioskop)
Program ini digunakan untuk menghitung total harga tiket bioskop berdasarkan jenis tiket dan status keanggotaan (member).
Program menggunakan struktur kondisi if-else untuk menentukan harga dasar dan diskon, kemudian menampilkan hasil perhitungan dengan format yang rapi.

### Alur Program
Pengguna memasukkan:
1. Tipe tiket yang diinginkan: Reguler atau VIP.
2. Status member: Y jika memiliki kartu member, T jika tidak.
Program menentukan harga tiket:
1. Reguler → Rp50.000
2. VIP → Rp100.000
Jika pengguna memiliki kartu member (Y), maka mendapatkan diskon 20%.
Program menghitung total harga setelah diskon:
  total = harga - (harga * diskon)
Hasil akhir ditampilkan dalam format struk pembelian.

### Contoh Kode Program
Input dari user
tipe = input("Pilih tipe tiket (Reguler/VIP): ")
member = input("Apakah Anda memiliki Kartu member? (Y/T): ")

Daftar Harga Tiket
harga = 50000 if tipe.lower() == "reguler" else 100000

Cek User Punya Member
diskon = 0.2 if member == "Y" else 0

Hitung Total Harga
total = harga - (harga * diskon)

Tampilan
print("\n===== DETAIL PEMBELIAN =====")
print(f"Tipe tiket      : {tipe.capitalize()}")
print(f"Status member   : {'Ya' if member == 'Y' else 'Tidak'}")
print(f"Harga awal      : Rp{harga:,}")
print(f"Diskon          : {int(diskon * 100)}%")
print(f"Total bayar     : Rp{int(total):,}")
print("=============================")

### Contoh Hasil Program
Pilih tipe tiket (Reguler/VIP): VIP
Apakah Anda memiliki Kartu member? (Y/T): Y

===== DETAIL PEMBELIAN =====
Tipe tiket      : VIP
Status member   : Ya
Harga awal      : Rp100,000
Diskon          : 20%
Total bayar     : Rp80,000
=============================

### Kesimpulan
Program ini mengajarkan dasar pengambilan keputusan dalam pemrograman, seperti pemberian diskon dan pemilihan harga berdasarkan input pengguna.
Konsep ini dapat diterapkan pada sistem kasir, pemesanan tiket, atau aplikasi transaksi sederhana.

### Kasus 2 (Program Kalkulator Sederhana)
Program ini merupakan kalkulator sederhana yang dapat melakukan operasi aritmatika dasar seperti penjumlahan (+), pengurangan (-), perkalian (*), dan pembagian (/).
Program menggunakan struktur kondisi if-elif-else untuk menentukan jenis operasi berdasarkan operator yang dimasukkan oleh pengguna.

### Alur Program
1. Program menampilkan judul:
2. === Kalkulator Sederhana ===
3. Pengguna memasukkan:
4. Angka pertama
5. Operator (+, -, *, /)
6. Angka kedua
7. Program memeriksa operator yang dipilih:
      a. Jika + → melakukan penjumlahan
      b. Jika - → melakukan pengurangan
      c. Jika * → melakukan perkalian
      d. Jika / → melakukan pembagian (dengan pengecekan agar tidak membagi dengan nol)
      e. Jika operator tidak valid, maka muncul pesan “Operator tidak valid”.
Hasil perhitungan ditampilkan di layar.

### Contoh Kode Program
print("=== Kalkulator Sederhana ===")

angka1 = int(input("Masukkan angka pertama: "))
operator = input("Masukkan operator (+, -, *, /): ")
angka2 = int(input("Masukkan angka kedua: "))

if operator == "+":
    hasil = angka1 + angka2
elif operator == "-":
    hasil = angka1 - angka2
elif operator == "*":
    hasil = angka1 * angka2
elif operator == "/":
    if angka2 != 0:
        hasil = angka1 / angka2
    else:
        hasil = "Eror! Tidak bisa dibagi dengan nol."
else:
    hasil = "Operator tidak valid"

print("\n==== HASIL PERHITUNGAN ====")
print(f"{angka1} {operator} {angka2} = {hasil}")
print("====================")

### Contoh Hasil Program
=== Kalkulator Sederhana ===
Masukkan angka pertama: 10
Masukkan operator (+, -, *, /): *
Masukkan angka kedua: 5

==== HASIL PERHITUNGAN ====
10 * 5 = 50
====================

### Kesimpulan
Program ini mengajarkan cara membuat sistem pengambilan keputusan sederhana untuk menyelesaikan perhitungan matematika dasar.
Konsep ini menjadi dasar untuk membangun aplikasi kalkulator yang lebih kompleks di masa mendatang.



## STRUKTUR KONDISI
### LATIHAN PPT

### LATIHAN 1 (Menentukan Bilangan terbesar)
Program ini digunakan untuk menentukan bilangan terbesar dari empat bilangan yang dimasukkan oleh pengguna.
Program menggunakan struktur kondisi if bertingkat untuk membandingkan setiap bilangan satu per satu dan menemukan nilai terbesar di antaranya.

### Alur Program
1. Program menampilkan judul:
2. === Menentukan Bilangan Terbesar ===
3. Pengguna memasukkan empat bilangan bulat (a, b, c, d).
4. Program mengasumsikan bahwa bilangan pertama (a) adalah yang terbesar sementara.
5. Menggunakan serangkaian kondisi if:
       a. Jika b lebih besar dari terbesar, maka terbesar = b
       b. Jika c lebih besar dari terbesar, maka terbesar = c
       c. Jika d lebih besar dari terbesar, maka terbesar = d
Setelah semua kondisi dicek, program menampilkan hasil bilangan terbesar.

### Contoh Kode Program
print("=== Menentukan Bilangan Terbesar ===")

Input 4 bilangan dari user
a = int(input("Masukkan bilangan pertama: "))
b = int(input("Masukakan bilangan kedua: "))
c = int(input("Masukkan bilangan ketiga: "))
d = int(input("Masukkan bilangan keempat: "))

Tentukan bilangan terbesar menggunakan if
terbesar = a  # misalkan a terbesar

if b > terbesar:
    terbesar = b
if c > terbesar:
    terbesar = c
if d > terbesar:
    terbesar = d

print("\nBilangan terbesar adalah:", terbesar)

### Contoh Hasil Program
=== Menentukan Bilangan Terbesar ===
Masukkan bilangan pertama: 25
Masukakan bilangan kedua: 18
Masukkan bilangan ketiga: 42
Masukkan bilangan keempat: 33

Bilangan terbesar adalah: 42

### Kesimpulan
Program ini memperlihatkan bagaimana struktur percabangan logika sederhana digunakan untuk menentukan nilai terbesar di antara beberapa bilangan.
Konsep ini menjadi dasar untuk memahami algoritma pencarian maksimum pada data yang lebih besar.

### LATIHAN 2 (Mengurutkan Data)
Program ini digunakan untuk mengurutkan tiga bilangan dari terkecil ke terbesar tanpa menggunakan perulangan.
Proses pengurutan dilakukan menggunakan struktur kondisi if dan teknik pertukaran nilai (swap).

### Alur Program
1. Program menampilkan judul:
2. === Program Mengurutkan 3 Bilangan ===
3. Pengguna memasukkan tiga bilangan bulat: a, b, dan c.
4. Program melakukan perbandingan berurutan:
      a. Jika a > b, maka nilai a dan b ditukar.
      b. Jika a > c, maka nilai a dan c ditukar.
      c. Jika b > c, maka nilai b dan c ditukar.
Setelah semua kondisi selesai diperiksa, program menampilkan hasil urutan bilangan dari terkecil ke terbesar.

### Contoh Kode Program
print("=== Program Mengurutkan 3 Bilangan ===")

Input 3 bilangan
a = int(input("Masukkan bilangan pertama: "))
b = int(input("Masukkan bilangan kedua: "))
c = int(input("Masukkan bilangan ketiga: "))

Mengurutkan menggunakan if (tanpa for)
if a > b:
    a, b = b, a
if a > c:
    a, c = c, a
if b > c:
    b, c = c, b

Tampilkan hasil urutan
print("\nUrutan bilangan dari terkecil ke terbesar:")
print(a, b, c)

### Contoh Hasil Program
=== Program Mengurutkan 3 Bilangan ===
Masukkan bilangan pertama: 42
Masukkan bilangan kedua: 15
Masukkan bilangan ketiga: 30

Urutan bilangan dari terkecil ke terbesar:
15 30 42

### Kesimpulan
Program ini menunjukkan bahwa proses pengurutan sederhana dapat dilakukan hanya dengan logika kondisi dan pertukaran variabel.
Konsep ini merupakan dasar dari berbagai algoritma pengurutan (sorting) yang lebih kompleks seperti bubble sort atau selection sort.


