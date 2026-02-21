# Terminal Statment
# Break statement
for i in range(12):
    if i == 1:
       break
    print(i)

# Continue statement
for i in range(31):
    if i == 5:
        continue
    print(i)

# pass statement
tanggal = 15
bulan = 12

if tanggal == 15 and bulan == 12:
    pass
else: 
    print("Hari ini bukan tanggal 15 desember")
print("Program selesai")

# Return Statement 
def cek_tanggal(tanggal, bulan):
    if tanggal == 15 and bulan == 9:
        return "tanggal lahir cocok"
    else:
        return "tanggal lahir tidak cocok"
hasil = cek_tanggal(15, 9)
print(hasil)
