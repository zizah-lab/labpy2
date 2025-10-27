# Program Nested Loop - Pola Kotak Angka

baris = int(input("Masukkan jumlah baris: "))
kolom = int(input("Masukkan jumlah kolom: "))

for i in range(1, baris + 1):       # loop baris
    for j in range(1, kolom + 1):   # loop kolom
        print(f"{j:4}", end="")    # cetak angka per kolom
    print()