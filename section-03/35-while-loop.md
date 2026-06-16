# While Loop

> Transkrip ini membahas **while loop**, jenis loop lain di JavaScript selain for loop. While loop lebih **fleksibel** karena tidak harus pakai counter. Kita pelajari: perbandingan for vs while, cara kerja while loop, contoh dadu tanpa counter, dan cara bikin angka acak dengan `Math.random()` dan `Math.trunc()`.

---

## BAGIAN 1: For Loop vs While Loop — Perbandingan 3 Komponen

### Apa yang terjadi?
Setelah belajar for loop (dan nested loop), instruktur memperkenalkan **while loop**. Untuk membandingkan, kita kembali ke contoh angkat beban: cetak "Lifting weight rep 1" sampai "rep 10". Kita implementasikan ulang dengan while loop. Ternyata, kedua loop butuh **3 komponen yang sama**, tapi cara nulisnya beda.

### Istilah Teknis:
- **For loop** = Loop yang punya 3 komponen dalam **satu baris**: counter awal, kondisi, dan update. Bayangkan **mesin penghitung otomatis** — semua diatur di depan, tinggal tekan tombol jalan.
- **While loop** = Loop yang **hanya butuh kondisi** di tanda kurung. Bayangkan **alarm yang terus berbunyi selama ada asap** — yang penting kondisinya (ada asap = TRUE), alarm terus berbunyi.
- **Counter** = Variabel penghitung (contoh: `rep = 1`, lalu naik ke 2, 3, ...). Bayangkan **papan skor di pertandingan** — angka yang terus berubah naik.

### Kode Perbandingan:

```javascript
// FOR LOOP: 3 komponen dalam 1 baris
for (let rep = 1; rep <= 10; rep++) {
//     ^^^^^^^^^^   ^^^^^^^^^^   ^^^^
//     1. Counter    2. Kondisi   3. Update
  console.log('Lifting weight rep ' + rep);
}

// WHILE LOOP: 3 komponen dipisah manual
let rep = 1;                    // 1. Counter di LUAR loop
while (rep <= 10) {             // 2. Kondisi saja di tanda kurung
  console.log('Lifting weight rep ' + rep);
  rep++;                        // 3. Update di AKHIR body loop
}
```

### Hasil Kedua Loop (SAMA):

```
Lifting weight rep 1     <- for loop
Lifting weight rep 2
...
Lifting weight rep 10
Lifting weight rep 1     <- while loop
Lifting weight rep 2
...
Lifting weight rep 10
```

### Poin Penting:
- For loop = **3 komponen dalam 1 baris** (praktis)
- While loop = **hanya kondisi** di tanda kurung, counter & update **dipisah manual**
- While loop disebut "while" karena jalan **selama (while)** kondisi TRUE
- Counter di while loop (`let rep = 1`) ditaruh **sebelum** loop
- Update counter (`rep++`) ditaruh **di akhir** body loop
- Hasil keduanya **identik** untuk contoh angkat beban

> **Analogi Sederhana**: Bayangkan **berenang di kolam**. **For loop** = pelatih bilang "berenang 10 kali putaran!" (tahu jumlahnya, semua diatur di depan). **While loop** = pelatih bilang "terus berenang SELAMA masih kuat!" (tidak tahu pasti berapa putaran, yang penting kondisi "masih kuat" = TRUE). Hasilnya bisa sama-sama 10 putaran, tapi cara mikirnya beda!

![Gambar: For Loop vs While Loop](./images/35-for-vs-while.jpg)

---

## BAGIAN 2: Cara Kerja While Loop — Alur Step by Step

### Apa yang terjadi?
Instruktur menjelaskan alur while loop secara detail. Loop **cek kondisi dulu**. Kalau TRUE, jalankan kode di dalam `{ }`. Setelah selesai, **balik ke atas** dan cek kondisi lagi. Terus berulang sampai kondisi menjadi FALSE. Kuncinya: kalau **lupa update counter**, loop akan jalan **selamanya** (infinite loop) dan bisa crash browser!

### Istilah Teknis:
- **Kondisi (condition)** = Pemeriksaan TRUE/FALSE sebelum tiap iterasi. Bayangkan **satpam di pintu keluar** — selalu tanya "sudah bayar?" sebelum biarkan masuk.
- **Iterasi** = Satu putaran lengkap loop (cek kondisi -> jalankan kode -> update). Bayangkan **satu putaran di jogging track**.
- **Infinite loop** = Loop yang **tidak pernah berhenti** karena kondisi selalu TRUE. Bayangkan **hamster di roda** — terus berlari tapi tidak pernah sampai. Bisa **crash browser**!

### Struktur While Loop:

```javascript
while (KONDISI) {
  // kode yang diulang
}
// artinya: SELAMA kondisi TRUE, ulangi kode ini!
```

### Alur Step by Step (rep dari 1 sampai 10):

```
Langkah 1: rep = 1           <- set counter awal DI LUAR loop
Langkah 2: cek kondisi       <- apakah 1 <= 10? TRUE -> masuk!
Langkah 3: cetak             <- "Lifting weight rep 1"
Langkah 4: rep++             <- rep jadi 2
Langkah 5: balik ke atas     <- cek kondisi 2 <= 10? TRUE -> masuk!
Langkah 6: cetak             <- "Lifting weight rep 2", rep jadi 3
...
Langkah N: rep = 11          <- 11 <= 10? FALSE -> LOOP BERHENTI!
```

### Bahaya: Infinite Loop!

```javascript
// HATI-HATI! Lupa rep++ -> loop jalan selamanya!
let rep = 1;
while (rep <= 10) {
  console.log('Lifting weight rep ' + rep);
  // LUPA rep++!!! rep selalu 1, kondisi selalu TRUE!
}
// Browser akan crash/hang!
```

### Poin Penting:
- While loop **cek kondisi DULU** sebelum jalan
- Kalau TRUE -> masuk body loop, jalankan kode
- Setelah selesai -> **balik ke atas**, cek kondisi lagi
- Kalau FALSE -> **berhenti**, lanjut ke kode setelah loop
- **HARUS** ada update counter (`rep++`) di dalam body, kalau tidak = infinite loop
- Infinite loop = kondisi **selalu TRUE** -> loop tidak pernah berhenti -> browser crash

> **Analogi Sederhana**: Bayangkan **makan di prasmanan**. While loop = "SELAMA masih lapar, ambil makanan lagi!" Tiap kali selesai satu piring, **cek dulu**: "masih lapar?" Kalau iya (TRUE), ambil lagi. Kalau sudah kenyang (FALSE), **berhenti makan**. Tapi kalau kamu **lupa cek perut** dan terus ambil makanan, kamu makan **selamanya** sampai sakit! Itulah infinite loop — selalu sediakan "exit" (kondisi FALSE).

![Gambar: Cara Kerja While Loop](./images/35-cara-kerja-while.jpg)

---

## BAGIAN 3: While Loop tanpa Counter — Contoh Lempar Dadu

### Apa yang terjadi?
Ini bagian **paling penting**! Instruktur nunjukkin keunggulan while loop: **tidak harus pakai counter**. Contoh: lempar dadu, terus lempar sampai dapat angka 6. Kita **tidak tahu** berapa kali harus lempar — bisa 1 kali (langsung 6), bisa 10 kali, bisa 50 kali! Inilah saat while loop jadi **alat yang tepat**.

### Istilah Teknis:
- **Condition-based loop** = Loop yang diatur oleh **kondisi**, bukan counter. Bayangkan **menunggu hujan berhenti** — kamu tidak tahu kapan berhenti, tapi terus tunggu SELAMA masih hujan.
- **`!==` (tidak sama dengan)** = Operator yang cek apakah dua nilai **berbeda**. `dice !== 6` = "apakah dadu BUKAN 6?" Bayangkan **pertanyaan**: "apakah ini BUKAN nasi?" Kalau bukan nasi = TRUE.
- **Random variable** = Variabel yang nilainya **berubah-ubah secara acak**. Bayangkan **dadu asli** — setiap lempar hasilnya beda, tidak bisa diprediksi.

### Kode Lempar Dadu:

```javascript
// Bikin angka acak 1-6 (seperti lempar dadu)
let dice = Math.trunc(Math.random() * 6) + 1;

// SELAMA dadu BUKAN 6, terus lempar!
while (dice !== 6) {
  console.log('You rolled a ' + dice);
  // LEMPAR DADU LAGI di akhir tiap iterasi
  dice = Math.trunc(Math.random() * 6) + 1;
}

// Kalau keluar dari loop, berarti dice = 6
if (dice === 6) {
  console.log('Loop is about to end');
}
```

### Contoh Output (acak setiap kali dijalankan):

```
You rolled a 2      <- dice = 2, 2 !== 6 TRUE, lanjut!
You rolled a 1      <- dice = 1, 1 !== 6 TRUE, lanjut!
You rolled a 5      <- dice = 5, 5 !== 6 TRUE, lanjut!
You rolled a 4      <- dice = 4, 4 !== 6 TRUE, lanjut!
Loop is about to end <- dice = 6, 6 !== 6 FALSE, BERHENTI!
```

### Kasus Khusus: Dadu Langsung 6

```
dice = 6 (hasil lempar pertama)
6 !== 6 = FALSE -> loop TIDAK PERNAH jalan!
-> 0 iterasi, langsung skip!
```

Kalau dadu pertama langsung 6, loop **tidak jalan sama sekali**. Iterasi = 0. Ini sangat mungkin terjadi karena angka acak!

### Poin Penting:
- While loop **tidak butuh counter** — yang penting ada kondisi
- Contoh dadu: kondisi = `dice !== 6` (selama dadu bukan 6)
- **Harus ada update nilai** di akhir body (lempar dadu lagi), kalau tidak = infinite loop
- Kita **tidak tahu** berapa kali loop akan jalan — bisa 0 kali, bisa banyak
- Kalau kondisi FALSE dari awal -> loop **tidak jalan sama sekali** (0 iterasi)
- Inilah **keunggulan** while loop: fleksibel untuk situasi tanpa counter

> **Analogi Sederhana**: Bayangkan **main ular tangga**. Kamu **terus lempar dadu sampai dapat 6** supaya bisa keluar dari "start". Kadang langsung dapat 6 di lemparan pertama (hoki!). Kadang butuh 5-10 lempar. Kamu **tidak tahu** kapan dapat 6, tapi **terus coba SELAMA belum dapat 6**. Itulah while loop — "selama belum dapat 6, ulangi!" Tidak ada counter karena tidak tahu pasti berapa kali.

![Gambar: While Loop tanpa Counter](./images/35-while-tanpa-counter.jpg)

---

## BAGIAN 4: Cara Bikin Angka Acak — Math.random() dan Math.trunc()

### Apa yang terjadi?
Untuk simulasi dadu, kita butuh angka acak 1-6. Instruktur menjelaskan rumus: `Math.trunc(Math.random() * 6) + 1`. Dipecah jadi 4 langkah: (1) `Math.random()` bikin desimal 0-1, (2) kalikan 6 jadi desimal 0-6, (3) `Math.trunc()` buang desimal jadi bulat 0-5, (4) tambah 1 jadi 1-6. Jangan khawatir hafal rumusnya sekarang, yang penting paham idenya.

### Istilah Teknis:
- **`Math.random()`** = Fungsi JavaScript yang menghasilkan **angka desimal acak antara 0 dan 1**. Bayangkan **rolet elektronik** yang berhenti di angka acak setiap kali diputar.
- **`Math.trunc()`** = Fungsi yang **membuang bagian desimal** (angka setelah koma). `Math.trunc(3.14)` = `3`. Bayangkan **memotong ekor kucing** — yang tersisa hanya bagian utamanya. (Maaf kucing, cuma analogi!)
- **Desimal** = Angka dengan koma, contoh `3.14`, `0.5234`. Bayangkan **tinggi badan** — "165.5 cm" bukan bilangan bulat.

### Rumus Dadu — 4 Langkah:

```javascript
// LANGKAH 1: Math.random() -> desimal antara 0 dan 1
Math.random()
// contoh hasil: 0.5234, 0.8912, 0.1100 (beda setiap kali!)

// LANGKAH 2: Kalikan 6 -> desimal antara 0 dan 6
Math.random() * 6
// contoh hasil: 3.1404, 5.3472, 0.6600 (masih ada koma!)

// LANGKAH 3: Math.trunc() -> buang desimal, jadi bulat 0-5
Math.trunc(Math.random() * 6)
// contoh hasil: 3, 5, 0 (bilangan bulat 0 sampai 5)

// LANGKAH 4: Tambah 1 -> jadi 1-6 (angka dadu!)
Math.trunc(Math.random() * 6) + 1
// contoh hasil: 4, 6, 1 (angka dadu 1 sampai 6!)
```

### Tabel Ringkas:

| Langkah | Kode | Hasil Contoh | Range |
|---|---|---|---|
| **1. Random** | `Math.random()` | `0.5234` | 0 - 1 (desimal) |
| **2. Kali 6** | `Math.random() * 6` | `3.1404` | 0 - 6 (desimal) |
| **3. Trunc** | `Math.trunc(...)` | `3` | 0 - 5 (bulat) |
| **4. Tambah 1** | `... + 1` | `4` | 1 - 6 (bulat) |

### Kenapa Tambah 1?

```
Math.trunc() menghasilkan 0, 1, 2, 3, 4, atau 5
Tapi dadu tidak punya angka 0! Dadu = 1, 2, 3, 4, 5, 6
Jadi: 0-5 + 1 = 1-6 (sesuai angka dadu!)
```

### Poin Penting:
- `Math.random()` = angka desimal acak **antara 0 dan 1** (tidak perlu persis 1)
- `* 6` = ubah range jadi **0 sampai 6** (masih desimal)
- `Math.trunc()` = **buang desimal**, sisakan bilangan bulat (0-5)
- `+ 1` = geser dari 0-5 menjadi **1-6** (karena dadu tidak ada 0)
- Hasil: angka acak 1-6 setiap kali dijalankan
- **Hasil berbeda** setiap kali reload — itu inti "acak"
- Jangan pusing hafal rumus sekarang, akan dipelajari lebih lanjut nanti

> **Analogi Sederhana**: Bayangkan bikin **dadu dari kertas**. `Math.random()` = pegang **penggaris acak** yang nunjuk angka 0-1 (misal 0.5234). Kalikan 6 = **perbesar penggaris** jadi 0-6 (3.1404). `Math.trunc()` = **gunting bagian koma**, sisain 3 aja. Tambah 1 = **tambah stiker** jadi angka 4 di dadu. Jadilah angka dadu yang acak tiap lempar!

![Gambar: Math.random dan Math.trunc](./images/35-math-random-dice.jpg)

---

## BAGIAN 5: Ringkasan — Kapan Pakai For vs While

### Apa yang terjadi?
Instruktur menyimpulkan perbedaan utama for loop dan while loop. **For loop** dipakai saat kita **TAHU** berapa kali iterasi (contoh: loop array, kita tahu ada berapa elemen). **While loop** dipakai saat kita **TIDAK TAHU** berapa kali iterasi (contoh: lempar dadu sampai dapat 6). While loop lebih **fleksibel (versatile)** karena tidak butuh counter. Ini menutup materi JavaScript fundamentals di section ini.

### Tabel Perbandingan:

| Aspek | **For Loop** | **While Loop** |
|---|---|---|
| **Tahu jumlah iterasi?** | YA | TIDAK |
| **Butuh counter?** | YA | TIDAK (opsional) |
| **Komponen** | 3 dalam 1 baris | Kondisi saja |
| **Contoh** | Loop array, ulang 10 kali | Lempar dadu, tunggu kondisi |
| **Fleksibilitas** | Terbatas (butuh counter) | Lebih versatile |
| **Sintaks** | `for (i=0; i<n; i++) {}` | `while (kondisi) {}` |

### Kapan Pakai For Loop?

```javascript
// Saat TAHU berapa kali iterasi
const array = ['a', 'b', 'c', 'd'];
// Kita TAHU ada 4 elemen -> butuh 4 iterasi

for (let i = 0; i < array.length; i++) {
  console.log(array[i]);
}
// For loop cocok karena ada counter (i) yang naik dari 0 ke 3
```

### Kapan Pakai While Loop?

```javascript
// Saat TIDAK TAHU berapa kali iterasi
let dice = Math.trunc(Math.random() * 6) + 1;
// Kita TIDAK TAHU berapa kali lempar sampai dapat 6

while (dice !== 6) {
  console.log('You rolled a ' + dice);
  dice = Math.trunc(Math.random() * 6) + 1;
}
// While loop cocok karena tidak ada counter, cuma kondisi
```

### Tips Penting:
- **For loop** = pilihan utama untuk **loop berbasis counter** (terutama loop array)
- **While loop** = pilihan untuk **situasi tanpa counter** (kondisi acak/uncertain)
- While loop **lebih fleksibel** — bisa melakukan semua yang for loop lakukan, plus lebih banyak
- For loop **lebih praktis** untuk kasus sederhana berbasis angka
- Keduanya bisa dipakai untuk masalah yang sama, tapi pilih yang **paling cocok**
- Selalu pastikan ada **exit condition** agar tidak infinite loop

### Analogi Final:

- **For loop** = **"Naik 10 anak tangga"** — kamu tahu pasti 10 langkah. Tiap langkah dihitung (counter 1, 2, 3, ..., 10).
- **While loop** = **"Jalan sampai ketemu warung"** — kamu tidak tahu berapa meter, tapi terus jalan SELAMA belum ketemu warung. Tidak ada penghitung, cuma kondisi ("sudah ketemu warung?").

---

## Kesimpulan Akhir

### Yang Sudah Kita Pelajari di While Loop:

1. **For vs While**: Sama-sama butuh counter, kondisi, dan update. For = 3 dalam 1 baris. While = kondisi saja, sisanya manual.
2. **Cara kerja while**: Cek kondisi -> TRUE jalan -> balik cek lagi -> FALSE berhenti.
3. **While tanpa counter**: Bisa! Contoh dadu — terus lempar sampai dapat 6. Tidak tahu berapa kali.
4. **Math.random + Math.trunc**: Cara bikin angka acak 1-6 untuk simulasi dadu.
5. **Kapan pakai apa**: For = tahu jumlah iterasi. While = tidak tahu jumlah iterasi.

### Konsep Kunci:
- While loop **lebih versatile** (fleksibel) dari for loop
- While loop **tidak bergantung** pada counter
- Yang penting di while loop: **ada kondisi** yang bisa jadi FALSE
- **Hindari infinite loop** — selalu ada update agar kondisi akhirnya FALSE
- While loop cocok untuk **situasi uncertain** (tidak pasti)

> **Selamat!** Kamu sudah menyelesaikan materi **JavaScript Fundamentals**! Tinggal satu langkah lagi: **Coding Challenge terakhir** di section ini. Semangat mengerjakannya!

![Gambar: Ringkasan For vs While](./images/35-ringkasan-for-vs-while.jpg)
