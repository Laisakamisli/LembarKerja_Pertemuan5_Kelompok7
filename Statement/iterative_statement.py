# Menggunakan for (jumlah sudah pasti 3 kali)
# for i in range(3):
#  print("Perulangan ke-", i)

# #for tanggal lahir anggota kelompok 7
# print("Tanggal lahir Anggota Kelompok 7: ")
# Nama = ["Abyan", "Laisa", "Arni", "Alam"]
# TanggalLahir = [12, 25, 31, 15]

# cari_nama = input("Masukkan nama yang ingin dicari: ")
# for i in range(len(Nama)):
#     if Nama[i].lower() == cari_nama.lower():
#         print(f"{Nama[i]} lahir tanggal {TanggalLahir[i]}")
#         break
# else:
#     print(f"{cari_nama} tidak ditemukan dalam daftar.")

# Menggunakan while (jumlah belum pasti, tergantung kondisi)
password = input("Buat password (min 6 karakter): ")  

while len(password) < 6:  # Akan terus loop selama password < 6 karakter
     print(f"Password Anda ({password}) hanya {len(password)} karakter")
     password = input("Buat ULANG password (min 6 karakter): ")
    
print(f"\nPassword diterima! Password Anda: {password}")
print(f"Panjang password: {len(password)} karakter")

# Menggunakan break (untuk keluar dari loop lebih awal)
# for i in range(12):
#  if i == 12:
#       break
#  i += 1
#  print(i)