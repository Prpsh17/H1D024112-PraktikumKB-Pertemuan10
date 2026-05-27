# Data Barang sesuai dengan ketentuan soal praktikum
KEUNTUNGAN = [10, 40, 30, 50, 35]  # Barang 1 s.d 5
UKURAN = [5, 4, 6, 3, 7]           # Barang 1 s.d 5
UKURAN_MAKSIMAL = 15

def hitung_fitness(kromosom):
    """
    Fungsi untuk menghitung nilai fitness dari suatu kromosom.
    Fitness = Total keuntungan barang yang terpilih (nilai gen = 1).
    Jika total ukuran barang terpilih melebihi kapasitas gudang, fitness = 0.
    """
    total_keuntungan = 0
    total_ukuran = 0
    
    for i in range(len(kromosom)):
        if kromosom[i] == 1:
            total_keuntungan += KEUNTUNGAN[i]
            total_ukuran += UKURAN[i]
            
    # Evaluasi kapasitas gudang (penalti jika melebihi batas)
    if total_ukuran > UKURAN_MAKSIMAL:
        return 0
        
    return total_keuntungan

# Contoh penggunaan jika dijalankan langsung
if __name__ == "__main__":
    test_chromosomes = [
        [1, 1, 1, 0, 0],  # Total ukuran = 5 + 4 + 6 = 15 (Pas), Keuntungan = 10 + 40 + 30 = 80
        [1, 1, 1, 1, 0],  # Total ukuran = 5 + 4 + 6 + 3 = 18 (> 15), Keuntungan = 130 (Kelebihan kapasitas -> Fitness = 0)
        [0, 1, 0, 1, 1],  # Total ukuran = 4 + 3 + 7 = 14 (Aman), Keuntungan = 40 + 50 + 35 = 125
    ]
    
    print("Pengujian Nilai Fitness:")
    for chrom in test_chromosomes:
        fit = hitung_fitness(chrom)
        # Menghitung total ukuran riil untuk pembuktian
        tot_uk = sum(chrom[i] * UKURAN[i] for i in range(len(chrom)))
        print(f"Kromosom: {chrom} | Total Ukuran: {tot_uk} | Nilai Fitness: {fit}")
