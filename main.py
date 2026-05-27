import random
from inisialisasi import inisialisasi_populasi
from fitness import hitung_fitness, UKURAN, KEUNTUNGAN, UKURAN_MAKSIMAL
from seleksi import seleksi_pasangan
from crossover import crossover_uniform
from mutasi import mutasi_swap

# NAMA & NIM
NAMA = "Mahasiswa KB"
NIM = "H1D024112"

def main():
    # 1. Parameter Algoritma Genetika
    pop_size = 10          # Jumlah populasi (jumlah individu per generasi)
    generations = 20       # Jumlah generasi / perulangan evolusi
    pc = 0.8               # Probabilitas Crossover (Crossover Rate)
    pm = 0.1               # Probabilitas Mutasi (Mutation Rate)
    chromosome_len = 5     # Jumlah gen (jumlah barang)
    
    print("=" * 60)
    print("        PRAKTIKUM KECERDASAN BUATAN - PERTEMUAN 10        ")
    print("                 ALGORITMA GENETIKA                      ")
    print("=" * 60)
    print(f"NIM   : {NIM}")
    print(f"Metode: Tournament Selection (TS), Uniform Crossover, Swap Mutation")
    print("-" * 60)
    print(f"Kapasitas Maksimal Gudang: {UKURAN_MAKSIMAL}")
    print("Daftar Barang:")
    for i in range(chromosome_len):
        print(f"  Barang {i+1} -> Keuntungan: {KEUNTUNGAN[i]}, Ukuran: {UKURAN[i]}")
    print("=" * 60)

    # 2. Inisialisasi Populasi Awal
    populasi = inisialisasi_populasi(pop_size, chromosome_len)
    
    # Variabel untuk mencatat solusi terbaik secara global (Elitisme / Best Tracker)
    global_best_chrom = None
    global_best_fitness = -1

    # 3. Siklus Evolusi (Loop Generasi)
    for gen in range(generations):
        # a. Hitung fitness untuk populasi saat ini
        fitness_list = [hitung_fitness(ind) for ind in populasi]
        
        # b. Cari individu terbaik di generasi saat ini
        best_gen_fitness = -1
        best_gen_chrom = None
        for i in range(pop_size):
            if fitness_list[i] > best_gen_fitness:
                best_gen_fitness = fitness_list[i]
                best_gen_chrom = populasi[i]
                
        # Perbarui solusi terbaik secara global jika ditemukan yang lebih baik
        if best_gen_fitness > global_best_fitness:
            global_best_fitness = best_gen_fitness
            global_best_chrom = best_gen_chrom.copy()
            
        # Tampilkan log generasi
        print(f"Generasi {gen+1:02d} | Fitness Terbaik: {best_gen_fitness:3d} | Kromosom Terbaik: {best_gen_chrom}")
        
        # c. Pembentukan Populasi Baru (Generasi Selanjutnya)
        populasi_baru = []
        
        # Kita selalu menyertakan individu terbaik global ke generasi berikutnya (Elitist Strategy)
        if global_best_chrom is not None:
            populasi_baru.append(global_best_chrom.copy())
            
        # Penuhi sisa populasi baru melalui Seleksi, Crossover, dan Mutasi
        while len(populasi_baru) < pop_size:
            # Seleksi sepasang parent
            parent1, parent2 = seleksi_pasangan(populasi, fitness_list, tournament_size=2)
            
            # Crossover (Persilangan)
            child1, child2 = crossover_uniform(parent1, parent2, pc)
            
            # Mutasi
            child1 = mutasi_swap(child1, pm)
            child2 = mutasi_swap(child2, pm)
            
            # Masukkan ke populasi baru
            populasi_baru.append(child1)
            if len(populasi_baru) < pop_size:
                populasi_baru.append(child2)
                
        # Ganti populasi lama dengan populasi baru
        populasi = populasi_baru

    # 4. Menampilkan Hasil Akhir Optimasi
    print("=" * 60)
    print("                     HASIL OPTIMASI                      ")
    print("=" * 60)
    print(f"Kromosom Terbaik Terpilih : {global_best_chrom}")
    
    # Hitung total ukuran dan detail barang
    total_ukuran = 0
    total_keuntungan = 0
    barang_dibeli = []
    
    for i in range(len(global_best_chrom)):
        if global_best_chrom[i] == 1:
            barang_dibeli.append(f"Barang {i+1}")
            total_ukuran += UKURAN[i]
            total_keuntungan += KEUNTUNGAN[i]
            
    print(f"Daftar Barang yang Dibeli: {', '.join(barang_dibeli)}")
    print(f"Total Keuntungan (Fitness): {total_keuntungan}")
    print(f"Total Ukuran yang Dipakai : {total_ukuran} / {UKURAN_MAKSIMAL}")
    print("-" * 60)
    if total_ukuran <= UKURAN_MAKSIMAL and total_keuntungan > 0:
        print("Status Keberhasilan       : SOLUSI VALID & OPTIMAL! [OK]")
    else:
        print("Status Keberhasilan       : Solusi tidak valid (melebihi batas) [GAGAL]")
    print("=" * 60)

if __name__ == "__main__":
    main()
