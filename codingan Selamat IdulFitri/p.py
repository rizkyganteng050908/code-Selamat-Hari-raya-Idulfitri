import time
import os
import sys
import random

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def mengetik(teks, kecepatan=0.05):
    for char in teks:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(kecepatan)
    print()

def main():
    nama_keluarga = "HILMAN NURJAMAN"
    no_rek = "0895401061300(Dana)" # <-- GANTI DENGAN NO REK/E-WALLET ASLI
    
    # --- PROLOG ---
    clear_screen()
    print("\n" * 3)
    
    # --- UCAPAN SERIUS ---
    print("\033[92m") # Hijau
    mengetik("🌙 SELAMAT IDULFITRI 1447 H 🌙".center(55), 0.08)
    print("\033[0m")
    
    pesan = [
        "Sucikan hati, kuatkan iman.",
        "Mohon Maaf Lahir & Batin.",
        f"Dari Keluarga {nama_keluarga}",
        "-------------------------------------------"
    ]
    
    for baris in pesan:
        mengetik(baris.center(55), 0.04)
        time.sleep(0.3)

    time.sleep(1.5) 
    
    # --- THE PLOT TWIST (HUMOR) ---
    print("\n\033[91m" + "(!) NOTIFIKASI PENTING SEBELUM LEBARAN" + "\033[0m")
    time.sleep(1)
    
    kocak = [
        "Agar silaturahmi tidak terputus,",
        "Maka izinkanlah saya...",
        "PINJAM DULU 100 RIBU 💸"
    ]

    for i, baris in enumerate(kocak):
        kecepatan = 0.12 if i == len(kocak)-1 else 0.06
        warna = "\033[93;1m" if i == len(kocak)-1 else ""
        sys.stdout.write(warna)
        mengetik(baris.center(55), kecepatan)
        sys.stdout.write("\033[0m")
        time.sleep(0.5)

    # --- PENAMBAHAN NOMOR REKENING ---
    time.sleep(1)
    print("\n" + "Bisa kirim ke sini ya:".center(55))
    print("\033[1;96m" + f"💳 {no_rek} 💳".center(55) + "\033[0m")
    
    # --- PENUTUP ---
    print("\n")
    for _ in range(3):
        sys.stdout.write("\r" + "🙏 CANDA YA KAK! (TAPI KALO MAU GA PAPA) 🙏".center(55))
        sys.stdout.flush()
        time.sleep(0.6)
        sys.stdout.write("\r" + "                                          ".center(55))
        sys.stdout.flush()
        time.sleep(0.4)
    
    print("\r" + "✨ SELAMAT LEBARAN 2026! ✨".center(55) + "\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass