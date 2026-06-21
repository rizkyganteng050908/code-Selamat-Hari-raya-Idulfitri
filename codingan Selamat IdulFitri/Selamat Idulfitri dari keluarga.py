import time
import sys

def animasi_teks(teks, kecepatan=0.04):
    """Fungsi untuk efek mengetik agar lebih dramatis."""
    for karakter in teks:
        sys.stdout.write(karakter)
        sys.stdout.flush()
        time.sleep(kecepatan)
    print()

def gambar_masjid():
    # Gambar Masjid ASCII yang lebih proporsional
    masjid = """
                 _________
                /         \\
      _________|___________|_________
     /_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _\\
     |  _ _ _ _ _ _ _ _ _ _ _ _ _ _  |
     | |  _  |  _  |  _  |  _  |  _  | |
     | | | | | | | | | | | | | | | | | |
     | |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_| |
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    """
    # Warna Hijau Terang (ANSI)
    print("\033[92m" + masjid + "\033[0m")

def main():
    # Identitas Keluarga
    NAMA_KELUARGA = "Hilman Nurjaman"
    
    # 1. Bersihkan layar (Opsional, tergantung OS)
    print("\n" * 2)
    
    # 2. Tampilkan Gambar Masjid
    gambar_masjid()
    time.sleep(1)

    # 3. Judul Utama dengan Animasi
    print("\033[1m") # Cetak Tebal
    animasi_teks("🌙 SELAMAT HARI RAYA IDULFITRI 1447 H 🌙".center(45))
    print("\033[0m") # Reset format
    
    time.sleep(0.5)
    
    # 4. Pesan Ucapan
    pesan_inti = [
        "Taqabbalallahu Minna Wa Minkum",
        "Semoga Allah menerima amal ibadah kita",
        "Mohon Maaf Lahir dan Batin"
    ]

    for baris in pesan_inti:
        animasi_teks(baris.center(45), 0.05)
        time.sleep(0.4)

    print("\n")
    
    # 5. Penutup dari Keluarga
    animasi_teks("Kami yang mengucapkan:".center(45), 0.04)
    print("\033[93m") # Warna Kuning Emas untuk Nama Keluarga
    animasi_teks(f"✨ KELUARGA {NAMA_KELUARGA.upper()} ✨".center(45), 0.07)
    print("\033[0m")
    
    time.sleep(0.5)
    print("-" * 45)
    animasi_teks("Jumat, 20 Maret 2026".center(45), 0.05)
    print("-" * 45)

    # 6. Efek Penutup Berkedip
    for _ in range(3):
        sys.stdout.write("\r" + "✨ SELAMAT LEBARAN ✨".center(45))
        sys.stdout.flush()
        time.sleep(0.6)
        sys.stdout.write("\r" + "                      ".center(45))
        sys.stdout.flush()
        time.sleep(0.4)
    
    print("\r" + "✨ SELAMAT LEBARAN 🎉 ✨".center(45))
    print("\n\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram dihentikan.")