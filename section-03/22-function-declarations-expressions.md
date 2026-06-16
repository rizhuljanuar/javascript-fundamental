# Function Declarations vs Function Expressions

> Transkrip ini menjelaskan **dua cara** menulis function di JavaScript: **Function Declaration** dan **Function Expression**. Declaration pakai keyword `function` + nama langsung, Expression simpan function anonymous (tanpa nama) ke variabel. Perbedaan utama ada di **hoisting** — Declaration bisa dipanggil sebelum didefinisikan, Expression tidak. Konsep kunci: **functions are just values**.

---

## BAGIAN 1: Function Declaration

### Apa yang terjadi?
Instruktur membuat function pertama menggunakan **Function Declaration** — cara yang sudah kita pelajari di video sebelumnya. Function ini menghitung umur berdasarkan tahun lahir.

### Istilah Teknis:
- **Function Declaration** = Cara menulis function dengan keyword `function` diikuti **nama function** langsung. Seperti mendeklarasikan nama di **KTP** — kamu punya nama resmi yang bisa dilihat siapapun.

### Kode:

```javascript
// Function Declaration
function calcAge1(birthYear) {
  return 2037 - birthYear;
}

const age1 = calcAge1(1991);
console.log(age1);  // 46
```

### Penyederhanaan Return:

```javascript
// CARA 1: Simpan di variabel dulu, lalu return
function calcAge1(birthYear) {
  const age = 2037 - birthYear;
  return age;
}

// CARA 2: Langsung return expression (LEBIH SINGKAT!)
function calcAge1(birthYear) {
  return 2037 - birthYear;  // langsung return hasil operasi
}
```

### Poin Penting:
- Function Declaration = keyword `function` + **nama** + parameter + body
- Bisa langsung return **expression** tanpa simpan di variabel dulu
- Hasil return bisa ditangkap di variabel (`const age1 = calcAge1(1991)`)
- Ini cara yang sudah kita pelajari sebelumnya

> **Analogi Sederhana**: Bayangkan kamu daftar kuliah. Kamu isi formulir dengan **nama lengkap** kamu (Function Declaration). Universitas punya catatan resmi atas nama kamu. Siapapun bisa cari kamu berdasarkan nama itu.

![Gambar: Function Declaration](./images/22-function-declaration.jpg)

---

## BAGIAN 2: Function Expression

### Apa yang terjadi?
Instruktur menunjukkan cara KEDUA menulis function: **Function Expression** — function **tanpa nama** (anonymous) yang disimpan di variabel.

### Istilah Teknis:
- **Function Expression** = Function **tanpa nama** (anonymous) yang disimpan di **variabel**. Seperti menulis resep masakan **tanpa nama** dan taruh di **kotak berlabel** — orang cari kotaknya, bukan resepnya.
- **Anonymous Function** = Function yang tidak punya nama. Hanya keyword `function` + parameter + body.

### Kode:

```javascript
// Function Expression
const calcAge2 = function(birthYear) {
  return 2037 - birthYear;
};

const age2 = calcAge2(1991);
console.log(age2);  // 46 (hasilnya SAMA dengan Declaration!)
```

### Perhatikan Bedanya:

```javascript
// DECLARATION: function punya NAMA
function calcAge1(birthYear) { ... }
//         ^^^^^^^^^ — nama function

// EXPRESSION: function TANPA nama, disimpan di variabel
const calcAge2 = function(birthYear) { ... };
//    ^^^^^^^^^ — nama VARIABEL, bukan nama function
//                ^^^^^^^^ — anonymous (tanpa nama)
```

### Poin Penting:
- Function Expression = variabel menyimpan function **anonymous** (tanpa nama)
- Cara panggilnya **SAMA PERSIS** dengan Declaration: `calcAge2(1991)`
- Hasilnya juga **SAMA PERSIS** — 46
- Expression wajib diakhiri **titik koma `;`** karena itu assignment statement
- Declaration tidak butuh `;` setelah `}`

> **Analogi Sederhana**: Bayangkan kamu punya resep masakan rahasia. Kamu tidak kasih nama resepnya, tapi kamu taruh di **kotak** yang kamu label "Resep Spesial". Orang cari **kotak** itu (variabel), bukan nama resepnya (anonymous).

![Gambar: Function Expression](./images/22-function-expression.jpg)

---

## BAGIAN 3: Side by Side — Perbandingan Langsung

### Apa yang terjadi?
Instruktur membandingkan kedua cara secara langsung untuk memperjelas perbedaannya.

### Perbandingan Kode:

```javascript
// ==================== DECLARATION ====================
function calcAge1(birthYear) {       // keyword function + NAMA
  return 2037 - birthYear;           // body + return
}                                    // tidak perlu ;
const age1 = calcAge1(1991);        // panggil dengan nama function

// ==================== EXPRESSION ====================
const calcAge2 = function(birthYear) {  // variabel = anonymous function
  return 2037 - birthYear;              // body + return (sama!)
};                                       // PERLU ; karena assignment!
const age2 = calcAge2(1991);           // panggil dengan nama variabel
```

### Tabel Perbandingan:

| Aspek | Declaration | Expression |
|-------|-------------|------------|
| Sintaks | `function nama() {}` | `const nama = function() {};` |
| Nama function? | Punya nama | Anonymous (tanpa nama) |
| Disimpan di variabel? | Tidak perlu | Wajib! |
| Titik koma `;`? | Tidak perlu setelah `}` | Wajib setelah `};` |
| Cara panggil | Sama: `namaFn()` | Sama: `namaFn()` |
| Hasilnya? | Sama | Sama |
| Hoisting? | **Ya** | **Tidak** |

### Poin Penting:
- Keduanya **cara panggil dan hasil SAMA** — cuma cara nulis yang beda
- Declaration: function punya nama sendiri
- Expression: function anonymous disimpan di variabel
- Keduanya **harus kamu kuasai** — tidak boleh cuma pilih satu

![Gambar: Side by Side Comparison](./images/22-side-by-side.jpg)

---

## BAGIAN 4: Functions Are Just Values

### Apa yang terjadi?
Instruktur menjelaskan konsep **fundamental**: function itu hanyalah **value** (nilai), sama seperti number, string, atau boolean. Karena itu, function bisa disimpan di variabel.

### Istilah Teknis:
- **Functions are Values** = Function bukan tipe data terpisah, tapi sebuah **nilai** yang bisa disimpan, dipassing, dan direturn. Bayangkan function itu seperti **uang** — uang itu value. Kamu bisa simpan di dompet (variabel), transfer ke orang (passing), atau terima dari orang (return).

### Contoh: Semua adalah Values

```javascript
const nama  = "Jonas";                              // value: string
const umur  = 46;                                   // value: number
const aktif = true;                                 // value: boolean
const fungsi = function(x) { return x + 1; };      // value: function!
```

### Kenapa Ini Penting?

Karena function = value:
1. **Bisa disimpan** di variabel (itu yang Expression lakukan!)
2. **Bisa dipassing** sebagai argument ke function lain
3. **Bisa direturn** dari function lain
4. **Bisa disimpan** di array atau object

### Poin Penting:
- Function **bukan tipe data** — function adalah **value**
- Sama seperti `"Jonas"` (string) atau `46` (number) itu value
- Karena function = value, kita bisa simpan di variabel (Expression)
- Konsep ini akan **sangat penting** nanti saat deep dive ke functions
- Inilah kenapa Expression bisa bekerja: karena function-nya adalah value yang di-assign ke variabel

> **Analogi Sederhana**: Bayangkan **uang**. Uang itu value. Kamu bisa simpan di dompet (variabel), kasih ke teman (passing sebagai argument), terima dari teman (return dari function). Function itu sama — dia juga value yang bisa dipindah-pindah!

![Gambar: Functions Are Values](./images/22-functions-are-values.jpg)

---

## BAGIAN 5: Hoisting — Panggil Sebelum Definisi

### Apa yang terjadi?
Instruktur menjelaskan perbedaan **PALING PRAKTIS** antara Declaration dan Expression: **hoisting**. Declaration bisa dipanggil **sebelum** didefinisikan di kode, Expression **tidak bisa**.

### Istilah Teknis:
- **Hoisting** = Proses JavaScript yang **memindahkan** function declaration ke **atas** secara otomatis sebelum kode dijalankan. Bayangkan **elevator** — function Declaration otomatis naik ke lantai atas (awal kode), jadi bisa diakses dari mana saja.

### Declaration: Hoisting BERFUNGSI

```javascript
// Panggil SEBELUM definisi — WORKS!
const age1 = calcAge1(1991);    // ✅ Bisa! Hasil: 46

function calcAge1(birthYear) {  // Definisi ada di bawah
  return 2037 - birthYear;
}
```

### Expression: Hoisting TIDAK BERFUNGSI

```javascript
// Panggil SEBELUM definisi — ERROR!
const age2 = calcAge2(1991);              // ❌ ERROR!

const calcAge2 = function(birthYear) {    // Definisi ada di bawah
  return 2037 - birthYear;
};
// Error: Cannot access calcAge2 before initialization
```

### Kenapa Declaration Bisa Tapi Expression Tidak?

| Declaration | Expression |
|-------------|------------|
| JS **hoisting**: pindahkan function ke atas otomatis | **Tidak ada hoisting**: variabel `calcAge2` belum punya nilai |
| Function sudah **ada** sebelum kode jalan | Function **baru ada** saat baris itu dieksekusi |
| Bisa dipanggil dari **mana saja** | Hanya bisa dipanggil **setelah** baris definisi |

### Poin Penting:
- **Hoisting** = JS memindahkan Declaration ke atas otomatis
- Declaration: **boleh** dipanggil sebelum definisi
- Expression: **TIDAK boleh** dipanggil sebelum definisi (error!)
- Hoisting detail lengkap akan dibahas di section berikutnya
- Meskipun Declaration bisa, **tidak selalu bagus** untuk panggil sebelum definisi

> **Analogi Sederhana**: Bayangkan kamu mau pinjam buku di perpustakaan. **Declaration** = buku yang sudah ada di rak dari awal (hoisting), jadi kamu bisa pinjam kapan saja bahkan sebelum petugas catat. **Expression** = buku yang baru datang, kamu harus tunggu petugas proses dulu baru bisa pinjam — kalau minta sebelum diproses, ditolak!

![Gambar: Hoisting Visual](./images/22-hoisting.jpg)

---

## BAGIAN 6: Mana yang Harus Dipakai?

### Apa yang terjadi?
Instruktur menjawab pertanyaan: "Mana yang sebaiknya dipakai?" Jawabannya: **terserah preferensi pribadi**, tapi kamu **harus tahu keduanya**.

### Preferensi Instruktur:
- Lebih suka **Function Expression** karena:
  1. Memaksa struktur rapi: definisikan semua function dulu, baru panggil
  2. Semua disimpan di variabel (baik values maupun functions)
  3. Lebih konsisten dan terstruktur

### Tapi:

- Banyak developer lain **lebih suka Declaration**
- **Keduanya valid** — tidak ada yang salah
- Pilihan = **preferensi pribadi**

### Yang PALING PENTING:

1. **Kamu harus tahu KEDUANYA** — tidak boleh cuma pilih satu dan lupa yang lain
2. Keduanya punya **tempatnya** di JavaScript
3. Kamu akan **melihat keduanya** di codebase orang lain
4. Harus bisa **mengenali dan membedakan** keduanya

### Poin Penting:
- Pilihan Declaration vs Expression = **preferensi pribadi**
- Instruktur lebih suka Expression (struktur rapi)
- Developer lain lebih suka Declaration (fleksibel)
- **HARUS tahu keduanya** — tidak boleh cuma satu
- Keduanya punya **kegunaan** di JavaScript

> **Analogi Sederhana**: Bayangkan kamu mau nulis surat. Ada yang suka pakai **bolpoin biru** (Declaration), ada yang suka **bolpoin hitam** (Expression). Keduanya menghasilkan surat yang sama. Tapi kamu harus bisa baca tulisan biru DAN hitam — kalau cuma bisa baca satu, kamu bingung baca surat orang lain!

---

## BAGIAN 7: Ringkasan — Cheat Sheet

### Cheat Sheet:

```
DECLARATION:                        EXPRESSION:
function namaFn(param) {            const namaFn = function(param) {
  return ...;                         return ...;
}                                   };

- Punya nama function               - Anonymous (tanpa nama)
- Tidak perlu ;                     - Perlu ; di akhir
- Hoisting: YA                      - Hoisting: TIDAK
- Bisa dipanggil sebelum definisi   - Harus definisi dulu baru panggil
```

### Poin-Poin Penting dari Seluruh Transkrip:

1. **Dua cara** menulis function: Declaration dan Expression
2. **Declaration** = `function nama() {}` — punya nama, bisa hoisting
3. **Expression** = `const nama = function() {};` — anonymous, simpan di variabel
4. **Hasilnya SAMA** — cara panggil dan output identik
5. **Function = value** — bisa disimpan di variabel, dipassing, direturn
6. **Hoisting** = Declaration bisa dipanggil sebelum definisi, Expression tidak
7. **Return bisa disederhanakan** — langsung return expression tanpa variabel perantara
8. **Parameter** = placeholder di definisi, **Argument** = nilai asli saat panggil
9. **Pilihan** = preferensi pribadi, tapi harus tahu **keduanya**
10. Keduanya punya **tempat** di JavaScript dan akan dipakai sepanjang kursus

> **Analogi Terakhir**: Bayangkan dua cara membuat kopi: **mesin espresso** (Declaration — cepat, siap pakai kapan saja) vs **manual pour-over** (Expression — harus siapin dulu baru bisa pakai). Keduanya bikin kopi yang enak. Kamu pilih yang mana terserah, tapi kamu harus tau cara pakai keduanya kalau mau jadi barista (developer) yang handal!

![Gambar: Ringkasan Declaration vs Expression](./images/22-ringkasan-declaration-expression.jpg)
