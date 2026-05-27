# Laporan & Penjelasan Source Code Algoritma Genetika - Pertemuan 10

Repositori ini berisi implementasi **Algoritma Genetika** secara modular untuk menyelesaikan permasalahan optimasi gudang toko (**Knapsack Problem**) berdasarkan NIM **H1D024112** (Tournament Selection, Uniform Crossover, dan Swap Mutation).

Berikut adalah penjelasan baris demi baris dari setiap file kode sumber (*source code*) utama.

---

## 1. File `inisialisasi.py`
File ini bertanggung jawab untuk membangkitkan populasi awal kromosom biner secara acak.

```python
1: import random
```
* **Baris 1**: Mengimpor modul bawaan Python `random` yang digunakan untuk menghasilkan angka atau pilihan acak selama proses inisialisasi.

```python
3: def inisialisasi_populasi(pop_size, chromosome_len):
```
* **Baris 3**: Mendeklarasikan fungsi `inisialisasi_populasi` dengan dua parameter input:
  * `pop_size`: Jumlah individu (kromosom) dalam satu populasi.
  * `chromosome_len`: Panjang kromosom (jumlah barang = 5).

```python
9:     populasi = []
```
* **Baris 9**: Membuat sebuah list kosong bernama `populasi` yang nantinya akan menampung seluruh kromosom individu yang berhasil dibuat.

```python
10:     for _ in range(pop_size):
```
* **Baris 10**: Memulai perulangan (*loop*) sebanyak `pop_size` kali untuk membuat setiap kromosom individu secara satu per satu.

```python
12:         kromosom = [random.randint(0, 1) for _ in range(chromosome_len)]
```
* **Baris 12**: Menggunakan teknik *list comprehension* untuk membangkitkan satu buah list berisi angka biner (`0` atau `1`) secara acak sebanyak `chromosome_len` kali (yaitu 5 kali). Angka `0` melambangkan barang tidak dibeli, sedangkan `1` melambangkan barang dibeli.

```python
13:         populasi.append(kromosom)
```
* **Baris 13**: Memasukkan individu kromosom biner yang baru saja dibuat ke dalam list utama `populasi`.

```python
14:     return populasi
```
* **Baris 14**: Mengembalikan (*return*) list `populasi` utuh yang berisi kumpulan kromosom biner awal ke pemanggil fungsi.

---

## 2. File `fitness.py`
File ini mengevaluasi seberapa bagus suatu solusi (kromosom). Solusi terbaik mendapatkan keuntungan tertinggi tanpa melebihi batas kapasitas gudang.

```python
2: KEUNTUNGAN = [10, 40, 30, 50, 35]  # Barang 1 s.d 5
3: UKURAN = [5, 4, 6, 3, 7]           # Barang 1 s.d 5
4: UKURAN_MAKSIMAL = 15
```
* **Baris 2 s.d 4**: Mendefinisikan konstanta data barang berdasarkan ketentuan praktikum. `KEUNTUNGAN` dan `UKURAN` berurutan untuk Barang 1 hingga Barang 5. Kapasitas maksimum gudang toko ditetapkan sebesar `15`.

```python
6: def hitung_fitness(kromosom):
```
* **Baris 6**: Mendeklarasikan fungsi `hitung_fitness` yang menerima satu parameter input berupa list biner `kromosom`.

```python
12:     total_keuntungan = 0
13:     total_ukuran = 0
```
* **Baris 12 s.d 13**: Menginisialisasi variabel akumulator `total_keuntungan` dan `total_ukuran` dengan nilai awal `0`.

```python
15:     for i in range(len(kromosom)):
```
* **Baris 15**: Melakukan perulangan untuk memindai setiap gen (indeks `i`) pada kromosom.

```python
16:         if kromosom[i] == 1:
```
* **Baris 16**: Memeriksa jika nilai gen di posisi indeks `i` bernilai `1` (yang menandakan barang ke-`i+1` terpilih untuk dibeli).

```python
17:             total_keuntungan += KEUNTUNGAN[i]
18:             total_ukuran += UKURAN[i]
```
* **Baris 17 s.d 18**: Jika terpilih, nilai keuntungan dan ukuran dari barang tersebut ditambahkan ke akumulator masing-masing.

```python
21:     if total_ukuran > UKURAN_MAKSIMAL:
22:         return 0
```
* **Baris 21 s.d 22**: Evaluasi Kapasitas Gudang (Penalti). Jika total ukuran barang yang dipilih melebihi kapasitas gudang (`> 15`), fungsi langsung mengembalikan nilai fitness **`0`** sebagai penalti terberat agar solusi tidak sah ini gugur.

```python
24:     return total_keuntungan
```
* **Baris 24**: Jika ukurannya valid ($\le 15$), fungsi mengembalikan akumulasi nilai `total_keuntungan` sebagai skor fitness kromosom tersebut.

---

## 3. File `seleksi.py`
Menerapkan metode **Tournament Selection** untuk memilih induk (*parent*) berdasarkan NIM digit pertama Anda (`1` $\rightarrow$ TS).

```python
1: import random
```
* **Baris 1**: Mengimpor modul `random` untuk pemilihan acak individu turnamen.

```python
3: def seleksi_tournament(populasi, fitness_list, tournament_size=2):
```
* **Baris 3**: Mendeklarasikan fungsi seleksi turnamen dengan parameter: list populasi, daftar skor fitness yang bersesuaian, dan ukuran kelompok turnamen (default `2`).

```python
10:     kandidat_indices = random.sample(range(len(populasi)), tournament_size)
```
* **Baris 10**: Memilih `k` indeks secara acak dari populasi (dalam hal ini `2` indeks) tanpa ada pengulangan menggunakan fungsi `random.sample`.

```python
13:     pemenang_index = kandidat_indices[0]
14:     best_fitness = fitness_list[pemenang_index]
```
* **Baris 13 s.d 14**: Mengambil kandidat pertama dalam daftar acak tersebut sebagai pemenang sementara dan mencatat skor fitness-nya.

```python
16:     for idx in kandidat_indices[1:]:
```
* **Baris 16**: Melakukan perulangan untuk membandingkan sisa kandidat turnamen lainnya.

```python
17:         if fitness_list[idx] > best_fitness:
18:             best_fitness = fitness_list[idx]
19:             pemenang_index = idx
```
* **Baris 17 s.d 19**: Jika ditemukan kandidat dengan fitness yang lebih tinggi, pemenang turnamen sementara dan nilai terbaik diperbarui dengan kandidat tersebut.

```python
22:     return populasi[pemenang_index]
```
* **Baris 22**: Mengembalikan kromosom pemenang utama turnamen yang memiliki fitness terbaik di antara kandidat acak.

```python
24: def seleksi_pasangan(populasi, fitness_list, tournament_size=2):
```
* **Baris 24**: Fungsi pembantu untuk memilih sepasang induk sekaligus dengan memanggil fungsi turnamen sebanyak dua kali berturut-turut.

---

## 4. File `crossover.py`
Menerapkan metode **Uniform Crossover** berdasarkan NIM digit kedua Anda (`2` $\rightarrow$ Uniform Crossover).

```python
1: import random
```
* **Baris 1**: Mengimpor modul `random`.

```python
3: def crossover_uniform(parent1, parent2, pc=0.8):
```
* **Baris 3**: Mendeklarasikan fungsi crossover uniform dengan laju persilangan default `pc = 0.8` (80% peluang terjadi).

```python
9:     if random.random() > pc:
10:         return parent1.copy(), parent2.copy()
```
* **Baris 9 s.d 10**: Membangkitkan bilangan desimal acak antara 0.0 s.d 1.0. Jika angka acak tersebut melebihi laju crossover `pc`, persilangan dibatalkan, dan anak diturunkan persis sebagai salinan (kloning) dari induk.

```python
12:     offspring1 = []
13:     offspring2 = []
```
* **Baris 12 s.d 13**: Membuat list kosong untuk menampung gen-gen anak pertama dan anak kedua.

```python
15:     for i in range(len(parent1)):
```
* **Baris 15**: Melakukan perulangan untuk memproses persilangan gen indeks demi indeks dari indeks ke-0 sampai ke-4.

```python
17:         if random.random() < 0.5:
18:             offspring1.append(parent1[i])
19:             offspring2.append(parent2[i])
```
* **Baris 17 s.d 19**: Peluang koin seimbang (50%). Jika angka acak kurang dari `0.5`, anak ke-1 mengambil gen induk ke-1, dan anak ke-2 mengambil gen induk ke-2 pada posisi indeks tersebut.

```python
20:         else:
21:             offspring1.append(parent2[i])
22:             offspring2.append(parent1[i])
```
* **Baris 20 s.d 22**: Jika peluang sebaliknya (50%), posisi gen dipertukarkan: anak ke-1 mengambil gen induk ke-2, sedangkan anak ke-2 mengambil gen induk ke-1.

```python
24:     return offspring1, offspring2
```
* **Baris 24**: Mengembalikan list biner kedua anak (*offspring*) hasil persilangan.

---

## 5. File `mutasi.py`
Menerapkan metode **Swap Mutation** berdasarkan sisa penjumlahan NIM (`1 + 2 = 3` $\rightarrow$ Swap Mutation).

```python
1: import random
```
* **Baris 1**: Mengimpor modul `random`.

```python
3: def mutasi_swap(kromosom, pm=0.1):
```
* **Baris 3**: Mendeklarasikan fungsi swap mutation dengan parameter laju mutasi default `pm = 0.1` (10% peluang terjadi mutasi per kromosom).

```python
8:     if random.random() <= pm:
```
* **Baris 8**: Mengevaluasi apakah kromosom harus mengalami mutasi. Jika bilangan acak desimal $\le pm$, maka proses mutasi dijalankan.

```python
10:         if len(kromosom) < 2:
11:             return kromosom
```
* **Baris 10 s.d 11**: Pengecekan keamanan (*safety check*). Jika panjang kromosom kurang dari 2, mutasi penukaran posisi gen tidak dapat dilakukan, sehingga langsung mengembalikan kromosom asal.

```python
14:         idx1, idx2 = random.sample(range(len(kromosom)), 2)
```
* **Baris 14**: Memilih dua indeks gen yang berbeda secara acak tanpa pengulangan (misalnya terpilih indeks `1` dan `4`) dari kromosom.

```python
17:         kromosom[idx1], kromosom[idx2] = kromosom[idx2], kromosom[idx1]
```
* **Baris 17**: Melakukan teknik penukaran posisi gen (*swap*) secara simultan pada kedua indeks acak yang terpilih dalam satu baris ekspresi Python.

```python
19:     return kromosom
```
* **Baris 19**: Mengembalikan kromosom biner yang sudah melalui proses mutasi (atau tidak mengalami perubahan jika peluang tidak terpenuhi).

---

## 6. File `main.py`
Program utama yang menyatukan seluruh modul di atas dalam sebuah siklus evolusi generasi.

```python
1: import random
2: from inisialisasi import inisialisasi_populasi
3: from fitness import hitung_fitness, UKURAN, KEUNTUNGAN, UKURAN_MAKSIMAL
4: from seleksi import seleksi_pasangan
5: from crossover import crossover_uniform
6: from mutasi import mutasi_swap
```
* **Baris 1 s.d 6**: Mengimpor fungsi pustaka acak dan seluruh fungsi/konstanta modular dari 5 file backend yang telah kita buat sebelumnya.

```python
9: NIM = "H1D024112"
```
* **Baris 9**: Mendefinisikan identitas NIM Anda sebagai konstanta string.

```python
12: def main():
```
* **Baris 12**: Mendefinisikan fungsi eksekusi utama `main`.

```python
14:     pop_size = 10          # Jumlah populasi (jumlah individu per generasi)
15:     generations = 20       # Jumlah generasi / perulangan evolusi
16:     pc = 0.8               # Probabilitas Crossover (Crossover Rate)
17:     pm = 0.1               # Probabilitas Mutasi (Mutation Rate)
18:     chromosome_len = 5     # Jumlah gen (jumlah barang)
```
* **Baris 14 s.d 18**: Menginisialisasi parameter operasional algoritma genetika seperti ukuran populasi, generasi, laju crossover, laju mutasi, dan panjang kromosom.

```python
20 s.d 30: # Print Header CLI...
```
* Mencetak informasi pembuka program praktikum yang interaktif ke terminal.

```python
33:     populasi = inisialisasi_populasi(pop_size, chromosome_len)
```
* **Baris 33**: Memanggil modul `inisialisasi_populasi` untuk membangkitkan populasi awal sebanyak `10` kromosom acak biner.

```python
36:     global_best_chrom = None
37:     global_best_fitness = -1
```
* **Baris 36 s.d 37**: Mendeklarasikan variabel pelacak global untuk merekam kombinasi kromosom terbaik dan nilai fitness tertinggi yang pernah ditemukan sepanjang proses evolusi.

```python
40:     for gen in range(generations):
```
* **Baris 40**: Memulai perulangan siklus generasi sebanyak `20` generasi.

```python
42:         fitness_list = [hitung_fitness(ind) for ind in populasi]
```
* **Baris 42**: Menghitung nilai fitness untuk seluruh individu yang berada di populasi generasi saat ini secara sekaligus (*list comprehension*).

```python
45:         best_gen_fitness = -1
46:         best_gen_chrom = None
```
* **Baris 45 s.d 46**: Inisialisasi variabel untuk melacak individu dengan performa terbaik khusus di generasi saat ini.

```python
47:         for i in range(pop_size):
48:             if fitness_list[i] > best_gen_fitness:
49:                 best_gen_fitness = fitness_list[i]
50:                 best_gen_chrom = populasi[i]
```
* **Baris 47 s.d 50**: Memindai seluruh anggota populasi pada generasi aktif untuk mencari kromosom dengan fitness tertinggi.

```python
53:         if best_gen_fitness > global_best_fitness:
54:             global_best_fitness = best_gen_fitness
55:             global_best_chrom = best_gen_chrom.copy()
```
* **Baris 53 s.d 55**: Elitisme / Best Tracker. Jika individu terbaik di generasi aktif ini melebihi rekor terbaik global sebelumnya, rekor tersebut akan diperbarui dan disalin (*copy*).

```python
58:         print(f"Generasi {gen+1:02d} | Fitness Terbaik: {best_gen_fitness:3d} | Kromosom Terbaik: {best_gen_chrom}")
```
* **Baris 58**: Mencetak log kemajuan optimasi per generasi ke terminal.

```python
61:         populasi_baru = []
```
* **Baris 61**: Menginisialisasi list kosong untuk menampung populasi generasi berikutnya.

```python
64:         if global_best_chrom is not None:
65:             populasi_baru.append(global_best_chrom.copy())
```
* **Baris 64 s.d 65**: Strategi Elitisme. Memasukkan salinan individu terbaik sepanjang masa langsung ke populasi baru tanpa modifikasi, agar solusi terbaik tidak hilang akibat crossover/mutasi.

```python
68:         while len(populasi_baru) < pop_size:
```
* **Baris 68**: Melakukan perulangan untuk memproduksi anak-anak baru hingga kapasitas populasi baru terpenuhi (`10` individu).

```python
70:             parent1, parent2 = seleksi_pasangan(populasi, fitness_list, tournament_size=2)
```
* **Baris 70**: Memanggil modul seleksi untuk memilih dua buah induk secara kompetitif menggunakan metode **Tournament Selection**.

```python
73:             child1, child2 = crossover_uniform(parent1, parent2, pc)
```
* **Baris 73**: Memanggil modul crossover untuk menyilangkan gen dari kedua induk menggunakan **Uniform Crossover**.

```python
76:             child1 = mutasi_swap(child1, pm)
77:             child2 = mutasi_swap(child2, pm)
```
* **Baris 76 s.d 77**: Memanggil modul mutasi untuk berpeluang melakukan mutasi **Swap Mutation** pada masing-masing anak.

```python
80:             populasi_baru.append(child1)
81:             if len(populasi_baru) < pop_size:
82:                 populasi_baru.append(child2)
```
* **Baris 80 s.d 82**: Memasukkan anak-anak hasil evolusi ke dalam list `populasi_baru` secara hati-hati agar tidak melebihi kapasitas ukuran populasi yang ditentukan.

```python
85:         populasi = populasi_baru
```
* **Baris 85**: Mengganti populasi generasi lama secara keseluruhan dengan populasi generasi baru untuk diuji pada generasi berikutnya.

```python
87 s.d 114: # Blok Cetak Hasil Optimasi...
```
* Menganalisis kromosom terbaik global yang terpilih, menghitung keuntungan total, mengukur total kapasitas gudang riil, serta mencetak ringkasan hasil secara rapi ke terminal.

```python
116: if __name__ == "__main__":
117:     main()
```
* **Baris 116 s.d 117**: Mengevaluasi jika file `main.py` dijalankan secara langsung (bukan diimpor sebagai modul), maka fungsi `main()` akan segera dieksekusi.
