# Input dari  user
tipe = input("Pilih tipe tiket (Reguler/VIP):")
member = input("Apakah Anda memiliki Kartu member? (Y/T):")

# Daftar Harga Tiket
harga = 50000 \
    if tipe == "reguler" \
    else 100000 \

# Cek User Punya Member
diskon = 0.2 \
    if member == "Y" \
    else 0 \

# Hitung Total Harga
total = harga - (harga * diskon)


# Tampilan
print("\n===== DETAIL PEMBELIAN =====")
print(f"Tipe tiket      :{tipe.capitalize()}")
print(f"Status member   :{'Ya' if member == 'Y' else 'Tidak'}")
print(f"Harga awal      :Rp{harga:,}")
print(f"Diskon          :{int(diskon * 100)}%")
print(f"Total bayar     :Rp{int(total):,}")
print("=============================")




