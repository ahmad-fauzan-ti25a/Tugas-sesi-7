# input
total_belanja = int(input("Masukkan total belanja: "))
ongkir = int(input("Masukkan ongkir: "))
status_member = input("Member premium? (ya/tidak): ")
hari = input("Masukkan hari: ")

# =======================
# HITUNG DISKON ONGKIR
# =======================
if total_belanja >= 400000:
    diskon_ongkir = 1.0
elif total_belanja >= 250000:
    diskon_ongkir = 0.75
elif total_belanja >= 150000:
    diskon_ongkir = 0.5
else:
    diskon_ongkir = 0

ongkir_setelah_diskon = ongkir - (ongkir * diskon_ongkir)

# =======================
# HITUNG CASHBACK DASAR
# =======================
if total_belanja >= 300000:
    cashback = 0.10
elif total_belanja >= 200000:
    cashback = 0.07
elif total_belanja >= 100000:
    cashback = 0.05
else:
    cashback = 0

# =======================
# TAMBAHAN CASHBACK
# =======================
if status_member.lower() == "ya":
    cashback += 0.05

if hari.lower() == "sabtu":
    cashback += 0.03

# =======================
# BATAS MAKSIMAL CASHBACK
# =======================
if cashback > 0.15:
    cashback = 0.15

# =======================
# HITUNG TOTAL CASHBACK
# =======================
jumlah_cashback = total_belanja * cashback

# =======================
# OUTPUT
# =======================
print("\n=== HASIL ===")
print("Ongkir setelah diskon:", ongkir_setelah_diskon)
print("Persentase cashback:", cashback * 100, "%")
print("Jumlah cashback:", jumlah_cashback)
