tugas = {}

while True:
    print("\n1. Tambah tugas")
    print("2. Tampilkan semua tugas")
    print("3. Tandai selesai")
    print("4. Hapus tugas")
    print("5. Jumlah selesai & belum")
    print("6. Keluar")
    pilih = input("Pilih menu: ")

    if pilih == "1":
        nama = input("Nama tugas: ")
        tugas[nama] = "Belum selesai"
        print("Tugas ditambahkan.")

    elif pilih == "2":
        if not tugas:
            print("Belum ada tugas.")
        else:
            for nama, status in tugas.items():
                print(f"- {nama}: {status}")

    elif pilih == "3":
        nama = input("Nama tugas: ")
        try:
            tugas[nama]
            tugas[nama] = "Selesai"
            print("Tugas ditandai selesai.")
        except KeyError:
            print("Tugas tidak ditemukan.")

    elif pilih == "4":
        nama = input("Nama tugas: ")
        try:
            del tugas[nama]
            print("Tugas dihapus.")
        except KeyError:
            print("Tugas tidak ditemukan.")

    elif pilih == "5":
        selesai = list(tugas.values()).count("Selesai")
        belum = len(tugas) - selesai
        print("Selesai:", selesai)
        print("Belum selesai:", belum)
        
    elif pilih == "6":
        break
    else:
        print("Menu tidak valid.")
        