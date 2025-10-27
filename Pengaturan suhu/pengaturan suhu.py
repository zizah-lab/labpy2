# === Inisialisasi Standar ===
SS      = 24    # Suhu Standar (°C)
TSmin   = 20    # Toleransi Suhu minimum
TSmax   = 27    #Toleransi Suhu maximum

SK      = 40    # Kelembapan Standar (%)
TKmin   = 20    # Toleransi Kelembapan minimum
TKmax   = 60    # Toleransi Kelembapan maximum

print("=== PENGATURAN SUHU DAN KELEMBAPAN ===")

# Perulangan untuk suhu dari 20°C sampai 29°C
for suhu in range(20, 30):
    print(f"\nSuhu ruangan sekarang: {suhu}°C")

    # Struktur kondisi suhu
    if suhu > SS:
        print(" Suhu lebih tinggi dari standar → HIDUPKAN PENDINGIN")
    elif suhu < SS:
        print(" Suhu lebih rendah dari standar → HIDUPKAN PEMANAS")
    else:
        print(" Suhu sesuai standar → MATIKAN PENDINGIN & PEMANAS")

# Garis pembatas antar bagian
print("\n------------------------------------------")

# Perulangan untuk kelembapan dari 30% sampai 49%
for kelembapan in range(30, 50):
    print(f"\nKelembapan ruangan sekarang: {kelembapan}%")

    # Struktur kondisi kelembapan
    if kelembapan > SK:
        print(" Kelembapan lebih tinggi dari standar → HIDUPKAN PENGERING")
    elif kelembapan < SK:
        print(" Kelembapan lebih rendah dari standar → HIDUPKAN PELEMBAP")
    else:
        print(" Kelembapan sesuai standar → MATIKAN PENGERING & PELEMBAP")

print("\nPemantauan selesai ")
