# Values dan Variables (Nilai dan Variabel)

> Transkrip ini menjelaskan konsep paling dasar dalam JavaScript: **values** (nilai) dan **variables** (variabel). Bayangkan kamu sedang belajar menabung uang ke dalam celengan — uangnya itu "value", celengannya itu "variable".

---

## BAGIAN 1: Apa Itu Value (Nilai)?

### Apa yang terjadi?
Instruktur membersihkan kode sebelumnya, lalu mulai menjelaskan konsep **value** — unit informasi paling dasar dalam pemrograman.

### Istilah Teknis:
- **Value (Nilai)** = Sepotong data. Unit informasi paling kecil di JavaScript. Bayangkan seperti **satu buah kata** atau **satu buah angka** yang kamu tulis di kertas.

### Contoh Value:
```javascript
console.log('Jonas');   // 'Jonas' adalah value (teks)
console.log(23);        // 23 adalah value (angka)
console.log(40 + 8 + 23 - 10);  // 40, 8, 23, 10 adalah value terpisah, hasilnya 61 juga value
```

### Penjelasan:
- `'Jonas'` → Value berupa teks (string)
- `23` → Value berupa angka (number)
- `40 + 8 + 23 - 10` → Empat value berbeda yang disatukan operator matematika, jadi satu value hasil: `61`

> **Analogi**: Value itu seperti **isi pesan** di WhatsApp. Bisa berupa teks ("halo"), angka (23), atau hasil hitungan (40+8 = 48). Value adalah **"bata" paling kecil** yang membangun seluruh bangunan kode kamu.

![Gambar: Apa Itu Value](./images/04-apa-itu-value.jpg)

---

## BAGIAN 2: Apa Itu Variable (Variabel)?

### Apa yang terjadi?
Instruktur menjelaskan bahwa value bisa disimpan ke dalam **variable** agar bisa dipakai berulang-ulang.

### Istilah Teknis:
- **Variable (Variabel)** = Tempat menyimpan value. Bayangkan seperti **kotak penyimpanan (box)** yang dikasih **label/nama**. Kamu taruh sesuatu ke dalam kotak, tulis labelnya, nanti kalau butuh tinggal baca labelnya.
- **Declare (Deklarasi)** = Membuat variable baru. Bayangkan seperti **membeli kotak baru** dan menulis label di atasnya.
- **Assign (Menetapkan)** = Memasukkan value ke variable. Bayangkan seperti **memasukkan barang ke dalam kotak**.
- **`let`** = Kata kunci untuk membuat variable baru di JavaScript. Bayangkan seperti **perintah "BUAT kotak baru"**.

### Kode yang Ditulis:
```javascript
let firstName = 'Jonas';
```

### Penjelasan Baris Per Baris:
| Bagian | Kode | Arti |
|---|---|---|
| Kata kunci | `let` | "Buat kotak baru..." |
| Nama variable | `firstName` | "...dengan label firstName..." |
| Operator | `=` | "...masukkan..." |
| Value | `'Jonas'` | "...isi berupa kata Jonas" |

> **Analogi Kotak**:
> ```
> ┌─────────────────────┐
> │  Label: firstName   │  ← Nama variable
> │                     │
> │  Isi: 'Jonas'       │  ← Value yang disimpan
> └─────────────────────┘
> ```
> Kamu punya kotak bernama `firstName`. Di dalamnya ada value `'Jonas'`. Kalau nanti kamu butuh nama ini, tinggal panggil `firstName` — tidak perlu tulis 'Jonas' lagi!

![Gambar: Variable Seperti Kotak](./images/04-variable-seperti-kotak.jpg)

---

## BAGIAN 3: Menggunakan Variable (Membaca Isi Kotak)

### Apa yang terjadi?
Instruktur menggunakan variable `firstName` di dalam `console.log()` untuk menampilkan isi variablenya.

### Kode:
```javascript
let firstName = 'Jonas';

console.log(firstName);   // Output: Jonas
console.log(firstName);   // Output: Jonas
console.log(firstName);   // Output: Jonas
```

### Penjelasan:
- Daripada menulis `console.log('Jonas')` berkali-kali...
- ...kita cukup tulis `console.log(firstName)` — JavaScript akan otomatis mengganti `firstName` dengan value-nya yaitu `'Jonas'`

### Keuntungan Besar Menggunakan Variable:
Kalau kita ubah value-nya:
```javascript
let firstName = 'Matilda';   // Ganti dari 'Jonas' ke 'Matilda'
```

Maka SEMUA tempat yang pakai `firstName` otomatis berubah jadi **Matilda**! Tidak perlu ganti satu-satu!

> **Analogi**: Bayangkan kamu punya **10 surat** yang ditujukan ke "Jonas". Kalau Jonas pindah dan diganti Matilda, tanpa variable kamu harus **ganti nama di 10 surat satu per satu**. Dengan variable, kamu cuma ganti **1 kali di kotak**, dan semua surat otomatis berubah. Hemat waktu banget!

![Gambar: Keuntungan Variable](./images/04-keuntungan-variable.jpg)

---

## BAGIAN 4: Convention — Penamaan Variable (camelCase)

### Apa yang terjadi?
Instruktur menjelaskan **camelCase**, gaya penamaan variable yang standar di JavaScript.

### Istilah Teknis:
- **camelCase** = Gaya penamaan di mana kata pertama huruf kecil, kata berikutnya huruf besar di awal. Bayangkan seperti **punuk unta** — huruf besarnya seperti punuk yang naik-turun.
- **snake_case** = Gaya penamaan pakai garis bawah (underscore). Populer di bahasa lain seperti Python dan Ruby.

### Contoh camelCase:
```
firstName          ← kata pertama: "first" (huruf kecil semua)
                     kata kedua: "Name" (huruf N besar)

myFirstJob         ← "my" kecil, "First" besar, "Job" besar

personAge          ← "person" kecil, "Age" besar
```

### Visual camelCase vs snake_case:
```
camelCase:    myFirstJob
              ↑ huruf kecil  ↑B  ↑B    (B = huruf Besar di tengah)

snake_case:   my_first_job
              semua huruf kecil, dipisah underscore (_)
```

> **Analogi**: camelCase itu seperti **nama orang Indonesia** — nama depan biasa, nama belakang diawali huruf kapital. "budi Santoso" → `budiSantoso`. Standar di dunia JavaScript!

### Poin Penting:
- camelCase adalah **standar konvensi** (kesepakatan bersama) di JavaScript
- snake_case boleh dipakai tapi **tidak umum** di JavaScript
- Konsisten saja dengan satu gaya — disarankan **camelCase**

![Gambar: camelCase vs snake_case](./images/04-camelcase.jpg)

---

## BAGIAN 5: Aturan Keras Penamaan Variable (Rules)

### Apa yang terjadi?
Instruktur menjelaskan **aturan wajib** dalam memberi nama variable — kalau dilanggar, kode ERROR.

### Istilah Teknis:
- **Syntax Error** = Error karena aturan penulisan kode dilanggar. Bayangkan seperti **salah ejaan** saat menulis — komputer tidak mengerti apa yang kamu maksud.
- **Reserved Keyword** = Kata yang sudah "dipesan" oleh JavaScript dan tidak boleh dipakai sebagai nama variable. Bayangkan seperti **nomor darurat (112, 911)** — sudah dipakai sistem, tidak boleh kamu pakai untuk nomor HP pribadimu.

### ATURAN WAJIB Nama Variable:

| Aturan | Boleh? | Contoh | Keterangan |
|---|---|---|---|
| Huruf di awal | BOLEH | `firstName`, `age` | Cara normal |
| Angka di awal | DILARANG | ~~`3years`~~ | ERROR! Syntax error |
| Angka di tengah/akhir | BOLEH | `year3`, `job1` | Tidak masalah |
| Huruf, angka, `_`, `$` saja | BOLEH | `first_name`, `$name` | Karakter lain DILARANG |
| Spasi di nama | DILARANG | ~~`first name`~~ | ERROR! |
| Simbol lain (&, %, dll) | DILARANG | ~~`jonas&matilda`~~ | ERROR! |
| Reserved keyword (`new`, `function`) | DILARANG | ~~`new`~~, ~~`function`~~ | Sudah dipakai JavaScript |
| Kata `name` | BOLEH tapi HINDARI | `name` | Bisa bikin bug tersembunyi |

### Contoh Error:
```javascript
let 3years = 3;           // ERROR! Dimulai angka
let jonas&matilda = 'JM'; // ERROR! Simbol & tidak boleh
let new = 27;              // ERROR! 'new' adalah reserved keyword
let function = 'hello';    // ERROR! 'function' adalah reserved keyword
```

### Yang BOLEH:
```javascript
let _name = 'Jonas';      // OK! Boleh mulai dengan underscore
let $name = 'Jonas';      // OK! Boleh mulai dengan dollar sign
let firstName = 'Jonas';  // OK! camelCase standar
```

> **Analogi**: Nama variable itu seperti **plat nomor kendaraan**. Ada aturannya — tidak boleh sembarangan. Tidak boleh pakai spasi, tidak boleh dimulai angka, dan tidak boleh pakai simbol yang sudah dipakai sistem.

![Gambar: Aturan Penamaan Variable](./images/04-aturan-nama-variable.jpg)

---

## BAGIAN 6: Convention — Jangan Mulai Huruf Besar

### Apa yang terjadi?
Instruktur menjelaskan konvensi bahwa nama variable **tidak boleh** dimulai huruf besar.

### Penjelasan:
```javascript
let Person = 'Jonas';    // TIDAK DIREKOMENDASIKAN (huruf besar di awal)
let person = 'Jonas';    // BENAR (huruf kecil di awal)
```

### Kenapa?
- Variable yang dimulai huruf besar (seperti `Person`) disimpan khusus untuk **Object-Oriented Programming** (akan dipelajari nanti)
- Jadi untuk sekarang, **SELALU mulai dengan huruf kecil**

> **Analogi**: Huruf besar di awal nama variable itu seperti **baju formal** — dipakai hanya untuk acara khusus (OOP). Untuk sehari-hari, pakai huruf kecil saja (baju santai).

---

## BAGIAN 7: Convention — Konstanta Pakai HURUF BESAR SEMUA

### Apa yang terjadi?
Instruktur menjelaskan bahwa variable yang nilainya **tidak pernah berubah** (konstanta) ditulis dengan **HURUF BESAR SEMUA**.

### Istilah Teknis:
- **Constant (Konstanta)** = Variable yang nilainya tetap, tidak berubah selamanya. Bayangkan seperti **jumlah hari dalam seminggu** — selalu 7, tidak akan berubah.

### Contoh:
```javascript
let PI = 3.1415;          // Bisa, tapi kurang tepat
let pi = 3.1415;          // Bisa, tapi membingungkan

// Yang BENAR untuk konstanta:
let PI = 3.1415;          // Hmm, sebenarnya nanti kita pakai const
```

> Catatan: Di sini instruktur masih pakai `let`, tapi nanti di kursus akan belajar `const` yang lebih tepat untuk konstanta.

### Aturan:
| Jenis Variable | Contoh Nama | Contoh Value |
|---|---|---|
| Variable biasa (bisa berubah) | `firstName`, `age` | `'Jonas'`, `23` |
| Konstanta (tidak berubah) | `PI`, `MAX_SPEED` | `3.1415`, `100` |

> **Analogi**: Konstanta huruf besar itu seperti **papan tanda jalan** — "JALAN RAYA" ditulis besar karena informasinya tetap. Variable biasa itu seperti **catatan di kertas sticky note** — bisa berubah kapan saja.

---

## BAGIAN 8: Convention — Nama Variable Harus Deskriptif

### Apa yang terjadi?
Instruktur menjelaskan bahwa nama variable harus **mudah dipahami** dari namanya saja — tanpa perlu lihat isinya.

### Contoh BAIK vs BURUK:
```javascript
// BAIK - Deskriptif, jelas:
let myFirstJob = 'Programmer';
let myCurrentJob = 'Teacher';

// BURUK - Tidak jelas, membingungkan:
let job1 = 'Programmer';
let job2 = 'Teacher';
```

### Kenapa Penting?
- `myFirstJob` → Langsung tahu: "Oh, ini pekerjaan pertama saya"
- `job1` → Tahu ini tentang pekerjaan, tapi **pekerjaan apa? Yang mana?**
- `myCurrentJob` → Langsung tahu: "Pekerkerjaan sekarang"
- `job2` → Hanya tahu ini pekerjaan kedua, tapi **tidak tahu konteksnya**

### Perbandingan Visual:
```
BAIK:
  myFirstJob = 'Programmer'   → "Aha! Pekerjaan pertama = Programmer"  ✓ JELAS
  myCurrentJob = 'Teacher'    → "Pekerjaan sekarang = Teacher"         ✓ JELAS

BURUK:
  job1 = 'Programmer'         → "Job 1... yang mana ya?"               ✋ BINGUNG
  job2 = 'Teacher'            → "Job 2... ini apa ya?"                 ✋ BINGUNG
```

> **Analogi**: Nama variable itu seperti **label di toples rempah**. Kalau kamu tulis "bawang putih bubuk" → jelas! Kalau kamu tulis "rempah 1" → bingung, ini apa ya? Semakin deskriptif labelnya, semakin mudah hidupmu (dan orang lain yang baca kodemu).

![Gambar: Nama Deskriptif vs Tidak](./images/04-nama-deskriptif.jpg)

---

## RINGKASAN AKHIR

### Konsep Kunci:

| Konsep | Penjelasan Singkat | Analogi |
|---|---|---|
| **Value** | Unit data terkecil | Bata yang membangun rumah |
| **Variable** | Kotak penyimpanan value | Kotak dengan label |
| **`let`** | Kata kunci buat variable baru | Perintah "Beli kotak baru" |
| **Declare** | Membuat variable | Membeli dan menulis label kotak |
| **Assign** | Memasukkan value ke variable | Memasukkan barang ke kotak |
| **camelCase** | Gaya penamaan standar JS | Punuk unta (huruf besar di tengah) |
| **Syntax Error** | Error karena salah tulis | Salah ejaan, komputer bingung |
| **Reserved Keyword** | Kata terlarang untuk nama variable | Nomor darurat, sudah dipakai sistem |
| **Konstanta (UPPER_CASE)** | Variable yang tidak berubah | Papan tanda jalan |
| **Deskriptif** | Nama variable harus jelas | Label toples rempah yang jelas |

### Aturan Nama Variable (Cheat Sheet):
```
BOLEH:
  ✓ Huruf di awal          → firstName, age, x
  ✓ Angka di tengah/akhir  → job1, year2024
  ✓ Underscore (_)         → first_name, _name
  ✓ Dollar sign ($)        → $name, $price
  ✓ camelCase              → myFirstJob

DILARANG:
  ✗ Angka di awal          → 3years
  ✗ Spasi                   → first name
  ✗ Simbol lain             → job&name, my-name
  ✗ Reserved keyword        → new, function, let, return
  ✗ Huruf besar di awal    → Person (khusus OOP)

HINDARI:
  ⚠ Kata 'name' saja       → bisa bikin bug
  ⚠ Nama tidak deskriptif  → x, y, job1

KONVENSI:
  ★ Variable biasa         → camelCase (firstName)
  ★ Konstanta              → UPPER_CASE (PI)
```

### Alur Belajar Variable:
```
1. Value = Data (teks, angka, dll)
2. Variable = Kotak penyimpanan data
3. let namaVariable = value;   ← Cara membuatnya
4. console.log(namaVariable);  ← Cara menggunakannya
5. Nama variable harus: camelCase, deskriptif, dan mengikuti aturan!
```

![Gambar: Ringkasan Values dan Variables](./images/04-ringkasan-values-variables.jpg)
