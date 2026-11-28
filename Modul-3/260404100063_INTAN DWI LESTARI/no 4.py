penuh = 0
sebagian = 0

for i in range(10):
    nama = input("nama: ")
    ipk = float(input("IPK: "))
    gaji = int(input("penghasilan orang tua: "))

    if ipk < 3.00:
        print(nama, "- tidak memenuhi syarat")
        continue

    if gaji <= 3000000:
        print(nama, "- beasiswa penuh")
        penuh += 1
    elif gaji <= 5000000:
        print(nama, "- beasiswa sebagian")
        sebagian += 1
    else:
        print(nama, "- tidak mendapat beasiswa")

    if penuh == 3:
        print("Kuota beasiswa penuh sudah terpenuhi")
        break

print("Beasiswa penuh:", penuh)
print("Beasiswa sebagian:", sebagian)
