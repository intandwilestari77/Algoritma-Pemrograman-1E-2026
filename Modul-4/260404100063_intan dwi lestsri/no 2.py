total = 0
gaji_pokok = 100000

for hari in range(1, 8):
    print(f"\nHari ke-{hari}")

    lembur = int(input("Jam lembur: "))
    while lembur <= 0 or lembur in (5, 7):
        print("Jam lembur tidak sesuai ketentuan!")
        lembur = int(input("Masukkan ulang jam lembur: "))

    if lembur > 8:
        print("Jumlah lembur melebihi batas yang ditentukan!")
        upah_lembur = 0
    elif lembur <= 3:
        upah_lembur = lembur * 25000
    elif lembur == 4:
        upah_lembur = 100000
    elif lembur == 6:
        upah_lembur = 200000
    else:
        upah_lembur = 300000

    malam = input("Shift malam? (y/n): ")
    bonus = 50000 if malam == "y" else 0

    total += gaji_pokok + upah_lembur + bonus

print(f"\nTotal gaji mingguan: Rp{total}")