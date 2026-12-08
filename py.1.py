#NIM  : 22615083
# Nama : Wilda
# Soal 1 - Kartu Peserta Praktikum

def buat_kartu(nama, nim, kelas):
    nama = nama.strip().title()
    kelas = kelas.strip().upper()
    kode = kelas + "-" + nim[-3:]

    print(f"{'Nama':<7}: {nama}")
    print(f"{'NIM':<7}: {nim}")
    print(f"{'Kelas':<7}: {kelas}")
    print(f"{'Kode':<7}: {kode}")


# Uji A
print("=== Uji A ===")
buat_kartu("Wilda ", "22615075", " sti-a ")

# Uji B
print("\n=== Uji B ===")
buat_kartu(" wILDA ", "22615075", " sti-b ")