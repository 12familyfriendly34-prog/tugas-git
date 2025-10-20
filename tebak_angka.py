# Program Tebak Angka Sederhana
# Ini contoh yang pakai variabel, perulangan, dan percabangan

import random  # supaya bisa bikin angka acak

# === Variabel ===
angka_rahasia = random.randint(1, 10)  # komputer pilih angka rahasia
tebakan = 0
percobaan = 0

print("=== Permainan Tebak Angka ===")
print("Saya sudah memilih angka dari 1 sampai 10.")

# === Perulangan ===
while tebakan != angka_rahasia:
    tebakan = int(input("Masukkan tebakanmu: "))
    percobaan += 1

    # === Percabangan ===
    if tebakan < angka_rahasia:
        print("Terlalu kecil! Coba lagi.")
    elif tebakan > angka_rahasia:
        print("Terlalu besar! Coba lagi.")
    else:
        print(f"🎉 Selamat! Angka yang benar adalah {angka_rahasia}.")
        print(f"Kamu menebak dengan benar dalam {percobaan} kali percobaan.")
