# Membuat dictionary kosong
todo = {}

# Menu program
while True:
    print("\n===== MENU TO-DO LIST =====")
    print("1. Tambah tugas")
    print("2. Tampilkan semua tugas")
    print("3. Tandai tugas selesai")
    print("4. Hapus tugas")
    print("5. Jumlah tugas selesai dan belum selesai")
    print("6. Keluar")

    pilihan = input("Pilih menu (1-6): ")

    # Menambah tugas
    if pilihan == "1":
        nama = input("Masukkan nama tugas: ")
        todo[nama] = "Belum selesai"
        print("Tugas berhasil ditambahkan!")

    # Menampilkan tugas
    elif pilihan == "2":
        if len(todo) == 0:
            print("Belum ada tugas.")
        else:
            print("\nDaftar Tugas:")
            for nama, status in todo.items():
                print(nama, ":", status)

    # Menandai tugas selesai
    elif pilihan == "3":
        nama = input("Masukkan nama tugas: ")

        if nama in todo:
            todo[nama] = "Selesai"
            print("Tugas berhasil ditandai selesai!")
        else:
            print("Tugas tidak ditemukan.")

    # Menghapus tugas
    elif pilihan == "4":
        nama = input("Masukkan nama tugas: ")

        if nama in todo:
            del todo[nama]
            print("Tugas berhasil dihapus!")
        else:
            print("Tugas tidak ditemukan.")

    # Menghitung jumlah tugas
    elif pilihan == "5":
        selesai = 0
        belum = 0

        for status in todo.values():
            if status == "Selesai":
                selesai += 1
            else:
                belum += 1

        print("Jumlah tugas selesai:", selesai)
        print("Jumlah tugas belum selesai:", belum)

    # Keluar dari program
    elif pilihan == "6":
        print("Program selesai. Terima kasih!")
        break

    else:
        print("Pilihan tidak valid, silakan coba lagi.")
