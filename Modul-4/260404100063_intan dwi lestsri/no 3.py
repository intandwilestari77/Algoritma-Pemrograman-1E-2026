#masukkan jumlah baris (n untuk jumlah baris)
n = int(input("Masukkan n: "))  

#loop luar (i= nomor baris)
for i in range(1, n + 1):                #untuk mengatur baris
    for j in range(1, i + 1):            # membuat angka naik: 1 - i
        print(j, end=" ")                #agar angka rapi tidak turun baris
    for s in range(2 * (n - i) + 1):     # spasi tengah (lancip di bawah)
        print(" ", end=" ")
    for j in range(i, 0, -1):            # pola kanan (cermin): i..1
        print(j, end=" ")
    print()                              #untuk pindah baris

