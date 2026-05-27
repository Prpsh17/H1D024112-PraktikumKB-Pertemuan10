import random

def mutasi_swap(kromosom, pm=0.1):
    """
    Melakukan Swap Mutation pada kromosom dengan probabilitas pm.
    kromosom: Kromosom biner individu yang akan dimutasi.
    pm: Probabilitas mutasi (mutation rate).
    """
    # Melakukan mutasi jika nilai acak <= pm
    if random.random() <= pm:
        # Pastikan kromosom memiliki minimal 2 gen untuk ditukar
        if len(kromosom) < 2:
            return kromosom
            
        # Memilih dua indeks berbeda secara acak
        idx1, idx2 = random.sample(range(len(kromosom)), 2)
        
        # Tukar posisi gen
        kromosom[idx1], kromosom[idx2] = kromosom[idx2], kromosom[idx1]
        
    return kromosom

# Contoh penggunaan jika dijalankan langsung
if __name__ == "__main__":
    krom = [1, 0, 0, 1, 1]
    print(f"Kromosom sebelum mutasi: {krom}")
    
    # Uji mutasi dengan probabilitas 1.0 (pasti mutasi)
    mutated = mutasi_swap(krom.copy(), pm=1.0)
    print(f"Kromosom setelah mutasi (Swap): {mutated}")
