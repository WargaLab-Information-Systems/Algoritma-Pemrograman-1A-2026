# Membuat tiga set kosong
undangan = set()
webinar_A = set()
webinar_B = set()

# Mengisi daftar undangan
print("Masukkan nama undangan (pisahkan dengan koma)")
data = input("Daftar undangan: ")
undangan = set(data.split(","))

# Mengisi peserta Webinar A
print("\nMasukkan peserta Webinar A (pisahkan dengan koma)")
data = input("Peserta Webinar A: ")
webinar_A = set(data.split(","))

# Mengisi peserta Webinar B
print("\nMasukkan peserta Webinar B (pisahkan dengan koma)")
data = input("Peserta Webinar B: ")
webinar_B = set(data.split(","))

# Menampilkan semua peserta kedua webinar
semua_peserta = webinar_A.union(webinar_B)
print("\nSemua peserta kedua webinar:", semua_peserta)

# Menampilkan peserta yang hadir di kedua webinar
peserta_keduanya = webinar_A.intersection(webinar_B)
print("Peserta yang hadir di kedua webinar:", peserta_keduanya)

# Menampilkan peserta yang hanya hadir di salah satu webinar
peserta_salah_satu = webinar_A.symmetric_difference(webinar_B)
print("Peserta yang hanya hadir di salah satu webinar:", peserta_salah_satu)

# Menampilkan undangan yang tidak hadir di webinar mana pun
tidak_hadir = undangan.difference(semua_peserta)
print("Undangan yang tidak hadir:", tidak_hadir)