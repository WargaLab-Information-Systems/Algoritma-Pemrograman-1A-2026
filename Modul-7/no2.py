
# Membuat dictionary utama kosong
playlist = {}

# Menampilkan menu sebanyak 10 kali
for i in range(10):
    print("\n===== PENGELOLA PLAYLIST MUSIK =====")
    print("1. Membuat playlist")
    print("2. Menambah lagu")
    print("3. Menampilkan semua playlist")
    print("4. Mencari lagu")
    print("5. Menghapus lagu")
    print("6. Menghapus playlist")
    print("7. Keluar")

    pilihan = input("Pilih menu (1-7): ")

    # Membuat playlist
    if pilihan == "1":
        nama_playlist = input("Masukkan nama playlist: ")

        if nama_playlist not in playlist:
            playlist[nama_playlist] = {}
            print("Playlist berhasil dibuat!")
        else:
            print("Playlist sudah tersedia.")

    # Menambah lagu ke playlist
    elif pilihan == "2":
        nama_playlist = input("Masukkan nama playlist: ")

        if nama_playlist in playlist:
            judul = input("Masukkan judul lagu: ")
            penyanyi = input("Masukkan nama penyanyi: ")

            playlist[nama_playlist][judul] = penyanyi
            print("Lagu berhasil ditambahkan!")
        else:
            print("Playlist tidak ditemukan.")

    # Menampilkan semua playlist
    elif pilihan == "3":
        if len(playlist) == 0:
            print("Belum ada playlist.")
        else:
            for nama, lagu in playlist.items():
                print("\nPlaylist:", nama)

                if len(lagu) == 0:
                    print("Belum ada lagu.")
                else:
                    for judul, penyanyi in lagu.items():
                        print(judul, "-", penyanyi)

    # Mencari lagu
    elif pilihan == "4":
        cari = input("Masukkan judul lagu: ")
        ditemukan = False

        for nama, lagu in playlist.items():
            if cari in lagu:
                print("Lagu ditemukan!")
                print("Playlist:", nama)
                print("Judul:", cari)
                print("Penyanyi:", lagu[cari])
                ditemukan = True

        if ditemukan == False:
            print("Lagu tidak ditemukan.")

    # Menghapus lagu
    elif pilihan == "5":
        nama_playlist = input("Masukkan nama playlist: ")

        if nama_playlist in playlist:
            judul = input("Masukkan judul lagu: ")

            if judul in playlist[nama_playlist]:
                del playlist[nama_playlist][judul]
                print("Lagu berhasil dihapus!")
            else:
                print("Lagu tidak ditemukan.")
        else:
            print("Playlist tidak ditemukan.")

    # Menghapus playlist
    elif pilihan == "6":
        nama_playlist = input("Masukkan nama playlist: ")

        if nama_playlist in playlist:
            del playlist[nama_playlist]
            print("Playlist berhasil dihapus!")
        else:
            print("Playlist tidak ditemukan.")

    # Keluar dari program
    elif pilihan == "7":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")
