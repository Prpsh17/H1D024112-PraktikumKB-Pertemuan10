import random

def inisialisasi_populasi(pop_size, chromosome_len):
    """
    Fungsi untuk membangkitkan populasi awal secara acak.
    pop_size: Jumlah individu dalam populasi.
    chromosome_len: Panjang kromosom (jumlah barang = 5).
    """
    populasi = []
    for _ in range(pop_size):
        # Membuat kromosom berisi nilai 0 atau 1 secara acak sepanjang chromosome_len
        kromosom = [random.randint(0, 1) for _ in range(chromosome_len)]
        populasi.append(kromosom)
    return populasi

# Contoh penggunaan jika dijalankan langsung
if __name__ == "__main__":
    pop_size = 10
    chromosome_len = 5
    pop = inisialisasi_populasi(pop_size, chromosome_len)
    print("Populasi Awal:")
    for ind in pop:
        print(ind)
