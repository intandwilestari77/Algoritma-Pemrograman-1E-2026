playlist = {}

while True:
    print("\n1. Buat playlist")
    print("2. Tambah lagu")
    print("3. Tampilkan semua playlist")
    print("4. Cari lagu")
    print("5. Hapus lagu")
    print("6. Hapus playlist")
    print("7. Keluar")
    pilih = input("Pilih menu: ")

    if pilih == "1":
        nama = input("Nama playlist: ")
        if nama in playlist:
            print("Playlist sudah ada.")
        else:
            playlist[nama] = {}
            print("Playlist dibuat.")

    elif pilih == "2":
        nama = input("Nama playlist: ")
        judul = input("Judul lagu: ")
        penyanyi = input("Penyanyi: ")
        try:
            playlist[nama][judul] = penyanyi
            print("Lagu ditambahkan.")
        except KeyError:
            print("Playlist tidak ditemukan.")

    elif pilih == "3":
        if not playlist:
            print("Belum ada playlist.")
        else:
            for nama, lagu in playlist.items():
                print(f"\nPlaylist: {nama}")
                if not lagu:
                    print("  (kosong)")
                for judul, penyanyi in lagu.items():
                    print(f"  - {judul} ({penyanyi})")

    elif pilih == "4":
        cari = input("Judul lagu: ")
        ketemu = False
        for nama, lagu in playlist.items():
            if cari in lagu:
                print(f"Ada di playlist {nama}, penyanyi: {lagu[cari]}")
                ketemu = True
        if not ketemu:
            print("Lagu tidak ditemukan.")

    elif pilih == "5":
        nama = input("Nama playlist: ")
        judul = input("Judul lagu: ")
        try:
            del playlist[nama][judul]
            print("Lagu dihapus.")
        except KeyError:
            print("Playlist atau lagu tidak ditemukan.")
            
    elif pilih == "6":
        nama = input("Nama playlist: ")
        try:
            del playlist[nama]
            print("Playlist dihapus.")
        except KeyError:
            print("Playlist tidak ditemukan.")
    elif pilih == "7":
        break
    else:
        print("Menu tidak valid.")