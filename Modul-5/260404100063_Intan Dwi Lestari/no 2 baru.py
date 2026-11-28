def cek_palindrom (kata):
    kata = kata.lower()
    return kata == kata[::-1]

kata = input("masukkan kata: ")
hasil = cek_palindrom(kata)

print(hasil)
if hasil:
    print("kata", kata, "adalah palindrom")
else:
    print("kata", kata, "bukan palindrom")
