
anggota = []

while True:
    nama = input("Masukkan nama: ")

    if nama.lower() == "selesai":
        break


    anggota.append(nama)

print("\nPemeriksaan nama:")

for nama in anggota:
    if nama == "admin" or len(nama) < 4:
        print(nama, "tidak valid")
    else:
        print(nama, "valid")

hapus = input("\nNama yang ingin dihapus: ")

if hapus in anggota:
    anggota.remove(hapus)
    print("Nama berhasil dihapus")
else:
    print("Nama tidak ditemukan")

print("Daftar anggota:", anggota)
