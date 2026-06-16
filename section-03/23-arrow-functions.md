# Arrow Functions di JavaScript

> Transkrip ini menjelaskan **Arrow Function** — jenis ketiga function di JavaScript yang diperkenalkan di **ES6**. Arrow function adalah bentuk khusus dari function expression yang **lebih singkat dan cepat** ditulis. Kelebihan utama: **implicit return** (tidak perlu tulis `return`) untuk one-liner. Tapi ada batasan penting: arrow function **tidak punya `this` keyword** sendiri.

---

## BAGIAN 1: Apa Itu Arrow Function?

### Apa yang terjadi?
Instruktur memperkenalkan arrow function sebagai bentuk **lebih singkat** dari function expression. Dinamakan "arrow" karena pakai simbol `=>` (panah).

### Istilah Teknis:
- **Arrow Function** = Bentuk khusus function expression yang lebih singkat. Bayangkan **pesan singkat WhatsApp** vs **surat formal** — pesan singkat (arrow) lebih cepat ditulis tapi cuma cocok untuk hal sederhana.
- **Implicit Return** = Return terjadi **otomatis** tanpa perlu tulis keyword `return`. Bayangkan kasir yang otomatis kasih kembalian tanpa kamu minta — nggak perlu bilang "tolong kembalian ya!".
- **`=>` (Arrow)** = Simbol panah yang menggantikan keyword `function`. Ini ciri khas arrow function.

### Contoh Paling Sederhana:

```javascript
// FUNCTION EXPRESSION (cara lama):
const calcAge2 = function(birthYear) {
  return 2037 - birthYear;
};

// ARROW FUNCTION (cara baru ES6):
const calcAge3 = birthYear => 2037 - birthYear;
//              ^parameter  ^arrow   ^return value (otomatis!)
```

### Yang Dihindarkan Arrow Function:
1. Tidak perlu keyword `function`
2. Tidak perlu `{ }` kurung kurawal (untuk 1 baris)
3. Tidak perlu keyword `return` (implicit return!)

### Poin Penting:
- Arrow function = **special form** of function expression
- Tetap disimpan di **variabel** (seperti expression)
- Lebih **singkat dan cepat** ditulis
- Return **otomatis** (implicit) untuk 1 baris kode
- Ditambahkan di **ES6** (JavaScript modern)

> **Analogi Sederhana**: Bayangkan kamu mau pesan kopi. **Function expression** = kamu pesan dengan kalimat lengkap: "Saya mau pesan satu gelas kopi hitam, tolong dibuatkan." **Arrow function** = kamu cuma bilang: "Kopi hitam satu!" — sama hasilnya, tapi jauh lebih singkat!

![Gambar: Arrow vs Expression](./images/23-arrow-vs-expression.jpg)

---

## BAGIAN 2: Skenario 1 — One-Liner dengan 1 Parameter

### Apa yang terjadi?
Instruktur menunjukkan bentuk **paling simpel** dari arrow function: 1 parameter, 1 baris kode, implicit return.

### Kode:

```javascript
// Arrow function paling simpel
const calcAge3 = birthYear => 2037 - birthYear;

// Panggil seperti biasa
const age3 = calcAge3(1991);
console.log(age3);  // 46
```

### Yang TIDAK Perlu:
- ❌ Tidak perlu `function` keyword
- ❌ Tidak perlu `()` di parameter (kalau cuma 1 parameter)
- ❌ Tidak perlu `{ }` body
- ❌ Tidak perlu `return` keyword

### Yang MASIH Perlu:
- ✅ Variabel untuk menyimpan function (`const calcAge3`)
- ✅ Arrow `=>`
- ✅ Panggil dengan `calcAge3(1991)` seperti biasa

### Poin Penting:
- Bentuk paling **simpel** — cocok untuk 1 parameter, 1 baris
- **Tanpa kurung** di parameter (karena cuma 1)
- **Tanpa kurawal** di body (karena cuma 1 baris)
- **Return otomatis** — value di kanan `=>` langsung di-return
- Hasilnya **sama persis** dengan function biasa

> **Analogi Sederhana**: Bayangkan kamu punya **mesin hitung sederhana**. Masukin angka (parameter), mesin langsung kasih jawaban (return). Nggak perlu pencet tombol extra — sekali masukin, langsung keluar hasil!

---

## BAGIAN 3: Skenario 2 — Banyak Baris Kode

### Apa yang terjadi?
Instruktur menunjukkan bahwa arrow function juga bisa punya **banyak baris kode**, tapi harus pakai `{ }` dan `return` secara eksplisit.

### Kode:

```javascript
const yearsUntilRetirement = birthYear => {
  // Banyak baris = perlu { } dan return!
  const age = 2037 - birthYear;
  const retirement = 65 - age;
  return retirement;
};

console.log(yearsUntilRetirement(1991));  // 19
// 65 - 46 (age) = 19 tahun lagi sampai pensiun
```

### Perbandingan:

| Aspek | 1 Baris | Banyak Baris |
|-------|---------|---------------|
| `{ }` kurawal | Tidak perlu | **Wajib!** |
| `return` keyword | Tidak perlu (implicit) | **Wajib!** (explicit) |
| Contoh | `n => n * 2` | `(x) => { ... return ... }` |

### Poin Penting:
- Kalau **lebih dari 1 baris**, harus pakai `{ }` dan `return`
- Kehilangan keunggulan singkat — tapi tetap valid
- Arrow function jadi **tidak se-simpel** lagi kalau banyak baris
- Instruktur tetap prefer arrow untuk **one-liner** saja

> **Analogi Sederhana**: Bayangkan kamu tulis **catatan singkat** vs **surat panjang**. Catatan singkat (one-liner) nggak perlu amplop, nggak perlu tanda tangan — langsung tulis. Tapi surat panjang (banyak baris) perlu amplop (`{ }`) dan tanda tangan (`return`) supaya jelas.

---

## BAGIAN 4: Skenario 3 — 2+ Parameter

### Apa yang terjadi?
Instruktur menambahkan **parameter kedua** (`firstName`) dan menunjukkan bahwa 2+ parameter harus dibungkus **kurung `()`**.

### Kode:

```javascript
const yearsUntilRetirement = (birthYear, firstName) => {
  // 2+ parameter = perlu ( )
  const age = 2037 - birthYear;
  const retirement = 65 - age;
  return `${firstName} retires in ${retirement} years`;
};

console.log(yearsUntilRetirement(1991, "Jonas"));  // "Jonas retires in 19 years"
console.log(yearsUntilRetirement(1980, "Bob"));    // "Bob retires in 8 years"
```

### Aturan Parameter:

| Jumlah Parameter | Butuh `()`? | Contoh |
|------------------|------------|--------|
| **0 parameter** | Ya! | `() => console.log("hi")` |
| **1 parameter** | Tidak | `birthYear => 2037 - birthYear` |
| **2+ parameter** | Ya! | `(a, b) => a + b` |

### Poin Penting:
- **2 atau lebih** parameter → **wajib** bungkus dengan `( )`
- **1 parameter** → boleh tanpa `( )`
- **0 parameter** → wajib `( )` kosong
- Ini aturan syntax JavaScript, bukan opsional!

> **Analogi Sederhana**: Bayangkan kamu di kasir. Kalau kamu beli **1 barang**, kasir langsung scan tanpa khusus. Tapi kalau **2+ barang**, kasir harus kasih **keranjang** (`()`) supaya semua barang tertata. 1 barang = tanpa keranjang. 2+ barang = pakai keranjang!

![Gambar: 3 Skenario Arrow Function](./images/23-tiga-skenario-arrow.jpg)

---

## BAGIAN 5: Aturan Syntax Lengkap

### Apa yang terjadi?
Instruktur merangkum semua aturan syntax arrow function berdasarkan skenario yang berbeda-beda.

### Aturan Syntax:

**1 parameter, 1 baris (paling simpel):**
```javascript
const double = n => n * 2;
//              ^ no ()    ^ no {} no return
```

**2+ parameter, 1 baris:**
```javascript
const add = (a, b) => a + b;
//          ^^^^^^ perlu ()
```

**0 parameter:**
```javascript
const greet = () => console.log("Hello!");
//             ^^ perlu () kosong!
```

**Banyak baris kode:**
```javascript
const calc = (x) => {
  const result = x * 2;
  return result;   // perlu return eksplisit!
};
```

### Poin Penting:
- Semakin kompleks kebutuhanmu → semakin panjang arrow function
- **1 param + 1 baris** = paling singkat (keunggulan utama arrow)
- **2+ param** = perlu `()` → sedikit kehilangan keunggulan singkat
- **Banyak baris** = perlu `{ }` + `return` → hampir sama dengan expression
- Arrow function paling berguna untuk **simple one-liners**

![Gambar: Aturan Syntax Arrow Function](./images/23-aturan-syntax.jpg)

---

## BAGIAN 6: Arrow Function Tidak Punya `this`

### Apa yang terjadi?
Instruktur menjelaskan perbedaan **fundamental** antara arrow function dan function biasa: arrow function **tidak punya `this` keyword** sendiri. Ini topik lanjutan yang akan dibahas detail nanti.

### Istilah Teknis:
- **`this` keyword** = Referensi ke **konteks saat ini** (biasanya object). Bayangkan **kata "saya"** dalam percakapan — artinya tergantung siapa yang bicara. `this` itu sama — dia merujuk ke "pemilik" function tersebut.
- **Lexical `this`** = Arrow function **mewarisi** `this` dari scope luarnya, bukan punya sendiri. Bayangkan anak kecil yang **ikut pakai nama keluarga orang tua** — dia nggak punya nama keluarga sendiri.

### Perbedaan:

| Aspek | Declaration/Expression | Arrow Function |
|-------|----------------------|----------------|
| Punya `this`? | **Ya** — punya sendiri | **Tidak** — warisi dari luar |
| `this` merujuk ke? | Konteks pemanggil | Scope luar (lexical) |
| Bisa sebagai method object? | Ya | Tidak (masalah `this`) |
| Dibahas kapan? | Nanti | Nanti |

### Kenapa Ini Penting:

- Arrow function **tidak bisa** digunakan di semua situasi
- Khususnya saat bekerja dengan **objects** dan `this` keyword
- Ini alasan kenapa kita **tidak** pakai arrow untuk semua function
- Topik `this` akan dibahas **mendetail** di section berikutnya

### Poin Penting:
- Arrow function **TIDAK punya `this` keyword sendiri**
- Ini perbedaan **fundamental** yang membedakan arrow dari function biasa
- `this` akan dibahas detail nanti — tidak perlu khawatir sekarang
- Karena tidak punya `this`, arrow tidak cocok untuk semua situasi
- Untuk sekarang: **pakai arrow hanya untuk one-liner sederhana**

> **Analogi Sederhana**: Bayangkan kamu ikut rapat keluarga. Function biasa = kamu **diperkenalkan** sebagai anggota keluarga (punya `this` = identitas sendiri). Arrow function = kamu **ikut-ikutan** identitas orang tua kamu (tidak punya identitas sendiri). Kadang ini bagus, kadang tidak — tergantung situasi!

![Gambar: Arrow Function dan this Keyword](./images/23-arrow-this-keyword.jpg)

---

## BAGIAN 7: Mana yang Sebaiknya Dipakai?

### Apa yang terjadi?
Instruktur memberikan panduan praktis: **mana jenis function** yang sebaiknya dipakai di kursus ini.

### Panduan untuk Kursus Ini:

| Jenis Function | Kapan Pakai | Frekuensi |
|---------------|-------------|-----------|
| **Arrow Function** | One-liner sederhana saja | Kadang |
| **Function Expression** | Sebagian besar function | Paling sering |
| **Function Declaration** | Kalau butuh hoisting | Sesekali |

### Catatan Instruktur:
- Di kursus ini: **Expression paling sering dipakai**
- Arrow: **hanya untuk one-liner** sederhana
- Declaration: masih dipakai, tapi tidak sebanyak expression
- Arrow function **sangat penting** dan instruktur pakai sepanjang waktu di project nyata
- Tapi **belum saatnya** untuk arrow di semua situasi karena `this` keyword

### Mengapa Tidak Arrow Semua?
1. Arrow tidak punya `this` → masalah di objects nanti
2. Belum semua implikasinya bisa dipahami di tahap ini
3. Learning itu **tidak linear** — topik dibangun bertahap
4. Kalau semua dijelaskan sekarang → **overwhelmed dan stress**!

### Poin Penting:
- **Expression** = yang paling sering dipakai di kursus ini
- **Arrow** = cuma untuk one-liner sederhana
- **Declaration** = masih dipakai sesekali
- Jangan pakai arrow untuk **semuanya** — ada implikasi `this` keyword
- Topik dibangun **bertahap** — sabar dulu!

> **Analogi Sederhana**: Bayangkan kamu belajar masak. Untuk sekarang, kamu pakai **pisau biasa** (expression) untuk kebanyakan bahan. Kadang pakai **blender** (arrow) untuk hal sederhana (bukan berarti blender jelek — blender sangat berguna!). Tapi untuk teknik-teknik advanced, kamu belum siap pakai blender untuk semuanya karena belum paham cara kerjanya sepenuhnya. Sabar, nanti akan diajarkan!

![Gambar: Kapan Pakai Apa](./images/23-kapan-pakai-apa.jpg)

---

## BAGIAN 8: Ringkasan — Cheat Sheet Arrow Functions

### Cheat Sheet:

```
ARROW FUNCTION SINTAKS:

  1 param, 1 baris:   n => n * 2
  2+ param, 1 baris:  (a, b) => a + b
  0 param:            () => console.log("hi")
  banyak baris:       (x) => { ... return ... }

KELEBIHAN:
  - Lebih singkat dari function expression
  - Implicit return (1 baris)
  - Cocok untuk callback (dibahas nanti)
  - Bagian dari ES6 (JavaScript modern)

KEKURANGAN:
  - Tidak punya this keyword sendiri
  - Tidak cocok untuk method object
  - Makin kompleks = makin panjang (kehilangan keunggulan)
```

### Poin-Poin Penting dari Seluruh Transkrip:

1. Arrow function = **jenis ketiga** function di JavaScript (ES6)
2. Arrow = **special form** of function expression (lebih singkat)
3. Pakai simbol **`=>`** (panah) — itulah kenapa namanya arrow
4. **Implicit return** — 1 baris otomatis return tanpa keyword
5. **1 parameter** = tanpa `()`, **2+ parameter** = wajib `()`
6. **Banyak baris** = perlu `{ }` dan `return` eksplisit
7. Arrow **tidak punya `this` keyword** — warisi dari luar
8. Di kursus ini: pakai arrow **hanya untuk one-liner sederhana**
9. Function expression = yang **paling sering** dipakai
10. Learning **tidak linear** — `this` keyword dibahas nanti

> **Analogi Terakhir**: Bayangkan kamu punya 3 alat transportasi. **Declaration** = mobil (fleksibel, bisa kemana saja), **Expression** = motor (praktis, kebanyakan situasi), **Arrow** = sepeda (super ringan untuk jarak pendek, tapi nggak bisa untuk semua medan). Kamu tidak bisa cuma pakai sepeda untuk semua perjalanan — kadang butuh motor atau mobil. Tapi sepeda tetap **sangat berguna** untuk jarak pendek!

![Gambar: Ringkasan Arrow Functions](./images/23-ringkasan-arrow-functions.jpg)
