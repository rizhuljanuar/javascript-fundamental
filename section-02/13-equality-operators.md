# Equality Operators di JavaScript

> Transkrip ini menjelaskan **equality operators** (operator kesamaan) di JavaScript: `===` (strict), `==` (loose), `!==` (strict not equal), dan `!=` (loose not equal). Juga membahas fungsi `prompt()` untuk mengambil input dari user, serta `else if` untuk menambah banyak kondisi.

---

## BAGIAN 1: Strict Equality Operator (`===`)

### Apa yang terjadi?
Sebelumnya kita sudah pakai operator perbandingan seperti `>` dan `<` di if/else. Sekarang instruktur memperkenalkan operator untuk cek **apakah dua nilai itu sama persis**. Operator ini disebut **strict equality operator**, ditulis `===` (tiga tanda sama dengan).

### Istilah Teknis:
- **Strict Equality Operator (`===`)** = Operator yang cek apakah dua nilai **sama persis** — baik nilai maupun tipe datanya harus sama. **Tidak** melakukan type coercion. Bayangkan **satpam super ketat** — dia cek KTP, wajah, DAN tanda tangan. Semua harus cocok 100%!
- **Type Coercion** = JavaScript otomatis mengubah tipe data di belakang layar (sudah dibahas di lecture sebelumnya).

### Contoh Kode:

```javascript
const age = 18;

if (age === 18) console.log("You just became an adult");
// Output: "You just became an adult"  (karena 18 === 18 = true)

// Kalau age = 19:
if (age === 18) console.log("You just became an adult");
// TIDAK ada output (karena 19 === 18 = false)
```

### Hasil di Console:

```javascript
18 === 18   // true   (sama nilai, sama tipe)
18 === 19   // false  (beda nilai)
```

### One-Line If Block:
- Kalau isi `if` cuma **satu baris**, kita **tidak perlu** kurung kurawal `{}`
- `if (age === 18) console.log("...");` — ini sudah cukup!
- Tapi kalau lebih dari satu baris, **wajib** pakai `{}`

### Poin Penting:
- `===` mengembalikan **boolean** (`true`/`false`), sama seperti `>` atau `<`
- **Tidak melakukan type coercion** — kedua sisi harus sama persis (nilai + tipe)
- **Jangan tertukar** dengan `=` (assignment/simpan nilai)!
  - `=` = menyimpan nilai (assignment)
  - `===` = membandingkan nilai (comparison)

> **Analogi Sederhana**: `===` itu seperti **mesin scan fingerprint** — cuma bisa cocok kalau sidik jarinya 100% sama. Tidak ada toleransi!

![Gambar: Contoh Cek Umur dengan Strict](./images/13-cek-umur-strict.jpg)

---

## BAGIAN 2: Tiga Jenis Tanda Sama Dengan ( = vs == vs === )

### Apa yang terjadi?
Instruktur menjelaskan perbedaan penting antara tiga jenis tanda `=` di JavaScript. Ini adalah sumber bug **paling umum** di JavaScript!

### Tabel Perbandingan:

| Simbol | Nama | Fungsi | Coercion? | Analogi |
|--------|------|--------|-----------|---------|
| `=` | Assignment | Menyimpan nilai ke variabel | - | Menulis nama di nampan |
| `==` | Loose Equality | Cek apakah sama | **YA** | Satpam cuma cek wajah |
| `===` | Strict Equality | Cek apakah sama persis | **TIDAK** | Satpam cek KTP + wajah + tanda tangan |

### Contoh Perbedaan:

```javascript
// = (ASSIGNMENT - menyimpan nilai)
let age = 18;          // simpan 18 ke variabel age

// == (LOOSE - dengan coercion)
18 == 18               // true  (sama)
18 == "18"             // true  (coercion! "18" diubah jadi 18)
"18" == 18             // true  (coercion! sama saja)

// === (STRICT - tanpa coercion)
18 === 18              // true  (sama nilai & tipe)
18 === "18"            // false (beda tipe! number vs string)
"18" === 18            // false (beda tipe!)
```

### Poin Penting:
- `=` = **menyimpan** nilai (bukan perbandingan!)
- `==` = membandingkan **dengan** coercion (bahaya!)
- `===` = membandingkan **tanpa** coercion (aman!)
- **ATURAN EMAS: Selalu pakai `===`!** Pretend `==` tidak ada!

> **Analogi Sederhana**: Bayangkan kamu mau masuk VIP club:
> - `=` = kamu **daftar** jadi member (bukan ngecek)
> - `==` = satpam **longgar** — dia cuma lihat wajahmu, kalau mirip foto KTP, boleh masuk. Tapi bisa **salah orang**!
> - `===` = satpam **ketat** — dia cek KTP asli, wajah, DAN tanda tangan. Tidak bisa ditipu!

![Gambar: 3 Jenis Tanda Sama Dengan](./images/13-tiga-jenis-equal.jpg)

---

## BAGIAN 3: Strict vs Loose — Head to Head

### Apa yang terjadi?
Instruktur menunjukkan secara langsung perbedaan `===` dan `==` di console.

### Demonstrasi:

```javascript
// STRICT (===) - tidak ada coercion
18 === 18        // true   (number === number, sama persis)
18 === "18"      // false  (number !== string, beda tipe!)
18 === 19        // false  (beda nilai)

// LOOSE (==) - ada coercion
18 == 18         // true   (number == number, sama)
18 == "18"       // true   (coercion! "18" di-convert jadi 18, baru dibandingkan)
```

### Kenapa `18 == "18"` itu true?

```
Proses di balik layar (loose ==):
1. JavaScript lihat: number == string -> tipe beda!
2. JavaScript coerce: "18" (string) -> 18 (number)
3. Sekarang: 18 == 18 -> true!
```

### Kenapa `18 === "18"` itu false?

```
Proses di balik layar (strict ===):
1. JavaScript lihat: number === string -> tipe beda!
2. JavaScript TIDAK coerce -> langsung false!
3. Selesai. Tidak ada negosiasi.
```

### Poin Penting:
- `==` **penuh dengan aturan aneh** — bisa menghasilkan hasil yang tidak terduga
- `==` bisa memperkenalkan **bug yang susah dicari** dalam kode
- **Selalu gunakan `===`** — ini rekomendasi hampir semua developer JavaScript
- Kalau memang perlu coercion, **lakukan manual** dengan `Number()` atau `String()`

> **Analogi Sederhana**: `==` itu seperti **negosiator murahan** — dia coba-coba samakan semuanya sampai cocok, tapi sering salah. `===` itu seperti **hakim tegas** — tidak kompromi, cuma terima yang benar-benar sama!

![Gambar: Strict vs Loose](./images/13-strict-vs-loose.jpg)

---

## BAGIAN 4: Fungsi `prompt()` — Mengambil Input dari User

### Apa yang terjadi?
Instruktur memperkenalkan fungsi `prompt()` yang bisa menampilkan pop-up window untuk meminta input dari user. Ini cara sederhana untuk mendapatkan nilai dari pengguna.

### Istilah Teknis:
- **`prompt()`** = Fungsi bawaan JavaScript yang menampilkan dialog input di browser. Mengembalikan nilai yang user ketik sebagai **string**. Bayangkan **pelayan restoran** yang bertanya "Mau pesan apa?" lalu mencatat jawabanmu.
- **Function** = Blok kode yang melakukan tugas tertentu. Dipanggil dengan `namaFunction()`. Akan dibahas detail di section berikutnya.

### Contoh Kode:

```javascript
const favorite = prompt("What's your favorite number?");
console.log(favorite);          // "23" (string! warna putih di console)
console.log(typeof favorite);   // "string"
```

### PENTING: `prompt()` SELALU Mengembalikan String!

```javascript
// User ketik: 23
const favorite = prompt("What's your favorite number?");
// favorite = "23" (STRING, bukan number!)
// Di console Chrome: warna PUTIH = string, PINK = number
```

### Solusi: Convert ke Number Manual

```javascript
const favorite = Number(prompt("What's your favorite number?"));
// Sekarang favorite = 23 (NUMBER! warna pink di console)
```

### Poin Penting:
- `prompt("pesan")` menampilkan dialog input di browser
- User bisa mengetik lalu tekan Enter/Return
- **Hasilnya SELALU string**, meskipun user mengetik angka!
- Untuk mendapat number, **bungkus** dengan `Number(prompt(...))`
- Ini contoh nyata kenapa `Number()` dari lecture sebelumnya itu berguna!

> **Analogi Sederhana**: `prompt()` itu seperti **mesin tiket bioskop** — kamu pencet tombol (ketik), mesin mengeluarkan tiket. Tapi tiketnya selalu berupa **kertas** (string), bukan uang logam (number). Kalau butuh angka, kamu harus **tukar tiketnya** dulu di `Number()`!

---

## BAGIAN 5: Jebakan Loose Equality dengan prompt()

### Apa yang terjadi?
Instruktur menunjukkan **jebakan nyata** kalau kita pakai `==` dengan input dari `prompt()`. Ini contoh kenapa `==` itu berbahaya!

### Skenario 1: Pakai `==` (Loose) — Bahaya!

```javascript
const favorite = prompt("What's your favorite number?");
// User ketik: 23
// favorite = "23" (STRING!)

if (favorite == 23) console.log("Cool! 23 is an amazing number!");
// Hasil: true! Pesan dicetak!
// Kenapa? "23" == 23 -> coercion -> 23 == 23 -> true
```

- Ini **tampaknya benar**, tapi **berbahaya** karena coercion terjadi di belakang layar
- `==` otomatis mengubah `"23"` jadi `23` tanpa kamu sadari

### Skenario 2: Pakai `===` (Strict) — Aman tapi Perlu Conversion!

```javascript
const favorite = prompt("What's your favorite number?");
// User ketik: 23
// favorite = "23" (STRING!)

if (favorite === 23) console.log("Cool!");
// Hasil: false! Tidak ada output!
// Kenapa? "23" === 23 -> beda tipe! string !== number -> false
```

- `===` **benar** menolak karena `"23"` (string) tidak sama dengan `23` (number)
- Tapi kita perlu **convert manual** dulu:

### Skenario 3: Pakai `===` + `Number()` — SOLUSI TERBAIK!

```javascript
const favorite = Number(prompt("What's your favorite number?"));
// User ketik: 23
// Number("23") -> 23 (NUMBER!)

if (favorite === 23) console.log("Cool! 23 is an amazing number!");
// Hasil: true! Pesan dicetak!
// 23 === 23 -> sama nilai & tipe -> true!
```

- Conversion **eksplisit** (kita yang lakukan, bukan JavaScript diam-diam)
- Kode **jelas dan predictable** — tidak ada kejutan!

### Poin Penting:
- `prompt()` selalu return **string** — jangan lupa `Number()`!
- `==` dengan string dari prompt akan "berhasil" karena coercion, tapi ini **tidak aman**
- **Solusi**: `Number(prompt())` + `===` = kombinasi yang aman dan benar
- Ini contoh nyata kenapa kita harus **hindari `==`** dan selalu pakai `===`

> **Analogi Sederhana**: Bayangkan kamu juri lomba makan. Peserta datang pakai **baju teks** (string "23"). Kalau kamu pakai `==`, kamu bilang "boleh, mirip aja" (coercion). Kalau kamu pakai `===`, kamu bilang "ganti baju dulu baru masuk!" (`Number()` dulu, baru bandingkan). Satpam `===` tidak kompromi!

![Gambar: Prompt & Coercion](./images/13-prompt-coercion.jpg)

---

## BAGIAN 6: Else If — Menambah Banyak Kondisi

### Apa yang terjadi?
Instruktur menunjukkan bahwa `if/else` bisa ditambah blok **`else if`** untuk mengecek **banyak kondisi** secara berurutan. Sebelumnya cuma bisa "kalau ini, kalau bukan ini". Sekarang bisa "kalau ini, kalau itu, kalau yang lain, kalau bukan semuanya".

### Istilah Teknis:
- **`else if`** = Blok tambahan di antara `if` dan `else` untuk mengecek kondisi lain. Bayangkan **antrian tes** — tes pertama gagal? Coba tes kedua. Gagal lagi? Coba tes ketiga. Semua gagal? Masuk else.

### Contoh Kode Lengkap:

```javascript
const favorite = Number(prompt("What's your favorite number?"));

if (favorite === 23) {
  console.log("23 is an amazing number!");
} else if (favorite === 7) {
  console.log("7 is also a cool number!");
} else if (favorite === 9) {
  console.log("9 is also a cool number!");
} else {
  console.log("Number is not 23, 7, or 9");
}
```

### Alur Eksekusi:

```
Input: 9
         |
         v
  Cek: favorite === 23?  -> false
         |
         v
  Cek: favorite === 7?   -> false
         |
         v
  Cek: favorite === 9?   -> true! -> jalankan blok ini!
         |
         v
    SELESAI (blok setelahnya di-skip)
```

### Contoh Hasil:

| Input | Cek 1 (=== 23?) | Cek 2 (=== 7?) | Cek 3 (=== 9?) | Hasil |
|-------|------------------|-----------------|-----------------|-------|
| `23` | **true** | - | - | "23 is an amazing number!" |
| `7` | false | **true** | - | "7 is also a cool number!" |
| `9` | false | false | **true** | "9 is also a cool number!" |
| `42` | false | false | false | "Number is not 23, 7, or 9" |

### Poin Penting:
- JavaScript mengecek kondisi **berurutan dari atas ke bawah**
- **Hanya SATU blok** yang dijalankan — begitu ketemu `true`, sisanya di-skip
- Bisa tambah `else if` **sebanyak yang dibutuhkan** — tidak ada batasan
- `else` (terakhir) adalah **fallback** — dijalankan kalau semua kondisi di atas `false`
- Tanpa `else if`, kita cuma punya dua pilihan (if atau else). Dengan `else if`, bisa banyak pilihan!

> **Analogi Sederhana**: Bayangkan kamu di **restaurant** memesan:
> - Pelayan: "Mau nasi goreng?" (if)
> - Kamu: "Nggak."
> - Pelayan: "Mau mie goreng?" (else if)
> - Kamu: "Nggak."
> - Pelayan: "Mau ayam goreng?" (else if)
> - Kamu: "Ya!"
> - Pelayan: "Oke, ayam goreng satu!" (blok ini dijalankan, berhenti nanya)
> - Tapi kalau semua ditolak: "Yaudah, air putih aja ya." (else)

![Gambar: Else If Flow](./images/13-else-if-flow.jpg)

---

## BAGIAN 7: Different Operator (`!==` dan `!=`)

### Apa yang terjadi?
Selain operator "sama dengan", JavaScript juga punya operator **"tidak sama dengan"** (different). Kebalikan dari `===` dan `==`.

### Istilah Teknis:
- **`!==` (Strict Not Equal)** = Cek apakah dua nilai **berbeda**, TANPA coercion. Kebalikan dari `===`. Gunakan ini!
- **`!=` (Loose Not Equal)** = Cek apakah dua nilai berbeda, DENGAN coercion. Kebalikan dari `==`. Hindari!

### Tabel Perbandingan:

| Operator | Nama | Coercion? | Gunakan? |
|----------|------|-----------|----------|
| `!==` | Strict Not Equal | **TIDAK** | **YA!** |
| `!=` | Loose Not Equal | **YA** | **JANGAN!** |

### Contoh Kode:

```javascript
const favorite = Number(prompt("What's your favorite number?"));

if (favorite !== 23) {
  console.log("Why not 23?");
}

// Input: 9  -> 9 !== 23 -> true  -> "Why not 23?"
// Input: 23 -> 23 !== 23 -> false -> tidak ada output
```

### Demonstrasi:

```javascript
// STRICT (!==) - tanpa coercion
23 !== 23       // false (sama, jadi "tidak berbeda" = false)
23 !== "23"     // true  (beda tipe! number !== string)
9 !== 23        // true  (beda nilai)

// LOOSE (!=) - dengan coercion
23 != 23        // false (sama)
23 != "23"      // false (coercion! dianggap sama!)
9 != 23         // true  (beda nilai)
```

### Contoh di Kode Lengkap:

```javascript
const favorite = Number(prompt("What's your favorite number?"));

if (favorite === 23) {
  console.log("23 is an amazing number!");
} else if (favorite === 7) {
  console.log("7 is also a cool number!");
} else if (favorite === 9) {
  console.log("9 is also a cool number!");
} else {
  console.log("Number is not 23, 7, or 9");
}

// Ini berjalan TERPISAH dari if/else if di atas:
if (favorite !== 23) {
  console.log("Why not 23?");
}

// Input: 9  -> "9 is also a cool number!" + "Why not 23?"
// Input: 23 -> "23 is an amazing number!"  (tanpa "Why not 23?")
```

### Poin Penting:
- `!==` = "apakah **tidak** sama?" (strict, aman)
- `!=` = "apakah **tidak** sama?" (loose, bahaya)
- Sama seperti equality: **selalu pakai versi strict** (`!==`)
- Operator different berguna kalau kita mau jalankan kode **kalau nilai TIDAK sama**
- `!==` dan `===` bisa dipakai bersamaan dalam satu program!

> **Analogi Sederhana**: `!==` itu seperti **detektor kebalikan**. Kalau `===` bertanya "Apakah pas?", `!==` bertanya "Apakah TIDAK pas?". Keduanya pakai aturan yang sama — cuma hasilnya dibalik!

![Gambar: Different Operator](./images/13-different-operator.jpg)

---

## BAGIAN 8: Recap — Ringkasan Lengkap

### Semua Konsep yang Dipelajari:

| Konsep | Penjelasan | Analogi |
|--------|------------|---------|
| **`===`** | Strict equality — tanpa coercion | Satpam cek KTP + wajah + tanda tangan |
| **`==`** | Loose equality — dengan coercion | Satpam cuma cek wajah (bisa salah!) |
| **`!==`** | Strict not equal — tanpa coercion | "Apakah TIDAK sama persis?" |
| **`!=`** | Loose not equal — dengan coercion | "Apakah TIDAK sama?" (bisa salah!) |
| **`prompt()`** | Ambil input dari user (selalu string) | Mesin tiket bioskop |
| **`else if`** | Tambah kondisi tambahan | Antrian tes — cek satu per satu |
| **`Number()`** | Convert string ke number manual | Tukar tiket kertas jadi uang logam |

### Cheat Sheet:

```javascript
// ====== EQUALITY OPERATORS ======

// STRICT (pakai ini selalu!)
18 === 18          // true   (sama nilai & tipe)
18 === "18"        // false  (beda tipe! number !== string)
18 !== 19          // true   (berbeda nilai)
18 !== "18"        // true   (berbeda tipe)

// LOOSE (hindari!)
18 == "18"         // true   (coercion! bahaya!)
18 != "18"         // false  (coercion! bahaya!)

// ====== PROMPT ======
const input = prompt("What number?");   // SELALU return string!
const num = Number(prompt("What number?")); // Convert ke number

// ====== ELSE IF ======
if (num === 23) {
  console.log("Cool 23!");
} else if (num === 7) {
  console.log("Cool 7!");
} else if (num === 9) {
  console.log("Cool 9!");
} else {
  console.log("Not 23, 7, or 9");
}

// ====== DIFFERENT OPERATOR ======
if (num !== 23) {
  console.log("Why not 23?");
}
```

### Aturan Emas:

1. **Selalu pakai `===` dan `!==`** untuk perbandingan
2. **Pretend `==` dan `!=` tidak ada!**
3. Kalau perlu type coercion, **lakukan manual** dengan `Number()` atau `String()`
4. `prompt()` **selalu return string** — jangan lupa `Number()`!
5. `else if` memungkinkan **banyak kondisi** berurutan
6. Hanya **satu blok** if/else if/else yang dijalankan

![Gambar: Ringkasan Equality Operators](./images/13-ringkasan-equality.jpg)

---

## Referensi Tambahan dari javascript.info & MDN

Berdasarkan dokumentasi JavaScript terkini:

- **`===` (strict equality)** mengembalikan `false` **segera** kalau tipe berbeda, tanpa melakukan konversi apapun
- **`==` (loose equality)** memiliki aturan konversi yang kompleks: `null == undefined` adalah `true`, `0 == false` adalah `true`, `"" == false` adalah `true` — semua ini bisa mengejutkan!
- **Best practice**: Selalu gunakan `===` dan `!==`. Hampir semua linter (ESLint) memiliki aturan `eqeqeq` yang mewajibkan strict equality
- **`prompt()`** mengembalikan `null` kalau user klik Cancel — ini perlu ditangani juga
- **Booleans dalam comparison**: `0 === false` adalah `false` (beda tipe), tapi `0 == false` adalah `true` (coercion!) — ini salah satu contoh paling membingungkan dari loose equality
