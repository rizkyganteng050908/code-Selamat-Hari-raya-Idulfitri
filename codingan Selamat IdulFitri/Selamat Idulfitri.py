import time
import sys

def animasi_teks(teks, kecepatan=0.05):
    """Fungsi untuk membuat efek mengetik."""
    for karakter in teks:
        sys.stdout.write(karakter)
        sys.stdout.flush()
        time.sleep(kecepatan)
    print()

def selamat_idul_fitri():
    # Warna Hijau untuk terminal (ANSI Escape Code)
    HIJAU = "\033[92m"
    RESET = "\033[0m"
    
    print(f"{HIJAU}")
    
    # 1. Animasi pembuka (Bintang-bintang)
    for i in range(3):
        print(".".center(50, " "))
        time.sleep(0.3)

    # 2. Judul Utama dengan efek mengetik
    animasi_teks("✨ SELAMAT HARI RAYA IDULFITRI 1447 H ✨".center(50), 0.1)
    time.sleep(0.5)
    
    # 3. Pesan inti
    pesan = [
        "Mohon Maaf Lahir dan Batin",
        "Semoga keberkahan menyertai kita semua",
        "20 Maret 2026"
    ]
    
    for baris in pesan:
        animasi_teks(baris.center(50), 0.07)
        time.sleep(0.3)

    # 4. Animasi Penutup (Bedug/Simbol sederhana)
    print("\n" + RESET)
    print(" [  Minal Aidin Wal Faizin  ] ".center(50, "="))
    
    # Efek berkedip di akhir
    for _ in range(3):
        sys.stdout.write("\r      🌙 Selamat Lebaran! 🌙      ")
        sys.stdout.flush()
        time.sleep(0.5)
        sys.stdout.write("\r                                  ")
        sys.stdout.flush()
        time.sleep(0.5)
    
    print("\r      🌙 Selamat Lebaran! 🌙      ")

if __name__ == "__main__":
    try:
        selamat_idul_fitri()
    except KeyboardInterrupt:
        print("\nProgram dihentikan.")