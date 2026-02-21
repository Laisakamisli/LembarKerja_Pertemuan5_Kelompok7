#if-elif-else
#menentukan kategori cuaca berdasarkan suhu

suhu = 40

if suhu >= 35:
    print("Cuaca sangat panas")
elif suhu >= 25:
    print("Cuaca hangat")
elif suhu >= 15:
    print("Cuaca sejuk")
else:
    print("Cuaca dingin")
  

#Nested if-else
#menentukan kelulusan beasiswa berdasarkan nilai dan penghasilan orang tua

nilai = 85
penghasilan_orang_tua = 1500000

if nilai >= 80:
    if penghasilan_orang_tua <= 2000000:
        print("Lolos beasiswa")
    else:
        print("Nilai cukup, tapi tidak lolos karena penghasilan orang tua tinggi")
else:
    print("Tidak lolos karena nilai kurang")   

    