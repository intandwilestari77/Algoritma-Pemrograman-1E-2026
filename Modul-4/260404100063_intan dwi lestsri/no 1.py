baris = int(input("Jumlah baris lampu: "))
per_baris = int(input("Jumlah lampu per baris: "))

for b in range(1, baris + 1):
    print(f"Baris {b}")
    for lampu in range(1, per_baris + 1):
        if lampu % 3 == 0:
            print(f"   Lampu {lampu}: mengalami gangguan")
        else:
            print(f"   Lampu {lampu}: berfungsi normal")

print("\nPeriksa sumber listrik utama taman.")
