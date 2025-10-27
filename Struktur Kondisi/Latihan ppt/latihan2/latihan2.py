print("=== Program Mengurutkan 3 Bilangan ===")

# Input 3 bilangan
a = int(input("Masukkan bilangan pertama: "))
b = int(input("Masukkan bilangan kedua: "))
c = int(input("Masukkan bilangan ketiga: "))

# Mengurutkan menggunakan if (tanpa for)
if a > b:
    a, b = b, a
if a > c:
    a, c = c, a
if b > c:
    b, c = c, b

# Tampilkan hasil urutan
print("\nUrutan bilangan dari terkecil ke terbesar:")
print(a, b, c)
