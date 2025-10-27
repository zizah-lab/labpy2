print("=== Menentukan Bilangan Terbesar ===")

# Input 4 bilangan dari user
a = int(input("Masukkan bilangan pertama: "))
b = int(input("Masukakan bilangan kedua: "))
c = int(input("Masukkan bilangan ketiga: "))
d = int(input("Masukkan bilangan keempat: "))

# Tentukan bilangan terbesar menggunakan if
terbesar = a # misalkan a terbesar

if b > terbesar :
    terbesar = b
if c > terbesar :
    terbesar = c
if d > terbesar :
    terbesar = d

print("\nBilangan terbesar adalah:", terbesar)
