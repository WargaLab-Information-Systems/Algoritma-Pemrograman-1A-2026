
# Nama asisten
asisten = []

while True:
    nama = input("Masukkan nama (cukup untuk berhenti): ")
    if nama == "cukup":
        break
    asisten.append(nama)

# Mengubah menjadi Tuple
asisten = tuple(asisten)

# Nama tambahan
tambahan = input("Nama tambahan: ")
asisten = asisten + (tambahan,)

# Hari tugas
hari = []

while True:
    h = input("Masukkan hari (cukup untuk berhenti): ")
    if h == "cukup":
        break
    hari.append(h)

hari = tuple(hari)

# Pengecualian
nama = input("Nama pengecualian: ")
h = input("Hari pengecualian: ")

# Menampilkan jadwal
print("\nJadwal Shift:")

for a in asisten:
    for b in hari:
        if a != nama or b != h:
            print(a, "-", b)
