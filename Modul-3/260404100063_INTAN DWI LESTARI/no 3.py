jumlah = 10

jumlah_A = 0
jumlah_B = 0
jumlah_C = 0
jumlah_D = 0
jumlah_E = 0
total = 0

for i in range(jumlah):
    nama = input("nama: ")
    tugas = float(input("nilai tugas: "))
    uts = float(input("nilai uts: "))
    uas = float(input("nilai uas: "))

    nilai_akhir = tugas*0.3 + uts*0.3 + uas*0.4

    if nilai_akhir >= 85:
        kategori = "A"
        jumlah_A += 1
    elif nilai_akhir >= 75:
        kategori = "B"
        jumlah_B += 1
    elif nilai_akhir >= 65:
        kategori = "C"
        jumlah_C += 1
    elif nilai_akhir >= 50:
        kategori = "D"
        jumlah_D += 1
    else:
        kategori = "E"
        jumlah_E += 1

    print(nama, tugas, uts, uas, nilai_akhir, kategori)

    total += nilai_akhir

    if i == 0 or nilai_akhir > tertinggi:
        tertinggi = nilai_akhir
        nama_tertinggi = nama
    if i == 0 or nilai_akhir < terendah:
        terendah = nilai_akhir
        nama_terendah = nama

print("Jumlah A:", jumlah_A)
print("Jumlah B:", jumlah_B)
print("Jumlah C:", jumlah_C)
print("Jumlah D:", jumlah_D)
print("Jumlah E:", jumlah_E)
print("Tertinggi:", tertinggi, nama_tertinggi)
print("Terendah:", terendah, nama_terendah)
print("Rata-rata:", total / jumlah)