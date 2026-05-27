import random

def seleksi_tournament(populasi, fitness_list, tournament_size=2):
    """
    Memilih satu individu dari populasi menggunakan Tournament Selection.
    populasi: List kromosom yang ada.
    fitness_list: List nilai fitness yang bersesuaian dengan populasi.
    tournament_size: Jumlah individu acak yang dikompetisikan dalam turnamen.
    """
    # Pilih beberapa indeks individu secara acak tanpa pengulangan
    kandidat_indices = random.sample(range(len(populasi)), tournament_size)
    
    # Cari kandidat dengan nilai fitness terbaik
    pemenang_index = kandidat_indices[0]
    best_fitness = fitness_list[pemenang_index]
    
    for idx in kandidat_indices[1:]:
        if fitness_list[idx] > best_fitness:
            best_fitness = fitness_list[idx]
            pemenang_index = idx
            
    # Kembalikan kromosom pemenang turnamen
    return populasi[pemenang_index]

def seleksi_pasangan(populasi, fitness_list, tournament_size=2):
    """
    Memilih sepasang induk (dua parent) menggunakan Tournament Selection.
    """
    parent1 = seleksi_tournament(populasi, fitness_list, tournament_size)
    parent2 = seleksi_tournament(populasi, fitness_list, tournament_size)
    return parent1, parent2

# Contoh penggunaan jika dijalankan langsung
if __name__ == "__main__":
    pop = [
        [1, 0, 0, 1, 0],
        [0, 1, 1, 0, 0],
        [1, 1, 0, 0, 1],
        [0, 0, 1, 1, 1]
    ]
    fit_list = [60, 70, 85, 115]  # Contoh nilai fitness masing-masing kromosom
    
    print("Pengujian Tournament Selection:")
    for i in range(3):
        p1, p2 = seleksi_pasangan(pop, fit_list, tournament_size=2)
        print(f"Percobaan {i+1}:")
        print(f"  Parent 1 terpilih: {p1} (Fitness: {fit_list[pop.index(p1)]})")
        print(f"  Parent 2 terpilih: {p2} (Fitness: {fit_list[pop.index(p2)]})")
