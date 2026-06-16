# Functions Memanggil Function Lain

> Transkrip ini menjelaskan bagaimana sebuah **function bisa memanggil function lain** di dalamnya — konsep yang **sangat umum** di JavaScript. Contoh: `fruitProcessor` memanggil `cutFruitPieces` di dalamnya. Topik penting: **aliran data** (data flow) antar function, **kenapa pisahkan** function (prinsip DRY), dan **execution stack** (tumpukan function yang sedang jalan).

---

## BAGIAN 1: Konsep Function Memanggil Function

### Apa yang terjadi?
Instruktur memperkenalkan konsep **function yang memanggil function lain** di dalamnya. Contoh: `fruitProcessor` butuh `cutFruitPieces` untuk memotong buah sebelum dijadikan juice.

### Istilah Teknis:
- **Function Calling Function** = Function A memanggil function B di dalamnya. Bayangkan **pabrik juice** (function A) yang memanggil **mesin pemotong buah** (function B) — pabrik juice tidak bisa langsung bikin juice, harus pakai mesin pemotong dulu.
- **Nested Function Call** = Function B dipanggil dari dalam function A. Saat B jalan, A **dijeda sementara** sampai B selesai.

### Kode:

```javascript
// FUNCTION B: mesin pemotong buah
function cutFruitPieces(fruit) {
  return fruit * 4;   // potong jadi 4 bagian
}

// FUNCTION A: mesin pembuat juice (panggil FUNCTION B)
function fruitProcessor(apples, oranges) {
  const applePieces = cutFruitPieces(apples);   // panggil B!
  const orangePieces = cutFruitPieces(oranges);  // panggil B lagi!
  
  const juice = `Juice with ${applePieces} pieces of apple 
    and ${orangePieces} pieces of orange`;
  return juice;
}

console.log(fruitProcessor(2, 3));
// "Juice with 8 pieces of apple and 12 pieces of orange"
```

### Poin Penting:
- Function A (`fruitProcessor`) memanggil function B (`cutFruitPieces`) **di dalamnya**
- Bisa panggil **berkali-kali** dengan argument berbeda
- Hasil return dari B dipakai oleh A
- Ini **sangat umum** di JavaScript — hampir semua aplikasi pakai pola ini

> **Analogi Sederhana**: Bayangkan **pabrik juice** (function A). Pabrik ini terima buah utuh dari pelanggan. Tapi pabrik juice **tidak bisa langsung** bikin juice dari buah utuh — harus dipotong dulu. Jadi pabrik juice **memanggil mesin pemotong** (function B). Mesin pemotong potong buah jadi kecil-kecil, lalu kasih kembali ke pabrik juice. Pabrik juice baru bisa bikin juice dari potongan-potongan itu!

![Gambar: Konsep Function Calling Function](./images/24-konsep-function-calling-function.jpg)

---

## BAGIAN 2: Aliran Data (Data Flow) Step by Step

### Apa yang terjadi?
Instruktur menjelaskan **bagaimana data mengalir** dari function A ke function B dan kembali lagi. Ini bisa membingungkan karena argument di A dikirim sebagai argument ke B.

### Step-by-Step dengan Contoh `fruitProcessor(2, 3)`:

**STEP 1:** Panggil `fruitProcessor` dengan argument `2, 3`
```
fruitProcessor(2, 3);
// apples = 2, oranges = 3
```

**STEP 2:** Di dalam `fruitProcessor`, panggil `cutFruitPieces(apples)`
```
cutFruitPieces(apples);   // apples = 2
// fruit = 2 (nilai apples dikirim ke cutFruitPieces)
// fruit * 4 = 2 * 4 = 8
```

**STEP 3:** `cutFruitPieces` return hasil ke `fruitProcessor`
```
const applePieces = cutFruitPieces(apples);
// applePieces = 8 (hasil return dari cutFruitPieces)
```

**STEP 4:** Sama untuk oranges
```
cutFruitPieces(oranges);  // oranges = 3
// fruit = 3, fruit * 4 = 12
const orangePieces = 12;
```

**STEP 5:** `fruitProcessor` bangun string dan return
```
const juice = `Juice with 8 pieces of apple and 12 pieces of orange`;
return juice;
```

### Yang Bisa Membingungkan:

```javascript
const applePieces = cutFruitPieces(apples);
//                     ^^^^^^^^^^^^^^^^^ ^^^^^^^
//                     function B        argument dari function A
//
// apples BUKAN angka langsung (seperti 2)
// apples adalah PARAMETER dari fruitProcessor
// nilainya BARU ada saat fruitProcessor dipanggil
```

### Poin Penting:
- Argument di A (`apples = 2`) dikirim sebagai argument ke B
- B (`cutFruitPieces`) menerima nilai itu sebagai parameter (`fruit = 2`)
- B proses (`2 * 4 = 8`) dan return hasilnya
- A tangkap hasil return B di variabel (`applePieces = 8`)
- **Data mengalir**: luar → A → B → return → A → return → luar

> **Analogi Sederhana**: Bayangkan kamu kirim **paket** (argument `2`) ke **pabrik** (function A). Pabrik buka paket, ambil isinya, kirim ke **mesin pemotong** (function B). Mesin pemotong potong jadi 8 bagian, kirim balik ke pabrik. Pabrik pakai 8 potongan itu untuk bikin juice. Juice dikirim balik ke kamu. Itulah aliran data!

![Gambar: Aliran Data Step by Step](./images/24-data-flow.jpg)

---

## BAGIAN 3: Analogi Pabrik dengan Mesin-Mesin

### Apa yang terjadi?
Instruktur menggunakan analogi **pabrik dengan mesin-mesin** untuk memperjelas konsep. Setiap function itu seperti mesin, dan mesin bisa pakai mesin lain.

### Pabrik dan Mesin:

| Function | Peran | Analogi |
|----------|-------|---------|
| `fruitProcessor` | Pabrik pembuat juice | Mesin besar yang koordinasi |
| `cutFruitPieces` | Mesin pemotong buah | Mesin kecil yang dipanggil pabrik |

### Alur Kerja:

```
PELANGGI: "Saya mau juice dari 2 apel dan 3 jeruk"
    ↓
PABRIK (fruitProcessor):
    "Oke, tapi saya tidak bisa langsung bikin juice"
    "Saya harus potong buahnya dulu"
    ↓
    → Kirim 2 apel ke MESIN PEMOTONG
        MESIN PEMOTONG (cutFruitPieces):
        "2 apel? Potong jadi 4x = 8 potongan"
        → Return 8 potongan ke pabrik
    ← Terima 8 potongan apel
    ↓
    → Kirim 3 jeruk ke MESIN PEMOTONG
        MESIN PEMOTONG (cutFruitPieces):
        "3 jeruk? Potong jadi 4x = 12 potongan"
        → Return 12 potongan ke pabrik
    ← Terima 12 potongan jeruk
    ↓
    "Sekarang saya bisa bikin juice!"
    "8 potongan apel + 12 potongan jeruk = juice siap!"
    ↓
PELANGGI: Terima juice string
```

### Poin Penting:
- Setiap function = **mesin** dengan tugas spesifik
- Mesin besar (pabrik) bisa **memanggil** mesin kecil
- Mesin kecil **dijeda** saat mesin besar lagi kerja
- Mesin kecil **selesai dulu** sebelum mesin besar lanjut
- Hasil mesin kecil dipakai oleh mesin besar

> **Analogi Sederhana**: Bayangkan **dapur restoran**. Kepala koki (function A) terima pesanan. Tapi dia tidak masak sendirian — dia **suruh asisten** (function B) potong sayuran. Asisten potong sayuran, kasih ke kepala koki. Baru kepala koki masak pakai sayuran yang sudah dipotong. Dua function, dua peran, saling bekerja sama!

![Gambar: Analogi Pabrik](./images/24-analogi-pabrik.jpg)

---

## BAGIAN 4: Kenapa Pisahkan Function? (Prinsip DRY)

### Apa yang terjadi?
Instruktur menjawab pertanyaan: "Kenapa tidak kalikan langsung dengan 4? Kenapa bikin function `cutFruitPieces` terpisah?" Jawabannya: **prinsip DRY** dan **maintainability** (kemudahan mengubah kode).

### Tanpa Function Terpisah (Buruk):

```javascript
function fruitProcessor(apples, oranges) {
  const applePieces = apples * 4;    // kalikan langsung
  const orangePieces = oranges * 4;  // kalikan langsung
  // ...
}
```

**Masalahnya:** Kalau tiba-tiba mesin pemotong berubah jadi **3 potongan** (bukan 4), kita harus:
- Ubah `apples * 4` → `apples * 3`
- Ubah `oranges * 4` → `oranges * 3`
- Ubang SEMUA yang pakai `* 4`!

Kalau ada 10 jenis buah = **10 tempat** yang harus diubah. Capek dan **rentan bug**!

### Dengan Function Terpisah (Baik):

```javascript
function cutFruitPieces(fruit) {
  return fruit * 4;   // cukup ubah di SINI saja!
}

function fruitProcessor(apples, oranges) {
  const applePieces = cutFruitPieces(apples);
  const orangePieces = cutFruitPieces(oranges);
  // ...
}
```

**Keuntungan:** Kalau ganti jadi `* 3`, ubah **1 baris** di `cutFruitPieces` → **selesai!** Semua yang memanggil function ini otomatis pakai `* 3`.

### 3 Alasan Pisahkan Function:

1. **DRY** — kode tidak berulang, tulis sekali pakai berkali-kali
2. **Mudah diubah** — cukup edit di satu tempat, efek ke semua
3. **Hindari bug** — tidak perlu ubah di banyak tempat (rentan salah!)

### Poin Penting:
- Pisahkan logic ke function sendiri = **implementasi DRY**
- Perubahan cukup di **1 tempat** saja
- Semua yang memanggil function itu **otomatis dapat update**
- Dengan banyak buah (10+), ini **sangat penting** — tanpa ini, mengubah kode = mimpi buruk

> **Analogi Sederhana**: Bayangkan kamu punya 10 lampu di rumah, semua pakai saklar masing-masing (tanpa function terpisah). Kalau kamu mau ganti semua jadi dimmer, kamu harus ganti **10 saklar** (capek + bisa salah!). Tapi kalau semua lampu terhubung ke **saklar pusat** (function terpisah), kamu cuma ganti **1 sakar** — semua lampu otomatis berubah!

![Gambar: Kenapa Pisahkan Function (DRY)](./images/24-kenapa-pisah-dry.jpg)

---

## BAGIAN 5: Execution Stack — Saat Function Dijeda

### Apa yang terjadi?
Instruktur menyinggung bagaimana JavaScript **mengelola function calls** — saat function B dipanggil dari A, A **dijeda sementara** sampai B selesai. Ini disebut **execution stack**.

### Istilah Teknis:
- **Execution Stack** = Tumpukan function yang sedang berjalan. Bayangkan **tumpukan piring** — piring terakhir ditumpuk (function B) adalah yang pertama diambil (selesai dulu). Lalu piring di bawahnya (function A) baru diambil.

### Stack Visual saat `fruitProcessor(2, 3)`:

```
Saat cutFruitPieces sedang jalan:

     ┌─────────────────────┐
     │  cutFruitPieces     │  ← paling atas = LAGI JALAN
     ├─────────────────────┤
     │  fruitProcessor     │  ← dijeda (pause)
     ├─────────────────────┤
     │  main script        │  ← paling bawah
     └─────────────────────┘
```

### Alur Execution Stack:

1. `main script` mulai jalan
2. `fruitProcessor(2,3)` dipanggil → masuk stack (di atas main script)
3. Di dalam `fruitProcessor`, `cutFruitPieces(apples)` dipanggil → masuk stack (di atas fruitProcessor)
4. `fruitProcessor` **dijeda** sementara
5. `cutFruitPieces` jalan → return `8` → **keluar dari stack**
6. `fruitProcessor` **lanjut** (resume)
7. `cutFruitPieces(oranges)` dipanggil lagi → masuk stack
8. Return `12` → keluar dari stack
9. `fruitProcessor` return juice string → **keluar dari stack**
10. `main script` lanjut → selesai

### Poin Penting:
- Function yang dipanggil **dijeda** sementara saat function lain jalan
- Function yang dipanggil **harus selesai** dulu sebelum function pemanggil lanjut
- Stack = **LIFO** (Last In First Out) — yang terakhir masuk, pertama keluar
- Konsep ini akan dibahas detail di section mendatang

> **Analogi Sederhana**: Bayangkan kamu **main game** (function A). Tiba-tiba **telepon masuk** (function B). Game **dijeda** sementara. Kamu angkat telepon, selesaikan pembicaraan. Setelah telepon selesai (B selesai), kamu **lanjut game** (A resume). Itulah execution stack — function A dijeda saat B jalan, baru lanjut setelah B selesai!

![Gambar: Execution Stack](./images/24-execution-stack.jpg)

---

## BAGIAN 6: Ringkasan — Cheat Sheet

### Cheat Sheet:

```
KONSEP:
  - Function A bisa memanggil function B di dalamnya
  - Saat B jalan, A dijeda (pause) sementara
  - B selesai → return ke A → A lanjut (resume)
  - Sangat umum di JavaScript!

SYNTAX:
  function A() {
    const hasil = B();   // panggil B di dalam A
    // pakai hasil B...
  }

  function B() {
    return ...;   // return ke A
  }

ALASAN PISAHKAN:
  1. DRY — kode tidak berulang
  2. Mudah diubah — edit di 1 tempat
  3. Hindari bug — tidak perlu ubah banyak tempat
```

### Poin-Poin Penting dari Seluruh Transkrip:

1. **Function bisa memanggil function lain** di dalamnya — sangat umum!
2. Hasil function B bisa dipakai di function A
3. **Data mengalir**: argument A → parameter B → return ke A
4. Saat B jalan, A **dijeda** sementara (execution stack)
5. Pisahkan function = implementasi **DRY**
6. Ubah di 1 function = efek ke semua yang memanggilnya
7. Tanpa pisahkan: kode berulang, susah diubah, rentan bug
8. Function = **building block** yang saling bekerja sama
9. Pola ini dipakai **sepanjang kursus**
10. Dengan praktik, kamu akan tahu **kapan** pisahkan function

> **Analogi Terakhir**: Bayangkan **perusahaan besar**. CEO (function A) tidak kerja sendirian — dia **delegasikan tugas** ke manager (function B). Manager kerjakan tugasnya, lapor ke CEO. CEO pakai laporan itu untuk bikin keputusan. CEO di-pause saat nunggu manager kerja. Begitu juga di JavaScript — function delegasikan ke function lain!

![Gambar: Ringkasan Functions Calling Functions](./images/24-ringkasan-functions-calling-functions.jpg)
