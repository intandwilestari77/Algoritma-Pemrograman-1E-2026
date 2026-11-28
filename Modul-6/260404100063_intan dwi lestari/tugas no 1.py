daftar = []
while True:
    n = input("Nama: ")
    if n.strip().lower() == "selesai":
        break
    daftar.append(n)
 
for n in daftar:
    if n == "admin" or len(n) < 4:
        print(n, "tidak valid")

p = input("Nama penyusup: ")
try:
    daftar.remove(p)
except ValueError:
    print("Nama tidak ada")
print(daftar)
