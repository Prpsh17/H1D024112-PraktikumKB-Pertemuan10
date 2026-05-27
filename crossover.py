import random

def crossover_uniform(parent1, parent2, pc=0.8):
    """
    Melakukan Uniform Crossover antara dua parent dengan probabilitas pc.
    parent1: Kromosom induk pertama.
    parent2: Kromosom induk kedua.
    pc: Probabilitas terjadinya crossover (crossover rate).
    """
    # Jika angka acak lebih besar dari pc, crossover tidak terjadi (anak = kloning induk)
    if random.random() > pc:
        return parent1.copy(), parent2.copy()
        
    offspring1 = []
    offspring2 = []
    
    for i in range(len(parent1)):
        # 50% peluang gen ditukar atau dipertahankan
        if random.random() < 0.5:
            offspring1.append(parent1[i])
            offspring2.append(parent2[i])
        else:
            offspring1.append(parent2[i])
            offspring2.append(parent1[i])
            
    return offspring1, offspring2

# Contoh penggunaan jika dijalankan langsung
if __name__ == "__main__":
    p1 = [1, 1, 1, 1, 1]
    p2 = [0, 0, 0, 0, 0]
    
    print("Pengujian Uniform Crossover (Parent 1: all 1, Parent 2: all 0):")
    for i in range(5):
        c1, c2 = crossover_uniform(p1, p2, pc=1.0)  # Dipaksa crossover 100% untuk demo
        print(f"Percobaan Crossover {i+1}:")
        print(f"  Anak 1: {c1}")
        print(f"  Anak 2: {c2}")
