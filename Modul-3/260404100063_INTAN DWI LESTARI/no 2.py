n = int(input("n: "))
while n < 2 or n > 15:
    n = int(input("n: "))

naik = ""
kanan = ""

for i in range(1, 2*n):
    if i <= n:
        puncak = i
        naik = naik + str(i % 10)
        if i > 1:
            kanan = str((i - 1) % 10) + kanan
    else:
        puncak = 2*n - i
        naik = naik[:-1]
        kanan = kanan[1:]

    print(" " * (n - puncak) + naik + kanan)
    