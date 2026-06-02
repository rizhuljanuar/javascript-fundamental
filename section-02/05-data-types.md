# Data Types (Tipe Data) di JavaScript

> Transkrip ini menjelaskan **7 tipe data primitive** di JavaScript, cara kerja **dynamic typing**, cara **mengomentari kode**, dan operator **typeof**. Bayangkan kamu sedang mengenal berbagai jenis "kotak penyimpanan" — tiap kotak punya bentuk dan aturan berbeda untuk menyimpan barang yang berbeda.

---

## BAGIAN 1: Dua Kelompok Besar Value — Object vs Primitive

### Apa yang terjadi?
Instruktur menjelaskan bahwa di JavaScript, setiap value itu hanya salah satu dari dua kelompok: **Object** atau **Primitive**.

### Istilah Teknis:
- **Primitive** = Tipe data dasar/sederhana. Bayangkan seperti **benda tunggal** — satu buah apel, satu buah pensil, satu buah kertas.
- **Object** = Tipe data kompleks yang bisa menyimpan banyak data sekaligus. Bayangkan seperti **lemari** yang punya banyak laci, dan tiap laci bisa menyimpan benda berbeda.

### Visual:
```
SEMUA VALUE di JavaScript
├── Primitive (7 jenis)  ← Kita fokus di sini dulu!
│   ├── Number
│   ├── String
│   ├── Boolean
│   ├── Undefined
│   ├── Null
│   ├── Symbol
│   └── BigInt
└── Object               ← Dipelajari nanti
```

> **Analogi**: Bayangkan semua barang di dunia itu hanya dua jenis: **barang tunggal** (primitive) dan **wadah/keranjang** (object). Satu buah apel = primitive. Satu keranjang buah = object. Untuk sekarang kita belajar barang tunggal dulu.

![Gambar: Primitive vs Object](./images/05-primitive-vs-object.jpg)

---

## BAGIAN 2: 7 Tipe Data Primitive

### Istilah Teknis & Penjelasan Masing-Masing:

### 1. Number (Angka)
- Semua angka di JavaScript bertipe **Number**
- **Selalu** angka desimal (floating point), walau tidak terlihat
- `23` sama dengan `23.0` — keduanya bertipe Number
- Tidak ada perbedaan antara "bilangan bulat" dan "desimal" seperti di bahasa lain

```javascript
let age = 23;       // Number (23.0 di dalam memori)
let temp = 37.5;    // Number
let negatif = -10;  // Number
```

> **Analogi**: Number itu seperti **timbangan digital** — bisa menimbang 23 kg atau 23.5 kg, tapi semuanya ditangani oleh satu alat yang sama. Di JavaScript tidak ada timbangan khusus untuk "bilangan bulat" dan "bilangan desimal" — semuanya pakai Number.

---

### 2. String (Teks)
- Urutan karakter (huruf, angka, simbol) yang digunakan untuk teks
- **WAJIB** pakai tanda kutip: `"..."` atau `'...'`
- Kalau tidak pakai kutip, JavaScript kira itu nama variable!

```javascript
let nama = 'Jonas';        // String pakai kutip satu
let sapaan = "Hello!";     // String pakai kutip dua
// let salah = Jonas;      // ERROR! JavaScript kira Jonas itu variable
```

> **Analogi**: String itu seperti **surat dalam amplop**. Tanda kutip itu amplopnya — tanpa amplop, isinya bakal hilang bercampur dengan yang lain. Kalau kamu tulis `Jonas` tanpa kutip, JavaScript kira kamu memanggil seseorang bernama Jonas (variable), bukan menulis kata "Jonas".

### PENTING: String vs Variable!
```
'Jonas'   → String (teks "Jonas")    ← pakai kutip
Jonas     → Variable bernama Jonas    ← tanpa kutip

Kalau variable Jonas belum dibuat → ReferenceError!
```

---

### 3. Boolean (Logika Benar/Salah)
- Hanya bisa berisi **`true`** (benar) atau **`false`** (salah)
- Digunakan untuk mengambil keputusan dalam kode
- Ditulis **tanpa kutip** (karena bukan string!)

```javascript
let javascriptIsFun = true;     // Boolean
let isStudent = false;          // Boolean
// let salah = 'true';          // Ini STRING, bukan Boolean!
```

> **Analogi**: Boolean itu seperti **saklar lampu** — cuma bisa ON (true) atau OFF (false). Tidak ada "setengah nyala". Dipakai untuk keputusan: "Apakah lampu nyala? Ya/tidak."

---

### 4. Undefined (Belum Didefinisikan)
- Value yang diberikan ke variable yang **dibuat tapi belum diisi**
- Artinya: "kotak sudah ada, tapi masih kosong"
- Otomatis diberikan JavaScript saat variable tidak diisi

```javascript
let children;              // Variable dibuat tanpa isi
console.log(children);     // Output: undefined
console.log(typeof children); // Output: "undefined"
```

> **Analogi**: Undefined itu seperti **kotak baru yang masih kosong**. Kamu sudah beli kotaknya, sudah tulis labelnya, tapi belum taruh apa-apa di dalamnya. Kotak itu "ada" tapi "kosong".

---

### 5. Null (Kosong, tapi Sengaja)
- Mirip undefined (kosong), tapi **sengaja dikosongkan**
- Perbedaan detail dari undefined akan dibahas nanti
- Yang perlu tahu sekarang: null = "nilai kosong yang disengaja"

```javascript
let job = null;  // Sengaja dikosongkan
```

> **Analogi**: Null itu seperti **kotak yang isinya sengaja dikeluarkan**. Bukan "belum diisi" (undefined), tapi "sudah dikeluarkan dengan sengaja". Beda tipis, tapi penting!

---

### 6. Symbol (Nilai Unik)
- Diperkenalkan di ES2015
- Membuat value yang **benar-benar unik** dan tidak bisa diubah
- Jarang dipakai untuk pemula — akan dibahas di akhir kursus

```javascript
let id = Symbol('id');  // Value unik yang tidak bisa sama dengan Symbol lain
```

> **Analogi**: Symbol itu seperti **sidik jari** — setiap Symbol itu unik, tidak ada yang sama persis, dan tidak bisa diubah.

---

### 7. BigInt (Angka Sangat Besar)
- Diperkenalkan di ES2020
- Untuk angka yang **terlalu besar** untuk ditangani Number biasa
- Akan dibahas di section lain

```javascript
let angkaRaksasa = 9007199254740991n;  // BigInt (pakai 'n' di akhir)
```

> **Analogi**: BigInt itu seperti **truk pengangkut** — kalau Number biasa seperti mobil biasa yang cuma muat beberapa penumpang, BigInt itu truk besar yang bisa muat barang sangat banyak.

### Ringkasan 7 Tipe Data:
| Tipe | Isi | Contoh | Analogi |
|---|---|---|---|
| **Number** | Angka (semua) | `23`, `3.14` | Timbangan |
| **String** | Teks | `'Jonas'`, `"Hello"` | Surat dalam amplop |
| **Boolean** | true / false | `true`, `false` | Saklar lampu |
| **Undefined** | Belum diisi | `let x;` | Kotak kosong baru |
| **Null** | Sengaja kosong | `null` | Isi kotak dikeluarkan |
| **Symbol** | Unik, tak berubah | `Symbol('id')` | Sidik jari |
| **BigInt** | Angka super besar | `9007199254740991n` | Truk raksasa |

![Gambar: 7 Tipe Data Primitive](./images/05-tujuh-tipe-data.jpg)

---

## BAGIAN 3: Dynamic Typing (Tipe Dinamis)

### Apa yang terjadi?
Instruktur menjelaskan bahwa JavaScript punya fitur **dynamic typing** — variable bisa berganti tipe data secara otomatis.

### Istilah Teknis:
- **Dynamic Typing** = Variable tidak "terkunci" pada satu tipe data. Kamu tidak perlu menyebutkan tipe data saat membuat variable. JavaScript otomatis menentukan tipe data berdasarkan value-nya. Dan value bisa diganti dengan tipe yang berbeda nanti.
- **Static Typing** = (di bahasa lain) Harus menyebutkan tipe data saat membuat variable, dan tidak bisa diganti.

### Konsep Penting:
> **Yang punya tipe = VALUE, bukan variable!**

```
Variable = Kotak (tidak punya tipe tetap)
Value   = Isi kotak (INI yang punya tipe)

Saat kamu taruh Number ke kotak → kotak berisi Number
Saat kamu ganti isi dengan String → kotak berisi String
Kotaknya tetap sama, yang berubah isinya!
```

### Contoh Dynamic Typing:
```javascript
let x = 23;              // x menyimpan Number
console.log(typeof x);   // "number"

x = 'Jonas';             // x sekarang menyimpan String! (tidak error!)
console.log(typeof x);   // "string"

// Kotaknya sama, tapi isi berubah dari Number ke String
```

### Reassign Variable (Ganti Isi Kotak):
```javascript
let javascriptIsFun = true;       // Buat variable (pakai let)
console.log(typeof javascriptIsFun); // "boolean"

javascriptIsFun = 'YES!';         // Ganti isi — TANPA let!
console.log(typeof javascriptIsFun); // "string" — Berubah!
```

### PENTING: `let` hanya saat pertama kali!
```javascript
let age = 23;      // PERTAMA KALI: pakai let
age = 24;          // KEDUA KALI dst: TIDAK pakai let lagi!
// let age = 24;   // SALAH! Tidak boleh buat ulang variable
```

> **Analogi**: Dynamic typing itu seperti **kotak serbaguna**. Kamu bisa taruh buku dulu, nanti ganti jadi baju, lalu ganti jadi sepatu. Kotaknya sama, isinya bebas berubah. Di bahasa lain (static typing), kotaknya cuma bisa diisi satu jenis barang saja — kalau kotak buku, ya cuma buku selamanya.

### Keuntungan & Risiko:
| Keuntungan | Risiko |
|---|---|
| Fleksibel, gampang dipakai | Bisa bikin bug yang susah ditemukan |
| Tidak perlu tulis tipe data | Bisa ganti tipe tanpa sengaja |
| Kode lebih singkat | Bug karena tipe data berubah tak terduga |

![Gambar: Dynamic Typing](./images/05-dynamic-typing.jpg)

---

## BAGIAN 4: Code Commenting (Memberi Komentar pada Kode)

### Apa yang terjadi?
Sebelum masuk ke praktik data types, instruktur menjelaskan cara **mengomentari kode**.

### Istilah Teknis:
- **Comment (Komentar)** = Teks yang ditulis di dalam file kode tapi **diabaikan oleh JavaScript**. Bayangkan seperti **catatan di margin buku** — bukan bagian dari cerita, tapi membantu pembaca memahami.

### Dua Jenis Comment:

#### 1. Single-line Comment (Satu Baris)
```javascript
// Ini komentar satu baris
let age = 23; // Ini juga komentar di akhir baris
```
- Pakai `//`
- JavaScript mengabaikan semua teks setelah `//` sampai akhir baris
- Shortcut di VS Code: `Ctrl + /` (atau `Cmd + /`)

#### 2. Multi-line Comment (Banyak Baris)
```javascript
/* Ini komentar
   yang bisa beberapa baris
   semua ini diabaikan JavaScript */
let age = 23;
```
- Mulai dengan `/*` dan akhiri dengan `*/`
- Cocok untuk komentar panjang atau menonaktifkan banyak baris kode sekaligus

### Kegunaan Comment:
| Kegunaan | Contoh |
|---|---|
| Menjelaskan kode | `// Menghitung total harga` |
| Membagi kode menjadi bagian | `// === SECTION: Variables ===` |
| Menonaktifkan kode sementara | `// console.log('test');` |
| Menyimpan referensi | `/* kode lama sebagai referensi */` |

> **Analogi**: Comment itu seperti **sticky note (kertas catatan)** yang kamu tempel di buku catatanmu. Catatanmu (kode) tetap bisa dibaca, tapi sticky note-nya tidak jadi bagian dari pelajaran. Comment membantu kamu dan orang lain mengerti apa yang kode itu lakukan.

![Gambar: Code Commenting](./images/05-code-commenting.jpg)

---

## BAGIAN 5: Operator `typeof` — Cek Tipe Data

### Apa yang terjadi?
Instruktur memperkenalkan operator `typeof` untuk mengecek tipe data suatu value.

### Istilah Teknis:
- **`typeof`** = Operator yang mengembalikan tipe data dari suatu value. Bayangkan seperti **alat pemindai/scaner** — kamu arahkan ke suatu benda, dan alat itu memberitahu jenisnya.

### Cara Pakai:
```javascript
console.log(typeof true);                  // "boolean"
console.log(typeof 23);                    // "number"
console.log(typeof 'Jonas');               // "string"
console.log(typeof javascriptIsFun);       // "boolean" (cek variable)
console.log(typeof undefined);             // "undefined"
```

### Hasil `typeof` untuk Semua Tipe:
| Value | `typeof` Hasil | Keterangan |
|---|---|---|
| `23` | `"number"` | Normal |
| `'Jonas'` | `"string"` | Normal |
| `true` | `"boolean"` | Normal |
| `undefined` | `"undefined"` | Normal |
| `null` | `"object"` | **BUG!** Seharusnya `"null"` |
| `Symbol('id')` | `"symbol"` | Normal |
| `9007199254740991n` | `"bigint"` | Normal |

### BUG Penting: `typeof null` = `"object"`
```javascript
console.log(typeof null);  // "object" — INI BUG!
// Seharusnya: "null"
```

> Ini adalah **bug terkenal** di JavaScript yang sudah ada sejak awal dan **tidak diperbaiki** karena alasan "legacy" (kompatibilitas dengan kode lama). Jadi ingat: `typeof null` mengembalikan `"object"`, padahal `null` itu **bukan object**!

> **Analogi**: `typeof` itu seperti **mesin pemindai barang**. Kamu masukkan barang, dia kasih tahu jenisnya. Tapi mesin ini punya satu kerusakan kecil — kalau kamu pindai "kotak kosong" (`null`), dia bilang itu "lemari" (`object`). Ini bug pabrik yang tidak diperbaiki karena sudah terlalu banyak orang yang bergantung pada "kerusakan" ini.

---

## BAGIAN 6: Praktik — Undefined dan Reassign

### Apa yang terjadi?
Instruktur menunjukkan contoh `undefined` dan cara mengisi ulang variable yang tadinya kosong.

### Contoh Kode:
```javascript
let year;                     // Deklarasi tanpa isi → undefined
console.log(year);            // undefined
console.log(typeof year);     // "undefined"

year = 1991;                  // Isi variable (reassign — tanpa let!)
console.log(typeof year);     // "number" — Dynamic typing bekerja!
```

### Penjelasan Langkah:
1. `let year;` → Buat kotak bernama "year", tapi kosong → `undefined`
2. `console.log(year)` → Menampilkan `undefined` (kosong)
3. `console.log(typeof year)` → Menampilkan `"undefined"`
4. `year = 1991` → Masukkan angka ke kotak yang sama (tanpa `let`!)
5. `console.log(typeof year)` → Sekarang `"number"` — tipe berubah!

> **Ingat**: Undefined itu aneh karena **value-nya undefined dan type-nya juga undefined**. Kedua-duanya `undefined`. Ini berbeda dari tipe lain (misal value `23`, tipenya `"number"` — berbeda kata).

---

## RINGKASAN AKHIR

### Cheat Sheet Tipe Data:
```
NUMBER    → 23, 3.14, -7, 0        → Semua angka (selalu desimal)
STRING    → 'Jonas', "Hello"       → Teks (WAJIB kutip!)
BOOLEAN   → true, false            → Hanya 2 pilihan
UNDEFINED → (otomatis kalau kosong) → Kotak masih kosong
NULL      → null                   → Sengaja dikosongkan
SYMBOL    → Symbol('id')           → Unik, tidak berubah (jarang dipakai)
BIGINT    → 9007199254740991n      → Angka super besar (jarang dipakai)
```

### 3 Tipe Paling Penting (Paling Sering Dipakai):
```
1. Number   → Angka
2. String   → Teks
3. Boolean  → true/false
```

### Konsep-Konsep Kunci:
| Konsep | Penjelasan | Analogi |
|---|---|---|
| **Primitive** | Tipe data sederhana | Barang tunggal |
| **Object** | Tipe data kompleks | Lemari multi-laci |
| **Dynamic Typing** | Variable bisa berganti tipe | Kotak serbaguna |
| **`typeof`** | Cek tipe data | Mesin pemindai |
| **Reassign** | Ganti isi variable (tanpa `let`) | Ganti isi kotak |
| **Comment** | Teks diabaikan JavaScript | Sticky note |
| **`typeof null` bug** | Menghasilkan `"object"` | Bug pabrik tidak diperbaiki |

### Aturan Penting:
```
1. String WAJIB pakai kutip ('Jonas' atau "Jonas")
2. Boolean ditulis tanpa kutip (true, bukan 'true')
3. let hanya saat pertama kali buat variable
4. Reassign tanpa let: variable = newValue;
5. Variable kosong otomatis bernilai undefined
6. typeof null = "object" (BUG, bukan sebenarnya)
7. Kode dijalankan dari ATAS ke BAWAH
```

![Gambar: Ringkasan Data Types](./images/05-ringkasan-data-types.jpg)
