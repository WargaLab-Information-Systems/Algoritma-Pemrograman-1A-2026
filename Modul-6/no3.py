
data = []

jumlah = int(input("Jumlah PC: "))

for i in range(jumlah):
    nama = input("Nama PC: ")
    status = input("Status: ")
    ram = input("RAM: ")

    data.append((nama, status, ram))

print("\nHasil Evaluasi:")

for pc in data:
    try:
        if pc[1] == "Normal" and float(pc[2]) >= 8:
            hasil = "Layak"
        else:
            hasil = "Tidak Layak"
    except:
        hasil = "Format RAM Kacau"

    print('{ "PC": "' + pc[0] + '", "Status": "' + hasil + '" }')
