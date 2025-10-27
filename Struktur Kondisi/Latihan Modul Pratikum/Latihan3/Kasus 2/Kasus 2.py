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
