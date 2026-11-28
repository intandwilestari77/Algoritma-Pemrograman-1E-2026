def hitung_nilai (nama, tugas, uts, uas):
    nilai_akhir = tugas * 0.3 + uts * 0.3 + uas * 0.4 
    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "C"
    else:
        grade = "D"

    if grade == "D":
        status = "Tidak Lulus"
    else:
        status = "Lulus"

    print("Nama:", nama)
    print("Nilai Tugas:", tugas)
    print("Nilai UTS:", uts)
    print("Nilai UAS:", uas)
    print("Nilai Akhir:", nilai_akhir)
    print("Grade:", grade)
    print("Status:", status)

nama = input("masukkan nama mahasiswa: ")
tugas = float(input("masukkan nilai tugas: "))
uts = float(input("masukkan nilai uts: "))
uas = float(input("masukkan nilai uas: "))

hitung_nilai(nama, tugas, uts, uas)