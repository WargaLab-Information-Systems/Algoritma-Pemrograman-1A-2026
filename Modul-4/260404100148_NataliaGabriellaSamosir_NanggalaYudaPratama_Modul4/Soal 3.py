
print("=== POLA DUA PIRAMIDA ANGKA ===")

# Meminta input bilangan positif
n = int(input("Masukkan bilangan bulat positif: "))

# Validasi input
while n <= 0:
    print("Bilangan harus lebih dari 0.")
    n = int(input("Masukkan bilangan bulat positif: "))

# Membuat pola dua piramida angka
for i in range(1, n + 1):

    # Piramida angka naik
    for j in range(1, i + 1):
        print(j, end="")

    # Memberikan jarak antara dua piramida
    for k in range(1, (2 * (n - i)) + 2):
        print(" ", end="")

    # Piramida angka turun
    for j in range(i, 0, -1):
        print(j, end="")

    # Pindah ke baris berikutnya
    print()
