# Operator Precedence (Urutan Eksekusi Operator) di JavaScript

> Transkrip ini menjelaskan **operator precedence** — aturan yang menentukan **operator mana yang dikerjakan duluan** saat ada banyak operator dalam satu baris kode. Bayangkan kamu sedang belajar **aturan antrian** — siapa yang dilayani duluan dan siapa yang belakangan.

---

## BAGIAN 1: Apa Itu Operator Precedence?

### Apa yang terjadi?
Instruktur menjelaskan bahwa saat ada banyak operator dalam satu baris kode, JavaScript harus tahu **urutan mana yang dikerjakan duluan**. Untuk itu ada **tabel precedence** di MDN.

### Istilah Teknis:
- **Operator Precedence** = Aturan yang menentukan urutan eksekusi operator. Angka precedence **lebih tinggi = dikerjakan duluan**. Bayangkan seperti **nomor antrian di kantor** — nomor 1 dipanggil duluan.
- **MDN (Mozilla Developer Network)** = Situs dokumentasi resmi JavaScript. Bayangkan seperti **ensiklopedia atau buku panduan** yang berisi semua informasi tentang JavaScript.
- **Precedence table** = Tabel yang berisi daftar semua operator dan nomor precedencenya. Bayangkan seperti **daftar peringkat** — siapa paling tinggi, siapa paling rendah.

### Visual — Tabel Precedence (Sederhana):

| Precedence | Operator | Arah Eksekusi |
|------------|----------|---------------|
| **21** (tertinggi) | `( )` Grouping / Kurung | — |
| 17 | `++` `--` Increment / Decrement | — |
| 16 | `typeof` | Kanan ke Kiri |
| 15 | `*` `/` `%` Kali, Bagi, Sisa | Kiri ke Kanan |
| 15 | `**` Pangkat | Kanan ke Kiri |
| 14 | `+` `-` Tambah, Kurang | Kiri ke Kanan |
| 14 | `+` String concatenation | Kiri ke Kanan |
| 12 | `>` `<` `>=` `<=` Perbandingan | Kiri ke Kanan |
| 10 | `==` `===` Persamaan | Kiri ke Kanan |
| **3** (terendah) | `=` `+=` `*=` Assignment | Kanan ke Kiri |

### Poin Penting:
- Kamu **TIDAK perlu hafal** angka precedencenya — tidak ada yang hafal!
- Yang penting: pahami **urutan umumnya** saja
- Aturan umum: **Kurung > Matematika > Perbandingan > Assignment**
- MDN adalah sumber referensi terpercaya yang akan sering dipakai

> **Analogi Sederhana**: Bayangkan kamu di **restoran**. Ada banyak pesanan masuk. Chef mana yang masak duluan? Ada aturannya: pesanan VIP (kurung) duluan, lalu masakan cepat (matematika), lalu pengecekan (perbandingan), terakhir delivery (assignment).

![Gambar: Tabel Precedence](./images/08-precedence-table.jpg)

---

## BAGIAN 2: Left-to-Right vs Right-to-Left (Arah Eksekusi)

### Apa yang terjadi?
Selain urutan (precedence), ada juga konsep **arah eksekusi (associativity)**. Beberapa operator dikerjakan dari kiri ke kanan, yang lain dari kanan ke kiri.

### Istilah Teknis:
- **Associativity** = Arah eksekusi operator. Bayangkan seperti **arah baca** — buku biasa dibaca kiri ke kanan, tapi ada juga yang kanan ke kiri.
- **Left-to-right** = Dikerjakan mulai dari kiri, geser ke kanan. Seperti **membaca buku** — mulai dari halaman pertama. Contoh: operator matematika (`+`, `-`, `*`, `/`).
- **Right-to-left** = Dikerjakan mulai dari kanan, geser ke kiri. Seperti **menulis di papan tulis dari kanan**. Contoh: assignment (`=`) dan pangkat (`**`).

### Contoh Kode — Kiri ke Kanan:

```javascript
// Operator - (kurang) dikerjakan kiri ke kanan
let result = 25 - 10 - 5;

// Step 1: 25 - 10 = 15  (dari kiri)
// Step 2: 15 - 5  = 10  (geser ke kanan)
// Hasil: 10  ✓

// Kalau kanan ke kiri:
// 10 - 5 = 5, lalu 5 - 25 = -20  ✗ (SALAH!)
```

### Poin Penting:
- Operator matematika (`+`, `-`, `*`, `/`) dikerjakan **kiri ke kanan** — seperti baca buku
- Operator pangkat (`**`) dikerjakan **kanan ke kiri** — beda!
- Contoh: `4 ** 3 ** 2` = `4 ** (3 ** 2)` = `4 ** 9` = 262144
- Lawan: `4 / 3 / 2` = `(4 / 3) / 2` = 0.666...

> **Analogi Sederhana**: Bayangkan **konveyor belt** di pabrik. Untuk operator matematika, barang datang dari **kiri** ke kanan — diproses berurutan. Untuk assignment, barang datang dari **kanan** ke kiri — nilai dimasukkan dari ujung kanan.

![Gambar: Arah Eksekusi](./images/08-arah-eksekusi.jpg)

---

## BAGIAN 3: Precedence dalam Perbandingan Langsung

### Apa yang terjadi?
Instruktur kembali ke contoh sebelumnya: `now - 1991 > now - 2018`. Mengapa JavaScript tahu harus mengurangi dulu baru membandingkan? Karena **subtraction (precedence 14)** lebih tinggi dari **comparison (precedence 12)**.

### Contoh Kode — Step by Step:

```javascript
const now = 2037;

console.log(now - 1991 > now - 2018);

// JavaScript memproses:
// LANGKAH 1: Subtraction (precedence 14, lebih tinggi)
//   now - 1991 = 2037 - 1991 = 46
//   now - 2018 = 2037 - 2018 = 19
//
// LANGKAH 2: Comparison (precedence 12, lebih rendah)
//   46 > 19 = true
//
// Hasil: true
```

### Poin Penting:
- Operator kurang (`-`) punya precedence **14** — lebih tinggi
- Operator lebih besar (`>`) punya precedence **12** — lebih rendah
- Jadi pengurangan **dikerjakan duluan**, baru perbandingan
- Ini LOGIS: harus punya dua angka dulu, baru bisa dibandingkan
- BUKAN dibaca dari kiri ke kanan mentah-mentah

> **Analogi Sederhana**: Bayangkan kamu mau membandingkan tinggi dua orang. Kamu harus **ukur tinggi mereka dulu** (matematika), baru **bandingkan** hasilnya. Tidak bisa bandingkan sebelum diukur!

![Gambar: Perbandingan Langsung](./images/08-comparison-flow.jpg)

---

## BAGIAN 4: Chained Assignment — x = y = 10

### Apa yang terjadi?
Instruktur menunjukkan contoh canggih: `let x, y; x = y = 25 - 10 - 5;`. Ini melibatkan subtraction DAN assignment dalam satu baris. Karena assignment precedence-nya rendah (3) dan dikerjakan kanan-ke-kiri, hasilnya x dan y keduanya bernilai 10.

### Istilah Teknis:
- **Chained assignment** = Beberapa assignment dirantai dalam satu baris. Bayangkan seperti **rantai orang berpegangan tangan** — nilainya lewat dari satu ke yang lain.
- **Multiple declaration** = Deklarasi beberapa variabel sekaligus dalam satu baris: `let x, y;`. Bayangkan seperti **menyiapkan beberapa kotak kosong sekaligus**.

### Contoh Kode — Detail Step by Step:

```javascript
let x, y;                // Dua kotak kosong (undefined)
x = y = 25 - 10 - 5;    // Apa yang terjadi?

// ============ LANGKAH 1: Subtraction (precedence 14) ============
// 25 - 10 = 15, lalu 15 - 5 = 10
// Sekarang barisnya jadi: x = y = 10;

// ============ LANGKAH 2: Assignment y = 10 (precedence 3, kanan ke kiri) ============
// Mulai dari KANAN: y = 10
// Sekarang y berisi 10

// ============ LANGKAH 3: Assignment x = y ============
// Geser ke KIRI: x = y (y sudah = 10)
// Jadi x = 10

// Hasil: x = 10, y = 10
console.log(x, y);       // 10 10
```

### Kenapa Harus Kanan ke Kiri?

```javascript
// KALAU assignment kiri ke kanan (SALAH):
// x = y       → y masih undefined → x = undefined
// y = 10      → y jadi 10
// Hasil: x = undefined, y = 10  ← BUKAN yang kita mau!

// KARENA assignment kanan ke kiri (BENAR):
// y = 10      → y jadi 10
// x = y       → x ikut jadi 10
// Hasil: x = 10, y = 10  ← INI yang kita mau!
```

### Poin Penting:
- `let x, y;` = deklarasi dua variabel kosong sekaligus
- Dalam `x = y = 25 - 10 - 5`, matematika dikerjakan **duluan** (precedence lebih tinggi)
- Assignment dikerjakan **paling akhir** (precedence 3, paling rendah)
- Assignment dikerjakan **kanan ke kiri**: pertama `y = 10`, lalu `x = y`
- Urutan ini LOGIS dan membuat hasil yang kita harapkan

> **Analogi Sederhana**: Bayangkan kamu punya **gelas kosong (y)** dan **mangkok kosong (x)**. Airnya datang dari keran (10). Pertama, kamu isi gelas dulu (y = 10). Lalu kamu tuang dari gelas ke mangkok (x = y). Akhirnya keduanya berisi air!

![Gambar: Chained Assignment](./images/08-chained-assignment.jpg)

---

## BAGIAN 5: Grouping / Parentheses ( ) — Raja Precedence

### Apa yang terjadi?
Instruktur menunjukkan bahwa kurung `( )` punya **precedence tertinggi (21)**. Contoh praktis: menghitung rata-rata umur. Tanpa kurung hasilnya salah, dengan kurung hasilnya benar.

### Istilah Teknis:
- **Grouping operator** = Kurung `( )` yang memaksa operasi di dalamnya dikerjakan duluan. Bayangkan seperti **tiket VIP / express** — punya akses duluan, tanpa antre.
- **Average** = Rata-rata. Dihitung dengan menjumlahkan semua nilai lalu dibagi jumlahnya. Bayangkan seperti **membagi kue sama rata** ke semua orang.

### Contoh Kode — TANPA dan PAKAI Kurung:

```javascript
const ageJonas = 46;
const ageSarah = 19;

// ===== TANPA kurung (SALAH!) =====
const averageAge = ageJonas + ageSarah / 2;

// JavaScript membaca:
// 1. ageSarah / 2 = 19 / 2 = 9.5    (bagi dulu, precedence 15)
// 2. ageJonas + 9.5 = 46 + 9.5 = 55.5  (tambah belakangan, precedence 14)
// Hasil: 55.5  ← TIDAK MASUK AKAL! Rata-rata lebih besar dari salah satu umur!


// ===== PAKAI kurung (BENAR!) =====
const averageAge = (ageJonas + ageSarah) / 2;

// JavaScript membaca:
// 1. (ageJonas + ageSarah) = (46 + 19) = 65   (kurung duluan, precedence 21!)
// 2. 65 / 2 = 32.5                             (bagi belakangan, precedence 15)
// Hasil: 32.5  ← MASUK AKAL! Rata-rata dari 46 dan 19
```

### Poin Penting:
- Kurung `( )` punya precedence **tertinggi (21)** — selalu dikerjakan duluan
- Persis seperti di **matematika sekolah**: yang di dalam kurung dikerjakan dulu
- Tanpa kurung: `46 + 19 / 2` = `46 + 9.5` = **55.5** (SALAH — bagi duluan)
- Dengan kurung: `(46 + 19) / 2` = `65 / 2` = **32.5** (BENAR — tambah duluan)
- **Tips**: Kalau ragu soal urutan, **selalu pakai kurung** supaya jelas!
- Descriptive variable names: `averageAge` jauh lebih jelas dari `avg` atau `x`

> **Analogi Sederhana**: Bayangkan kamu mau belanja. Kamu punya voucher "beli 2 diskon 50%". Kalau **tanpa kurung**, kasir hitung: harga barang 1 + (harga barang 2 / 2). Kalau **pakai kurung**, kasir hitung: (harga barang 1 + harga barang 2) / 2. Hasilnya beda banget! Kurung menentukan urutan hitung.

![Gambar: Grouping Parentheses](./images/08-grouping-parentheses.jpg)

---

## BAGIAN 6: Ringkasan dan Kesimpulan

### Gambaran Besar — Piramida Precedence:

```
                    ╱╲
                   ╱  ╲
                  ╱ ( ) ╲          Precedence 21 — TERTINGGI
                 ╱ Group ╲        Tiket VIP, dilayani duluan!
                ╱──────────╲
               ╱   * / % ** ╲     Precedence 15
              ╱  Matematika   ╲   (kali, bagi, pangkat)
             ╱────────────────╲
            ╱    +  -          ╲   Precedence 14
           ╱   Tambah / Kurang  ╲
          ╱──────────────────────╲
         ╱    >  <  >=  <=        ╲ Precedence 12
        ╱    Perbandingan          ╲
       ╱────────────────────────────╲
      ╱    =  +=  *=  ++  --         ╲ Precedence 3 — TERENDAH
     ╱     Assignment                  ╲ Dikerjakan paling akhir!
    ╱────────────────────────────────────╲
```

### Istilah-Istilah yang Dipelajari:

| Istilah | Arti | Analogi |
|---------|------|---------|
| **Operator Precedence** | Urutan eksekusi operator | Nomor antrian di kantor |
| **MDN** | Situs dokumentasi JavaScript | Ensiklopedia / buku panduan |
| **Precedence table** | Tabel peringkat semua operator | Daftar peringkat |
| **Associativity** | Arah eksekusi operator | Arah baca (kiri-ke-kanan / kanan-ke-kiri) |
| **Left-to-right** | Dikerjakan dari kiri | Membaca buku |
| **Right-to-left** | Dikerjakan dari kanan | Assignment: isi dari kanan |
| **Grouping `( )`** | Kurung, precedence tertinggi | Tiket VIP / express |
| **Chained assignment** | Assignment berantai | Rantai orang berpegangan tangan |
| **Multiple declaration** | Deklarasi banyak variabel sekaligus | Menyiapkan banyak kotak sekaligus |

### Aturan Emas Operator Precedence:

> **1. Kamu TIDAK perlu hafal angka precedencenya!** Cukup pahami urutan umumnya.
>
> **2. Urutan umum:** Kurung > Matematika > Perbandingan > Assignment
>
> **3. Kalau ragu, pakai kurung `( )`!** Kurung bikin urutan eksekusi jelas dan eksplisit.
>
> **4. Assignment (`=`) SELALU dikerjakan paling akhir**, dari kanan ke kiri.

![Gambar: Ringkasan Precedence](./images/08-ringkasan-precedence.jpg)

---

## Referensi Tambahan (dari MDN Web Docs & javascript.info)

Menurut dokumentasi resmi:

1. **Grouping operator `()`** memiliki precedence tertinggi (21). Semua di dalam kurung dievaluasi duluan sebelum operator lainnya:

```javascript
console.log(1 + 2 * 3);     // 7   (kali dulu: 1 + 6)
console.log((1 + 2) * 3);   // 9   (tambah dulu: 3 * 3)
```

2. **Exponentiation `**` adalah right-associative** (kanan ke kiri), berbeda dari operator matematika lainnya:

```javascript
2 ** 3 ** 2;      // 512 (= 2 ** (3 ** 2) = 2 ** 9)
(2 ** 3) ** 2;    // 64  (= 8 ** 2)
```

3. **Chained assignment** bekerja dari kanan ke kiri, memungkinkan satu nilai di-assign ke banyak variabel:

```javascript
let a, b, c;
a = b = c = 2 + 2;   // a, b, c semuanya = 4
// Urutan: 2+2=4, lalu c=4, lalu b=c=4, lalu a=b=4
```

4. **Division vs Exponentiation**: Karena `**` punya precedence lebih tinggi dari `/`, saat digabung perlu hati-hati:

```javascript
4 ** 3 ** 2;   // 262144 (kanan ke kiri: 4 ** 9)
4 / 3 / 2;     // 0.666... (kiri ke kanan: (4/3)/2)
```

---

*Bagian ini merupakan penjelasan dari Section 1 tentang Operator Precedence. Topik selanjutnya: **Coding Challenge #1** — tantangan pertama kamu!*
