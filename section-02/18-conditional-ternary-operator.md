# Conditional (Ternary) Operator di JavaScript

> Transkrip ini menjelaskan **Conditional/Ternary Operator** (`? :`) — cara ketiga untuk menulis kondisional di JavaScript, selain `if/else` dan `switch`. Ternary operator ini spesial karena dia adalah **expression** (menghasilkan nilai), jadi bisa disimpan ke variabel dan dipakai di **template literal**. Ini membuatnya sangat berguna untuk keputusan cepat dalam satu baris.

---

## BAGIAN 1: Pengenalan Ternary Operator

### Apa yang terjadi?
Instruktur mengenalkan **ternary operator** — cara menulis `if/else` tapi **semua dalam satu baris**. Namanya "ternary" karena punya **tiga bagian**: kondisi, nilai jika true, dan nilai jika false.

### Istilah Teknis:
- **Ternary Operator** = Operator yang punya 3 bagian (kondisi `?` nilai_true `:` nilai_false). Bayangkan **penjual minum** yang nanya satu kalimat: "Umur sudah 18? Ya = wine, Nggak = water." Satu kalimat, langsung keputusan!
- **Conditional Operator** = Nama lain untuk ternary operator (nama yang sama, cuma beda sebutan).
- **Ternary** = Dari kata "ternary" yang artinya "tiga" — karena punya 3 bagian (beda dengan `+` yang cuma 2 bagian: `1 + 2`).

### Sintaks Dasar:

```javascript
kondisi ? nilaiJikaTrue : nilaiJikaFalse
```

### Contoh Pertama:

```javascript
const age = 23;

age >= 18 ? console.log("I like to drink wine 🍷") 
          : console.log("I like to drink water 💧");

// Output: "I like to drink wine 🍷" (karena age = 23 >= 18)
```

### Poin Penting:
- Kondisi ditulis dulu (`age >= 18`), lalu **tanda tanya `?`**, lalu nilai jika true, lalu **titik dua `:`**, lalu nilai jika false
- Hasilnya sama persis dengan `if/else`, tapi ditulis dalam **satu baris**
- **Else block WAJIB** — tidak bisa cuma if saja (beda dengan if/else biasa yang else-nya opsional)

> **Analogi Sederhana**: Bayangkan kamu di kasir restoran. Pelayan nanya: "Mau pakai saus? Ya = pedas, Nggak = manis." Satu pertanyaan, dua jawaban. Itu ternary operator!

![Gambar: Anatomi Ternary Operator](./images/18-anatomi-ternary.jpg)

---

## BAGIAN 2: Ternary vs If/Else — Perbandingan

### Apa yang terjadi?
Instruktur membandingkan ternary operator dengan if/else statement tradisional. Hasilnya sama persis, tapi jumlah kode jauh beda — ternary cuma 1 baris, if/else butuh 8 baris!

### Istilah Teknis:
- **Conditional Variable Declaration** = Mendeklarasikan variabel berdasarkan kondisi. Dengan ternary, ini jadi super mudah. Bayangkan **kalkulator** yang nanya: "Angkanya 18+? Ya, tulis wine. Nggak, tulis water." Hasilnya langsung tertulis.

### Cara 1: Ternary (1 baris)

```javascript
const drink = age >= 18 ? "wine" : "water";
```

### Cara 2: If/Else (8 baris)

```javascript
let drink2;                         // Harus declare dulu di luar!
if (age >= 18) {
  drink2 = "wine";
} else {
  drink2 = "water";
}
```

### Kenapa If/Else Harus Declare Variabel di Luar?

```javascript
// SALAH - variabel di dalam block tidak bisa dipakai di luar
if (age >= 18) {
  const drink = "wine";   // ❌ drink cuma hidup di dalam {}
}
console.log(drink);        // ❌ ERROR! drink tidak dikenali

// BENAR - declare dulu di luar, assign di dalam
let drink2;                // ✅ declare di luar
if (age >= 18) {
  drink2 = "wine";        // ✅ assign di dalam
} else {
  drink2 = "water";       // ✅ assign di dalam
}
console.log(drink2);       // ✅ bisa diakses!
```

### Poin Penting:
- Ternary jauh lebih **ringkas** — 1 baris vs 8 baris
- Dengan ternary, bisa pakai **`const`** (karena assign langsung)
- Dengan if/else, harus pakai **`let`** (karena assign terpisah dari deklarasi)
- If/else butuh deklarasi variabel di luar block (scope issue)
- Keduanya **hasilnya identik**, beda cuma cara menulisnya

> **Analogi Sederhana**: Bayangkan kamu mau tulis "nama = Budi kalau laki-laki, nama = Siti kalau perempuan." Dengan ternary: langsung tulis dalam 1 baris. Dengan if/else: harus siapin kertas dulu (declare variabel), baru tulis di dalam kotak if dan kotak else. Lebih ribet!

![Gambar: Ternary vs If/Else](./images/18-ternary-vs-ifelse.jpg)

---

## BAGIAN 3: Ternary Adalah Expression (Menghasilkan Nilai!)

### Apa yang terjadi?
Ini bagian **PALING PENTING** dari transkrip. Instruktur menjelaskan bahwa ternary itu **operator**, dan operator selalu **menghasilkan nilai**. Artinya ternary adalah **expression** — bukan statement!

### Istilah Teknis:
- **Operator** = Simbol yang mengoperasikan nilai dan **selalu menghasilkan nilai baru**. Contoh: `+` menghasilkan jumlah, `>` menghasilkan boolean, dan `? :` menghasilkan salah satu dari dua nilai.
- **Expression** = Sesuatu yang menghasilkan nilai (ingat pelajaran sebelumnya!). Karena ternary menghasilkan nilai, dia adalah expression.

### Rantai Logika (Ini yang harus diingat!):

```
Ternary itu OPERATOR
    ↓
Operator selalu MENGHASILKAN NILAI
    ↓
Yang menghasilkan nilai = EXPRESSION
    ↓
Expression bisa:
  1. Disimpan ke variabel → const drink = age >= 18 ? "wine" : "water";
  2. Dipakai di template literal → `I like ${age >= 18 ? "wine" : "water"}`
```

### Perbedaan Kunci dengan If/Else:

| Aspek | Ternary Operator | If/Else Statement |
|-------|-----------------|-------------------|
| Jenis | **Expression** (menghasilkan nilai) | **Statement** (menjalankan aksi) |
| Bisa assign ke variabel? | Bisa! Langsung! | Harus declare dulu, assign terpisah |
| Bisa di template literal? | Bisa! | **TIDAK BISA!** |
| Kode | 1 baris | Multi-baris |

### Contoh: Simpan ke Variabel

```javascript
const age = 23;
const drink = age >= 18 ? "wine" : "water";
console.log(drink);  // "wine"

// Kalau age = 15:
// drink = "water"
```

### Poin Penting:
- **Operator selalu menghasilkan nilai** — ini aturan fundamental JavaScript
- Karena menghasilkan nilai, ternary bisa langsung disimpan ke variabel
- Ini yang bikin ternary **sangat berguna** — kita bisa deklarasi variabel secara kondisional dalam 1 baris
- If/else **tidak bisa** melakukan ini dengan elegan (butuh `let` + assign terpisah)

> **Analogi Sederhana**: Bayangkan ternary itu seperti **mesin ATM**: kamu masukkan pertanyaan "umur 18+?", mesinnya ngasih jawaban "wine" atau "water". Hasilnya (nilai) bisa kamu simpan di dompet (variabel). If/else itu seperti **surat perintah** — dia menyuruh orang pergi ke wine shop atau water shop, tapi surat itu sendiri bukan nilai yang bisa disimpan.

![Gambar: Ternary = Expression = Nilai](./images/18-ternary-expression.jpg)

---

## BAGIAN 4: Ternary di Template Literal

### Apa yang terjadi?
Instruktur menunjukkan **kenapa** sifat ternary sebagai expression itu penting. Karena ternary menghasilkan nilai, dia **bisa dimasukkan ke dalam template literal** (`${...}`) — sesuatu yang **if/else tidak bisa lakukan**!

### Istilah Teknis:
- **Template Literal** = String dengan backtick (`` ` ``) yang bisa menyisipkan expression via `${...}`. Ingat pelajaran sebelumnya: `${...}` cuma terima **expression** (yang menghasilkan nilai), bukan statement.

### Cara 1: Via Variabel Perantara

```javascript
const drink = age >= 18 ? "wine" : "water";
console.log(`I like to drink ${drink}.`);
// Output: "I like to drink wine."
```

### Cara 2: Langsung di Template Literal (Tanpa Variabel!)

```javascript
console.log(`I like to drink ${age >= 18 ? "wine" : "water"}.`);
// Output: "I like to drink wine."

// Ini BOLEH karena ternary = expression = menghasilkan nilai!
```

### Kenapa If/Else Tidak Bisa?

```javascript
// ❌ DILARANG - if adalah statement, bukan expression!
console.log(`I like to drink ${if (age >= 18) { "wine" } else { "water" }}.`);
// ERROR: unexpected token 'if'

// ✅ TERNARY menyelamatkan kita!
console.log(`I like to drink ${age >= 18 ? "wine" : "water"}.`);
// Berhasil! Karena ternary = expression
```

### Poin Penting:
- Ternary bisa **langsung** dimasukkan ke `${...}` tanpa variabel perantara
- Ini adalah **keunggulan utama** ternary dibanding if/else
- Ingat: `${...}` cuma terima expression. If/else = statement = ditolak. Ternary = expression = diterima!
- Koneksi ke pelajaran sebelumnya (Statements vs Expressions): inilah kenapa konsep itu penting!

> **Analogi Sederhana**: Bayangkan template literal itu **formulir** dengan kolom kosong `${...}`. Kolom itu harus diisi **data** (nilai). Ternary ngasih data ("wine" atau "water"), jadi BOLEH. If/else ngasih **surat perintah**, bukan data, jadi DITOLAK oleh formulir.

![Gambar: Ternary di Template Literal](./images/18-ternary-template-literal.jpg)

---

## BAGIAN 5: Ternary BUKAN Pengganti If/Else

### Apa yang terjadi?
Instruktur menekankan bahwa ternary operator **bukan** pengganti if/else. Masih ada situasi di mana if/else lebih tepat. Ternary punya kegunaan spesifiknya sendiri.

### Kapan Pakai Ternary?

- **Keputusan cepat** dalam 1 baris
- **Assign variabel** secara kondisional
- **Template literal** yang butuh conditional
- Hanya butuh **1 ekspresi** per bagian (if dan else)

### Kapan Pakai If/Else?

- **Banyak baris kode** yang harus dijalankan
- Butuh **else if** (multi-kondisi bertingkat)
- **Logika kompleks** yang sulit dibaca dalam 1 baris
- Tidak perlu menghasilkan nilai

### Perbandingan 3 Cara Conditional:

| Fitur | If/Else | Switch | Ternary |
|-------|---------|--------|---------|
| Jenis | Statement | Statement | **Expression** |
| Hasilkan nilai? | Tidak | Tidak | **Ya!** |
| Kode | Multi-baris | Multi-baris | **1 baris** |
| Template literal? | ❌ | ❌ | ✅ |
| Cocok untuk | Kode besar, logika kompleks | 1 nilai vs banyak opsi | Keputusan cepat, assign variabel |

### Poin Penting:
- Ternary **sangat penting** dan akan dipakai **sepanjang kursus**
- Tapi if/else **tetap diperlukan** untuk kode yang lebih kompleks
- Kunci: pilih alat yang tepat untuk situasi yang tepat
- Jangan paksakan ternary untuk hal yang terlalu kompleks — kodenya malah susah dibaca!

> **Analogi Sederhana**: Ternary itu seperti **pisau lipat** — praktis, cepat, gampang dibawa. If/else itu seperti **kotak peralatan lengkap** — lebih berat tapi bisa handle semua pekerjaan besar. Kamu tidak buang kotak peralatan cuma karena punya pisau lipat, kan? Masing-masing punya tempatnya!

![Gambar: 3 Cara Conditional](./images/18-tiga-cara-conditional.jpg)

---

## BAGIAN 6: Ringkasan — Cheat Sheet Ternary Operator

### Apa yang terjadi?
Instruktur menutup dengan mengingatkan betapa pentingnya ternary operator, dan menyuruh kita pastikan paham sebelum lanjut ke coding challenge.

### Cheat Sheet Ternary Operator:

```
Sintaks:   kondisi ? nilaiJikaTrue : nilaiJikaFalse

Contoh:
  const drink = age >= 18 ? "wine" : "water";
  `I like to drink ${age >= 18 ? "wine" : "water"}`

Nama lain:  Conditional Operator = Ternary Operator (sama saja)
Kenapa "ternary"? Punya 3 bagian (ternary = tiga)
```

### Poin-Poin Penting dari Seluruh Transkrip:

1. **Ternary operator** = cara ketiga menulis conditional (setelah if/else dan switch)
2. **3 bagian**: kondisi `?` nilai_true `:` nilai_false
3. **Operator** = selalu menghasilkan nilai = **expression**
4. Bisa **assign langsung ke variabel** (`const drink = ...?...:...`)
5. Bisa **dipakai di template literal** (karena expression) — if/else TIDAK bisa!
6. **Bukan pengganti** if/else — masing-masing punya kegunaan
7. Cocok untuk **keputusan cepat** dan **conditional declaration**
8. Akan **sering dipakai** sepanjang kursus

> **Analogi Terakhir**: Bayangkan kamu di toko beli es krim. Pelayan nanya satu kalimat: "Cokelat atau vanila?" Kamu jawab: "Harga di bawah 20 ribu? Ya = cokelat, nggak = vanila." Itu ternary — satu pertanyaan, satu jawaban, langsung keputusan. Kalau if/else, pelayan nanya panjang lebar, bawa kamu ke ruangan berbeda, baru kamu bisa milih. Tapi kalau pertanyaannya rumit (misalnya "Mau cokelat TAPI kalau hujan MAKA vanila KECUALI..."), if/else lebih cocok!

![Gambar: Ringkasan Ternary Operator](./images/18-ringkasan-ternary.jpg)
