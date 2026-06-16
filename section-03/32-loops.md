# Loops (Perulangan dengan For Loop)

> Transkrip ini memperkenalkan **Loops** — control structure terakhir di section ini. Loop memungkinkan kita **mengulang kode** berkali-kali tanpa menulisnya manual. Kita belajar **for loop** yang punya 3 bagian: counter mulai, kondisi, dan update counter. Analogi utama: angkat beban di gym — 10 repetisi tanpa harus nulis kode 10 kali!

---

## BAGIAN 1: Kenapa Butuh Loop?

### Apa yang terjadi?
Instruktur mulai dengan analogi **gym**: angkat beban 10 repetisi. Tanpa loop, kita harus menulis `console.log(...)` **10 kali**. Ini melanggar **DRY principle** dan sangat tidak praktis. Loop menyelesaikan masalah ini: tulis kode **sekali**, loop jalankan **berkali-kali**.

### Istilah Teknis:
- **Loop** = Control structure yang mengulang kode berkali-kali secara **otomatis**. Bayangkan **pelatih gym** yang ngitung repetisi untuk kamu — kamu cuma angkat beban, pelatih yang hitung "1, 2, 3, ... 10."
- **Control structure** = Kode yang mengontrol **alur** program. `if-else` = kontrol keputusan. Loop = kontrol **pengulangan**.
- **Iteration** = Satu kali putaran loop. Bayangkan **satu kali angkat beban** = satu iteration. 10 repetisi = 10 iterations.

### Masalah Tanpa Loop:

```javascript
// TANPA LOOP - capek nulisnya!
console.log('Angkat beban repetisi 1 💪');
console.log('Angkat beban repetisi 2 💪');
console.log('Angkat beban repetisi 3 💪');
// ... sampai 10! Dan kalau mau ganti kata? Harus ubah 10 baris!
```

### Solusi Dengan Loop:

```javascript
// DENGAN LOOP - nulis sekali, jalan 10 kali!
for (let rep = 1; rep <= 10; rep++) {
  console.log(`Angkat beban repetisi ${rep} 💪`);
}
// Output: 10 baris, angka berubah otomatis 1 sampai 10!
```

### Poin Penting:
- Loop = control structure untuk **otomatisasi tugas berulang**
- Tanpa loop: tulis kode yang sama **berkali-kali** -> melanggar DRY
- Dengan loop: tulis **sekali**, loop jalankan berkali-kali
- Loop menjalankan kode **over and over** sampai diberhentikan
- Bayangkan 30 repetisi tanpa loop = 30 baris kode yang sama!

> **Analogi Sederhana**: Bayangkan di **gym**, kamu angkat beban 10 kali. Tanpa loop = kamu **nulis di jurnal** setiap angkatan: "repetisi 1, repetisi 2, ..." Capek! Dengan loop = kamu punya **pelatih otomatis** yang hitung untuk kamu. Kamu cuma bilang "lakukan ini 10 kali" dan pelatih yang hitung. Praktis!

![Gambar: Kenapa Butuh Loop](./images/32-kenapa-butuh-loop.jpg)

---

## BAGIAN 2: Anatomi For Loop — 3 Bagian

### Apa yang terjadi?
Instruktur menjelaskan struktur **for loop** secara detail. For loop punya **3 bagian** di dalam kurung, dipisah titik koma (`;`): (1) counter mulai, (2) kondisi, (3) update counter. Ketiganya bekerja sama untuk mengulang kode sebanyak yang kita mau.

### Istilah Teknis:
- **Counter** = Variabel yang menghitung jumlah putaran. Bayangkan **penghitung di pintu masuk** — setiap orang masuk, counter naik 1. Di loop, counter mulai dari angka tertentu dan naik setiap putaran.
- **Condition** = Kondisi yang dicek **sebelum** setiap putaran. Kalau `true` = lanjut. Kalau `false` = stop. Bayangkan **timer** — selama waktu masih ada, terus jalan. Waktu habis? Berhenti.
- **Update counter** = Cara counter **berubah** setelah setiap putaran. Biasanya naik 1 (`rep++`). Bayangkan **tambah stiker** di kalender setiap hari.
- **`rep++`** = Singkatan dari `rep = rep + 1`. Operator increment — tambah 1 ke nilai variabel.

### Anatomi:

```javascript
for (let rep = 1; rep <= 10; rep++) {
//   ^^^^^^^^^^^   ^^^^^^^^^^   ^^^^^
//   BAGIAN 1      BAGIAN 2     BAGIAN 3
//   Counter mulai  Kondisi      Update counter
//                    │               │
//                    │               └─ Setelah setiap putaran
//                    │                  rep naik 1
//                    │
//                    └─ Sebelum setiap putaran
//                       cek: rep <= 10?

  console.log(`Angkat beban repetisi ${rep} 💪`);  // kode yang diulang
}
```

### 3 Bagian Detail:

| Bagian | Kode | Fungsi | Kapan dijalankan |
|---|---|---|---|
| **1. Counter mulai** | `let rep = 1` | Buat variabel counter | Sekali di awal |
| **2. Kondisi** | `rep <= 10` | Cek apakah lanjut | **Sebelum** tiap putaran |
| **3. Update** | `rep++` | Naikkan counter | **Setelah** tiap putaran |

### Poin Penting:
- **Bagian 1**: Buat variabel counter, WAJIB pakai `let` (karena nilainya berubah)
- **Bagian 2**: Kondisi dicek **sebelum** setiap putaran — kalau `true` lanjut, `false` stop
- **Bagian 3**: Update counter **setelah** setiap putaran — biasanya `rep++` (naik 1)
- `rep++` = singkatan dari `rep = rep + 1` (tambah 1)
- **Aturan emas**: loop terus jalan **selama kondisi TRUE**, berhenti saat **FALSE**

> **Analogi Sederhana**: Bayangkan for loop itu **pelatih gym** dengan **3 instruksi**:
> 1. **"Mulai hitung dari 1"** (counter mulai)
> 2. **"Terus hitung selama belum sampai 10"** (kondisi)
> 3. **"Setiap selesai, tambah 1 ke hitungan"** (update)
>
> Pelatih cek dulu: "sudah sampai 10 belum?" Kalau belum -> "Lanjut angkat!" Kalau sudah -> "Berhenti, istirahat!"

![Gambar: Anatomi For Loop](./images/32-anatomi-for-loop.jpg)

---

## BAGIAN 3: Cara Kerja For Loop — Step by Step

### Apa yang terjadi?
Instruktur menjelaskan **urutan** jalannya for loop secara detail. Penting untuk paham bahwa kondisi dicek **sebelum** kode dijalankan, dan counter diupdate **setelah** kode dijalankan. Loop berhenti saat kondisi menjadi **false**.

### Step-by-Step:

```
PUTARAN 1:
  1. rep = 1                                    (counter mulai)
  2. rep <= 10?  1 <= 10 = TRUE                 (cek kondisi)
  3. jalankan: console.log(`repetisi ${rep}`)   (kode jalan! rep = 1)
  4. rep++  -> rep menjadi 2                    (update counter)

PUTARAN 2:
  1. rep = 2                                    (sudah diupdate)
  2. rep <= 10?  2 <= 10 = TRUE                 (cek kondisi)
  3. jalankan: console.log(`repetisi ${rep}`)   (kode jalan! rep = 2)
  4. rep++  -> rep menjadi 3                    (update counter)

... (dan seterusnya) ...

PUTARAN 10:
  1. rep = 10
  2. rep <= 10?  10 <= 10 = TRUE                (cek kondisi - masih true!)
  3. jalankan: console.log(`repetisi ${rep}`)   (kode jalan! rep = 10)
  4. rep++  -> rep menjadi 11                   (update counter)

PUTARAN 11 - STOP!
  1. rep = 11
  2. rep <= 10?  11 <= 10 = FALSE               (cek kondisi - FALSE!)
  3. LOOP BERHENTI! Kode tidak dijalankan lagi.
```

### Poin Penting:
- Kondisi dicek **sebelum** kode dijalankan, setiap putaran
- Update counter dilakukan **setelah** kode dijalankan
- Putaran 10: `10 <= 10` masih **TRUE** -> kode jalan terakhir kali
- Putaran 11: `11 <= 10` = **FALSE** -> loop berhenti, kode tidak jalan
- Total kode dijalankan: **10 kali** (dari rep=1 sampai rep=10)
- Kalau kondisi tidak pernah false -> **infinite loop** (loop tak terhingga)!

> **Analogi Sederhana**: Bayangkan **timer microwave**. Kamu setting 10 detik. Setiap detik, microwave cek: "sudah 10 detik belum?" Kalau belum -> "Lanjut panas!" Setelah detik ke-10 -> "Sudah 10! Berhenti, makanan siap!" Putaran ke-11 tidak ada karena timer sudah berhenti. Sama dengan loop — cek kondisi, kalau true lanjut, kalau false stop!

![Gambar: Cara Kerja For Loop](./images/32-cara-kerja-for-loop.jpg)

---

## BAGIAN 4: Counter di Dalam String — Template Literal

### Apa yang terjadi?
Instruktur menunjukkan bahwa variabel counter (`rep`) adalah **variabel biasa** yang bisa dipakai di dalam kode loop. Contohnya: dimasukkan ke dalam string pakai **template literal** supaya angka berubah dinamis setiap putaran.

### Kode:

```javascript
// SEBELUMNYA - hardcoded angka (tidak berubah):
for (let rep = 1; rep <= 10; rep++) {
  console.log('Angkat beban repetisi 1');   // selalu "1"! Tidak dinamis!
}

// SEKARANG - pakai variabel rep di template literal:
for (let rep = 1; rep <= 10; rep++) {
  console.log(`Angkat beban repetisi ${rep} 💪`);
  //                               ^^^
  //                               variabel counter
}
```

### Output:

```
Angkat beban repetisi 1 💪
Angkat beban repetisi 2 💪
Angkat beban repetisi 3 💪
Angkat beban repetisi 4 💪
Angkat beban repetisi 5 💪
Angkat beban repetisi 6 💪
Angkat beban repetisi 7 💪
Angkat beban repetisi 8 💪
Angkat beban repetisi 9 💪
Angkat beban repetisi 10 💪
```

### Poin Penting:
- Variabel counter (`rep`) = variabel biasa, bisa dipakai di dalam block `{}`
- Pakai **template literal** (`${rep}`) untuk sisipkan nilai counter ke string
- Setiap putaran, nilai `rep` berbeda -> string juga berbeda!
- Dev tools mungkin gabung output yang sama dan tampilkan angka (seperti `10x`)
- Dari **hardcoded** (angka tetap) ke **dinamis** (angka berubah otomatis)

> **Analogi Sederhana**: Bayangkan counter seperti **nomor antrian di bank**. Setiap giliran, nomor berubah: "Antrian nomor 1", "Antrian nomor 2", dst. Kamu tidak perlu nulis manual setiap nomor — sistem yang hitung. Template literal `${rep}` = cara masukkan nomor antrian ke pengumuman secara otomatis!

![Gambar: Counter di Dalam String](./images/32-counter-di-string.jpg)

---

## BAGIAN 5: Ringkasan + Variasi Loop

### Apa yang terjadi?
Instruktur menunjukkan bahwa for loop **fleksibel** — bisa mulai dari angka berapa saja dan sebanyak apa pun. Lalu dia merangkum semua konsep for loop.

### Variasi 1: Mulai dari 5

```javascript
for (let rep = 5; rep <= 10; rep++) {
  console.log(`Repetisi ${rep}`);
}
// Output: Repetisi 5, 6, 7, 8, 9, 10 (6 putaran)
```

### Variasi 2: 30 Repetisi

```javascript
for (let rep = 1; rep <= 30; rep++) {
  console.log(`Repetisi ${rep}`);
}
// Output: Repetisi 1 sampai 30 (30 putaran)
```

### Kode Lengkap:

```javascript
// Loop standar: 1 sampai 10
for (let rep = 1; rep <= 10; rep++) {
  console.log(`Angkat beban repetisi ${rep} 💪`);
}

// Bisa mulai dari angka berapa saja:
for (let rep = 5; rep <= 10; rep++) { ... }   // mulai dari 5

// Bisa sebanyak apa saja:
for (let rep = 1; rep <= 30; rep++) { ... }   // 30 putaran
for (let rep = 1; rep <= 100; rep++) { ... }  // 100 putaran!
```

### Poin Penting:
- Counter bisa **mulai dari angka berapa saja** (tidak harus 1)
- Kondisi menentukan **berapa kali** loop berjalan
- `rep <= 10` = 10 putaran (dari 1)
- `rep <= 30` = 30 putaran
- `rep <= 100` = 100 putaran
- `rep++` = naik 1 setiap putaran (bisa juga naik 2, 5, dll — akan dibahas nanti)

### Ringkasan Lengkap:

1. **Loop** = control structure untuk otomatisasi tugas berulang
2. **For loop** punya 3 bagian: counter, kondisi, update
3. **Counter** WAJIB pakai `let` karena nilainya berubah setiap putaran
4. **Kondisi** dicek **sebelum** tiap putaran — `true` lanjut, `false` stop
5. **Update counter** dilakukan **setelah** tiap putaran
6. `rep++` = singkatan `rep = rep + 1` (tambah 1)
7. Loop jalan **selama kondisi TRUE**, berhenti saat **FALSE**
8. Counter bisa dipakai di dalam kode loop (misal di template literal)
9. Bisa mulai dari angka berapa saja dan berapa banyak putaran
10. Loops = topik **fundamental** di setiap bahasa pemrograman

> **Analogi Final**: For loop itu seperti **pelatih gym otomatis**. Kamu setting:
> - "Mulai hitung dari 1" (counter)
> - "Terus sampai 10 repetisi" (kondisi)
> - "Setiap selesai, tambah 1" (update)
>
> Pelatih akan hitung: "Repetisi 1! Repetisi 2! ... Repetisi 10! Selesai!" Kamu tidak perlu hitung sendiri. Begitu sampai 10, pelatih bilang "Berhenti!" Itulah for loop — **otomatisasi pengulangan**.

![Gambar: Ringkasan + Variasi Loop](./images/32-ringkasan-variasi.jpg)

---

## RINGKASAN

### Yang Sudah Kita Pelajari:

| Konsep | Penjelasan |
|---|---|
| **Loop** | Control structure untuk mengulang kode otomatis |
| **For loop** | Loop dengan counter yang punya 3 bagian |
| **Counter** | Variabel penghitung, mulai dari angka tertentu |
| **Kondisi** | Dicek sebelum tiap putaran, menentukan lanjut/stop |
| **Update** | Ubah counter setelah tiap putaran (biasanya `++`) |
| **`rep++`** | Singkatan dari `rep = rep + 1` |
| **Iteration** | Satu putaran loop |

### Sintaks For Loop:

```
for (let counter = MULAI; counter <= BATAS; counter++) {
  // kode yang diulang
}
```

### Aturan Penting:

- **Counter**: WAJIB `let` (bukan `const` — karena berubah)
- **Kondisi**: `true` = lanjut, `false` = stop
- **Update**: setelah kode dijalankan, sebelum kondisi dicek lagi
- **Hat-hati**: kalau kondisi tidak pernah false -> **infinite loop**!

### Tabel Alur Loop:

| Step | Counter | Kondisi | Hasil | Update |
|---|---|---|---|---|
| 1 | rep=1 | 1<=10? **TRUE** | kode jalan | rep=2 |
| 2 | rep=2 | 2<=10? **TRUE** | kode jalan | rep=3 |
| ... | ... | ... | ... | ... |
| 10 | rep=10 | 10<=10? **TRUE** | kode jalan | rep=11 |
| 11 | rep=11 | 11<=10? **FALSE** | **STOP** | - |

---

> **Selanjutnya:** Di video-video berikutnya, kita akan melihat **aplikasi praktis** for loop — seperti loop melalui array, dan juga belajar **jenis loop lain** di JavaScript (while loop, etc.). Loop akan menjadi sangat berguna saat dipadukan dengan array!
