# Looping Mundur dan Nested Loop

> Transkrip ini membahas dua teknik loop lanjutan: **looping mundur** (dari akhir array ke awal) dan **nested loop** (loop di dalam loop). Kita pakai analogi gym: 3 exercise dengan 5 repetisi tiap exercise = 15 total angkatan. Nested loop memungkinkan kita mengulang pengulangan!

---

## BAGIAN 1: Loop Mundur Melalui Array

### Apa yang terjadi?
Sejauh ini kita selalu loop dari awal (index 0) ke akhir. Tapi loop juga bisa dilakukan **mundur** — dari akhir ke awal. Instruktur menunjukkan cara membaca array Jonas dari elemen terakhir ke elemen pertama.

### Istilah Teknis:
- **Loop backwards** = Loop dari index **terbesar** ke index **terkecil** (dari akhir ke awal). Bayangkan **membaca buku dari halaman terakhir ke depan** — dimulai dari halaman akhir, bergerak mundur.
- **Decrement** = Mengurangi nilai variabel. `i--` = kurangi 1. Bayangkan **hitung mundur roket**: "3, 2, 1, 0, lepas!"

### Kode:

```javascript
const jonas = ['Jonas', 'Schmedtmann', 46, 'teacher', friends];
//               [0]       [1]        [2]    [3]       [4]

// LOOP MAJU (biasa): 0 -> 1 -> 2 -> 3 -> 4
for (let i = 0; i < jonas.length; i++) {
  console.log(jonas[i]);
}

// LOOP MUNDUR: 4 -> 3 -> 2 -> 1 -> 0
for (let i = jonas.length - 1; i >= 0; i--) {
  console.log(i, jonas[i]);
}
```

### Output Loop Mundur:

```
4: friends
3: teacher
2: 46
1: Schmedtmann
0: Jonas
```

### Poin Penting:
- Loop mundur = baca array dari **belakang ke depan**
- Hasik cetak: friends dulu, Jonas terakhir
- Sama seperti loop biasa, hanya arahnya dibalik

> **Analogi Sederhana**: Bayangkan **membaca buku**. Loop biasa = baca dari halaman 1 ke akhir. Loop mundur = baca dari **halaman terakhir ke depan**. Atau seperti **membuka laci lemari dari bawah ke atas** — laci terbawah dulu, terus ke atas!

![Gambar: Loop Mundur Melalui Array](./images/34-loop-mundur-array.jpg)

---

## BAGIAN 2: Anatomi Loop Mundur — 3 Bagian yang Dibalik

### Apa yang terjadi?
For loop mundur punya **3 bagian yang dibalik** dibanding loop biasa. Counter mulai dari **akhir**, kondisi cek **`>= 0`**, dan update **turun** (`i--`) bukan naik (`i++`).

### Perbandingan 3 Bagian:

| Bagian | Loop Maju (biasa) | Loop Mundur |
|---|---|---|
| **1. Counter mulai** | `let i = 0` | `let i = jonas.length - 1` |
| **2. Kondisi** | `i < jonas.length` | `i >= 0` |
| **3. Update** | `i++` (naik) | `i--` (turun) |

### Kode:

```javascript
for (let i = jonas.length - 1; i >= 0; i--) {
//   ^^^^^^^^^^^^^^^^^^^^^^   ^^^^^^   ^^^
//   BAGIAN 1                  BAGIAN 2  BAGIAN 3
//   Mulai dari index          Terus     Turun 1
//   TERAKHIR: length-1 = 4   selama    setiap
//                             i >= 0    iterasi

  console.log(i, jonas[i]);
}
```

### Alur Counter dari 4 ke -1:

```
i=4:  4 >= 0 = TRUE  -> cetak jonas[4] -> i-- -> i=3
i=3:  3 >= 0 = TRUE  -> cetak jonas[3] -> i-- -> i=2
i=2:  2 >= 0 = TRUE  -> cetak jonas[2] -> i-- -> i=1
i=1:  1 >= 0 = TRUE  -> cetak jonas[1] -> i-- -> i=0
i=0:  0 >= 0 = TRUE  -> cetak jonas[0] -> i-- -> i=-1
i=-1: -1 >= 0 = FALSE -> LOOP BERHENTI!
```

### Kenapa `length - 1`?

```
jonas.length = 5 (jumlah elemen)
Index terakhir = 5 - 1 = 4 (karena zero-based)
Jadi mulai dari i = jonas.length - 1 = 4
```

### Poin Penting:
- **Bagian 1**: `i = array.length - 1` (mulai dari index terakhir, BUKAN hardcode `4`)
- **Bagian 2**: `i >= 0` (terus selama i masih di atas atau sama dengan 0)
- **Bagian 3**: `i--` (TURUN 1, kebalikan dari `i++`)
- Jangan hardcode angka — pakai `array.length - 1` agar dinamis
- `i--` = decrement = kurangi 1

> **Analogi Sederhana**: Bayangkan **hitung mundur roket**: "10, 9, 8, ..., 3, 2, 1, 0, lepas!" Loop mundur seperti itu — mulai dari angka besar, turun ke 0. `i--` = kurangi 1 setiap langkah. Begitu sampai bawah nol (`-1 >= 0` = FALSE) -> "roket sudah lepas, hitungan selesai!"

![Gambar: Anatomi Loop Mundur](./images/34-anatomi-loop-mundur.jpg)

---

## BAGIAN 3: Nested Loop — Konsep Loop di Dalam Loop

### Apa yang terjadi?
Instruktur memperkenalkan konsep **nested loop** — loop yang berada **di dalam** loop lain. Analogi: 3 exercise di gym, masing-masing 5 repetisi. Outer loop menghitung exercise (1-3), inner loop menghitung repetisi (1-5).

### Istilah Teknis:
- **Nested loop** = Loop yang berada **di dalam** loop lain. Bayangkan **matryoshka** (boneka Rusia) — boneka besar berisi boneka kecil. Outer loop = boneka besar, inner loop = boneka kecil di dalamnya.
- **Outer loop** = Loop yang berada di **luar** (level pertama). Mengatur iterasi utama (contoh: exercise 1, 2, 3).
- **Inner loop** = Loop yang berada di **dalam** outer loop. Berjalan **lengkap** setiap kali outer loop beriterasi sekali (contoh: repetisi 1-5 per exercise).

### Kode:

```javascript
// OUTER LOOP: 3 exercise
for (let exercise = 1; exercise <= 3; exercise++) {
  console.log(`--- Mulai Exercise ${exercise} ---`);

  // INNER LOOP: 5 repetisi per exercise
  for (let rep = 1; rep <= 5; rep++) {
    console.log(`Exercise ${exercise}: repetisi ${rep} 💪`);
  }
}
```

### Poin Penting:
- **Outer loop** = exercise 1, 2, 3 — berjalan **3 kali**
- **Inner loop** = repetisi 1-5 — berjalan **5 kali per exercise**
- Setiap outer iterasi -> inner loop berjalan **lengkap** dari awal
- Total: 3 x 5 = **15 baris output**
- Variabel outer (`exercise`) **tersedia** di dalam inner loop
- Jangan lupa: nama counter outer dan inner harus **berbeda** (`exercise` vs `rep`)

> **Analogi Sederhana**: Bayangkan **jadwal olahraga seminggu**. **Senin, Selasa, Rabu** = outer loop (3 hari). Setiap hari, kamu lakukan **5 angkatan beban** = inner loop (5 repetisi). Jadi: Senin (5 angkatan) -> Selasa (5 angkatan lagi dari awal) -> Rabu (5 angkatan lagi). Inner loop **reset** setiap hari baru! Total: 3 hari x 5 angkatan = 15 angkatan!

![Gambar: Nested Loop Konsep](./images/34-nested-loop-konsep.jpg)

---

## BAGIAN 4: Cara Kerja Nested Loop — Step by Step

### Apa yang terjadi?
Nested loop bekerja dengan cara: **outer loop jalan 1 iterasi** -> **inner loop jalan lengkap** -> **outer lanjut iterasi berikutnya** -> inner loop jalan lengkap lagi -> dst.

### Step by Step:

```
OUTER exercise=1: "--- Mulai Exercise 1 ---"
  INNER rep=1: "Exercise 1: repetisi 1 💪"
  INNER rep=2: "Exercise 1: repetisi 2 💪"
  INNER rep=3: "Exercise 1: repetisi 3 💪"
  INNER rep=4: "Exercise 1: repetisi 4 💪"
  INNER rep=5: "Exercise 1: repetisi 5 💪"
  INNER selesai -> balik ke OUTER

OUTER exercise=2: "--- Mulai Exercise 2 ---"
  INNER rep=1: "Exercise 2: repetisi 1 💪"   <-- RESET! Mulai dari 1 lagi!
  INNER rep=2: "Exercise 2: repetisi 2 💪"
  INNER rep=3: "Exercise 2: repetisi 3 💪"
  INNER rep=4: "Exercise 2: repetisi 4 💪"
  INNER rep=5: "Exercise 2: repetisi 5 💪"
  INNER selesai -> balik ke OUTER

OUTER exercise=3: "--- Mulai Exercise 3 ---"
  INNER rep=1: "Exercise 3: repetisi 1 💪"   <-- RESET lagi!
  INNER rep=2: "Exercise 3: repetisi 2 💪"
  INNER rep=3: "Exercise 3: repetisi 3 💪"
  INNER rep=4: "Exercise 3: repetisi 4 💪"
  INNER rep=5: "Exercise 3: repetisi 5 💪"
  INNER selesai -> balik ke OUTER

OUTER exercise=4: 4 <= 3 = FALSE -> LOOP BERHENTI!

TOTAL: 15 baris cetak (3 exercise x 5 repetisi)
```

### Poin Penting:
- Outer loop jalan **1 iterasi**, lalu **pause**
- Inner loop jalan **lengkap** (semua repetisi)
- Inner selesai -> outer **lanjut** ke iterasi berikutnya
- Inner loop **RESET** setiap outer iterasi baru (rep kembali ke 1)
- Variabel outer (`exercise`) bisa diakses di dalam inner loop
- Total eksekusi = **outer x inner** = 3 x 5 = 15

> **Analogi Sederhana**: Bayangkan **menonton 3 season serial TV**, masing-masing 5 episode. Season = outer loop. Episode = inner loop. Nonton **Season 1** -> Episode 1, 2, 3, 4, 5 (lengkap). Season 1 selesai -> nonton **Season 2** -> Episode 1, 2, 3, 4, 5 (**reset dari episode 1 lagi!**). Season 2 selesai -> **Season 3** -> Episode 1, 2, 3, 4, 5. Total: 3 season x 5 episode = 15 episode!

![Gambar: Cara Kerja Nested Loop](./images/34-cara-kerja-nested.jpg)

---

## BAGIAN 5: Ringkasan Lengkap

### Yang Sudah Kita Pelajari:

#### Loop Mundur:
- Mulai dari index **terakhir**: `i = array.length - 1`
- Kondisi: `i >= 0` — terus selama belum di bawah nol
- Update: `i--` — **turun** 1 setiap iterasi
- Hasil: array dibaca dari **belakang ke depan**
- Selalu pakai `array.length - 1`, jangan hardcode

#### Nested Loop:
- Loop di dalam loop lain
- **Outer loop** berjalan dulu 1 iterasi
- Lalu **inner loop** berjalan **lengkap**
- Inner selesai -> outer lanjut
- Inner **reset** setiap outer iterasi baru
- Total = outer x inner (contoh: 3 x 5 = 15)
- Variabel outer tersedia di inner loop

### Tabel Ringkasan:

| Teknik | Sintaks | Kapan Dipakai |
|---|---|---|
| **Loop maju** | `for (i=0; i<length; i++)` | Baca array dari depan |
| **Loop mundur** | `for (i=length-1; i>=0; i--)` | Baca array dari belakang |
| **Nested loop** | Loop di dalam loop | Kombinasi dua dimensi (exercise x rep) |

### Tiga Pola For Loop:

```javascript
// 1. LOOP MAJU (paling umum)
for (let i = 0; i < array.length; i++) { ... }

// 2. LOOP MUNDUR
for (let i = array.length - 1; i >= 0; i--) { ... }

// 3. NESTED LOOP
for (let outer = 0; outer < 3; outer++) {
  for (let inner = 0; inner < 5; inner++) { ... }
}
```

### Tips:
- **`i--`** = decrement (turun 1), kebalikan dari `i++` (naik 1)
- Nested loop **jarang dipakai** sehari-hari, tapi penting dipahami
- Variabel outer loop **tersedia** di dalam inner loop
- Inner loop **selalu reset** setiap outer iterasi baru
- Selalu pakai `.length` — jangan hardcode angka

### Analogi Final:

- **Loop mundur** = hitung mundur roket: "5, 4, 3, 2, 1, 0!"
- **Nested loop** = jadwal mingguan: 7 hari (outer) x 3 makan (inner) = 21 makan
- **Outer loop** = boneka besar (matryoshka)
- **Inner loop** = boneka kecil di dalamnya — reset setiap boneka besar dibuka

---

> **Selanjutnya:** Topik terakhir di section ini adalah **while loop** — jenis loop lain di JavaScript yang lebih fleksibel dari for loop. While loop dipakai ketika kita tidak tahu pasti berapa kali perlu mengulang!
