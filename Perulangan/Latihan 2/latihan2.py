import random

print("=== Program Menampilkan Bilangan Acak < 0.5 ===")

num = int(input("Masukkan jumlah n: "))

i = 0
while i < num:                     # perulangan while untuk menghitung jumlah data
    bilangan = random.random()    # menghasilkan bilangan acak antara 0 dan 1
    if bilangan < 0.5:            # hanya tampilkan jika lebih kecil dari 0.5
        print(bilangan)
        i += 1                    # tambah 1 hanya jika memenuhi syarat

