# Boolean Logic di JavaScript

> Transkrip ini menjelaskan **Boolean Logic** — cabang ilmu komputer yang menggunakan nilai `true` dan `false` untuk memecahkan masalah logika yang kompleks. Kita akan belajar 3 operator utama: **AND** (dan), **OR** (atau), dan **NOT** (kebalikan), beserta **truth table** mereka.

---

## BAGIAN 1: Apa itu Boolean Logic?

### Apa yang terjadi?
Setelah belajar if/else, operator perbandingan, equality operators, dan boolean values — sekarang saatnya belajar **logika boolean**. Ini adalah fondasi untuk membuat keputusan yang **lebih kompleks** di dalam kode.

### Istilah Teknis:
- **Boolean Logic** = Cabang ilmu komputer yang menggunakan nilai `true` dan `false` untuk menyelesaikan masalah logika. Bayangkan **pengadilan** — semua keputusan cuma ada dua: bersalah atau tidak bersalah.
- **Logical Operators** = Operator untuk menggabungkan nilai `true`/`false`. Sama seperti operator aritmatika (`+`, `-`, `*`) menggabungkan angka, logical operator menggabungkan boolean.
- **Truth Table** = Tabel yang menunjukkan **semua kemungkinan** hasil dari sebuah operasi logika. Bayangkan **daftar semua jawaban ujian** — semua kombinasi soal dan jawaban ada di sini.

### Tiga Operator Utama:

| Operator | Nama | Fungsi | Simbol di JS |
|----------|------|--------|-------------|
| **AND** | DAN | Hasil true hanya kalau **SEMUA** true | `&&` |
| **OR** | ATAU | Hasil true kalau **salah satu** true | `||` |
| **NOT** | KEBALIKAN | Membalik nilai boolean | `!` |

### Poin Penting:
- Boolean logic **bukan** spesifik JavaScript — berlaku di **semua** bahasa pemrograman
- Kita cuma akan **menggores permukaan** — membahas 3 operator paling dasar
- Operator ini bisa **digabungkan** untuk membuat kondisi yang sangat kompleks
- Setelah banyak latihan, kamu akan **menginternalisasi** konsep ini dan tidak butuh truth table lagi

> **Analogi Sederhana**: Bayangkan kamu mau masuk **club VIP**. Ada banyak syarat dan kondisi yang harus dipenuhi. Boolean logic itu **aturan pintu masuk** — menentukan siapa yang boleh masuk dan siapa yang ditolak berdasarkan kombinasi syarat!

![Gambar: Tiga Operator Overview](./images/14-tiga-operator-overview.jpg)

---

## BAGIAN 2: AND Operator (`&&`)

### Apa yang terjadi?
Instruktur memperkenalkan operator AND menggunakan contoh: Sarah punya SIM (A) DAN penglihatan baik (B). Untuk menentukan hasilnya, kita pakai **truth table**.

### Istilah Teknis:
- **AND Operator** = Operator yang menghasilkan `true` **HANYA** kalau **semua** operand bernilai `true`. Bayangkan **club VIP yang super ketat** — semua syarat harus dipenuhi. KTP DAN tiket DAN baju rapi. Kurang satu? Tidak boleh masuk!
- **Operand** = Nilai yang dioperasikan. Di `A AND B`, `A` dan `B` adalah operand.

### Truth Table AND:

| A | B | A AND B |
|-----|-----|---------|
| true | true | **TRUE** |
| true | false | FALSE |
| false | true | FALSE |
| false | false | FALSE |

### Contoh Sarah:
```
A = Sarah punya SIM (true/false)
B = Sarah penglihatan baik (true/false)

Pertanyaan: Sarah punya SIM AND penglihatan baik?

- Punya SIM (true)  AND penglihatan baik (true)  -> TRUE  (boleh mengemudi!)
- Punya SIM (true)  AND penglihatan buruk (false) -> FALSE (tidak boleh!)
- Tidak punya SIM (false) AND penglihatan baik (true) -> FALSE (tidak boleh!)
- Tidak punya SIM (false) AND penglihatan buruk (false) -> FALSE (tidak boleh!)
```

### Poin Penting:
- AND cuma true kalau **SEMUA** operand true — cukup satu false, hasil langsung false
- Bisa digeneralisasi ke lebih dari 2 operand: `A AND B AND C` -> true cuma kalau **ketiganya** true
- Kalau salah satu false -> hasil **langsung** false (tidak perlu cek sisanya)

> **Analogi Sederhana**: AND itu seperti **syarat masuk universitas**: harus lulus ujian AND bayar biaya AND bawa dokumen. Kalau SATU saja tidak terpenuhi — kamu ditolak!

![Gambar: Truth Table AND](./images/14-truth-table-and.jpg)

---

## BAGIAN 3: OR Operator (`||`)

### Apa yang terjadi?
OR bekerja **kebalikan** dari AND. OR menghasilkan `true` kalau **salah satu** saja operand bernilai `true`.

### Istilah Teknis:
- **OR Operator** = Operator yang menghasilkan `true` kalau **minimal satu** operand bernilai `true`. Hanya `false` kalau **semua** operand `false`. Bayangkan **kasir yang fleksibel** — bayar pakai tunai ATAU kartu ATAU e-wallet. Cukup satu cara!

### Truth Table OR:

| A | B | A OR B |
|-----|-----|--------|
| true | true | **TRUE** |
| true | false | **TRUE** |
| false | true | **TRUE** |
| false | false | FALSE |

### Contoh Sarah:
```
Pertanyaan: Sarah punya SIM OR penglihatan baik?

- Punya SIM (true)  OR penglihatan baik (true)  -> TRUE
- Punya SIM (true)  OR penglihatan buruk (false) -> TRUE  (SIM saja cukup!)
- Tidak punya SIM (false) OR penglihatan baik (true) -> TRUE  (penglihatan saja cukup!)
- Tidak punya SIM (false) OR penglihatan buruk (false) -> FALSE (tidak punya apa-paca!)
```

### Poin Penting:
- OR cuma `false` kalau **SEMUA** operand `false` — itu satu-satunya cara OR menghasilkan false
- Cukup **satu** true -> hasil sudah true
- Bisa digeneralisasi: `A OR B OR C` -> false cuma kalau **ketiganya** false
- OR "lebih longgar" dibanding AND — lebih mudah menghasilkan true

> **Analogi Sederhana**: OR itu seperti **menu restaurant**: kamu boleh pilih nasi goreng ATAU mie goreng ATAU ayam goreng. Cukup pilih **satu** — tidak perlu pesan semua!

![Gambar: Truth Table OR](./images/14-truth-table-or.jpg)

---

## BAGIAN 4: NOT Operator (`!`)

### Apa yang terjadi?
NOT adalah operator paling sederhana — dia cuma **membalik** nilai boolean. Tidak menggabungkan, hanya membalik.

### Istilah Teknis:
- **NOT Operator** = Operator yang membalik nilai boolean: `true` jadi `false`, `false` jadi `true`. Bayangkan **tombol saklar lampu** — kalau lampu nyala (true), tekan NOT -> mati (false). Kalau mati (false), tekan NOT -> nyala (true).

### Truth Table NOT:

| A | NOT A |
|-----|-------|
| true | **FALSE** |
| false | **TRUE** |

### Poin Penting:
- NOT hanya bekerja pada **satu** nilai — tidak menggabungkan dua nilai seperti AND atau OR
- NOT = **inversi** (kebalikan)
- Sesimple itu: true jadi false, false jadi true. Tidak lebih!

> **Analogi Sederhana**: NOT itu seperti **tombol ON/OFF remote TV**. Tekan -> kebalikan dari kondisi sekarang. Kalau TV nyala -> mati. Kalau TV mati -> nyala. Sesimple itu!

![Gambar: Truth Table NOT](./images/14-truth-table-not.jpg)

---

## BAGIAN 5: Contoh Praktis — Age = 16

### Apa yang terjadi?
Instruktur menggunakan contoh praktis untuk menggabungkan semua operator. Variabel `age = 16`, dengan dua kondisi boolean:
- **A**: `age >= 20` → `16 >= 20` → **false**
- **B**: `age < 30` → `16 < 30` → **true**

### Setup:

```javascript
const age = 16;

// Dua kondisi boolean:
// A = age >= 20  ->  16 >= 20  ->  false
// B = age < 30   ->  16 < 30   ->  true
```

### Latihan 1: NOT A

```
A = false
NOT A = NOT false = true
```
- NOT membalik: false jadi true. Sederhana!

### Latihan 2: A AND B

```
A = false, B = true
false AND true = false
```
- AND butuh **semua** true. Ada false? Hasil langsung false!

### Latihan 3: A OR B

```
A = false, B = true
false OR true = true
```
- OR butuh **salah satu** true. B = true? Cukup! Hasilnya true!

### Latihan 4: NOT A AND B

```
A = false -> NOT A = true
B = true
true AND true = true
```
- **Langkah 1**: NOT A dulu (ingat: NOT punya precedence lebih tinggi!) → `NOT false = true`
- **Langkah 2**: `true AND true = true`

### Latihan 5: A OR NOT B

```
A = false
B = true -> NOT B = false
false OR false = false
```
- **Langkah 1**: NOT B dulu → `NOT true = false`
- **Langkah 2**: `false OR false = false`
- Ini **satu-satunya cara** OR bisa false — kalau **semua** operand false!

### Poin Penting:
- **NOT dievaluasi PERTAMA** (precedence lebih tinggi dari AND dan OR)
- Jadi nilai di-inversi dulu, baru digabungkan
- Urutan precedence: **NOT > AND > OR**
- Ini mirip dengan urutan operasi matematika: `*` lebih tinggi dari `+`

> **Analogi Sederhana**: Bayangkan kamu urut belanja: **NOT** = kupas bawang dulu (harus dikerjakan duluan). **AND** = potong sayur. **OR** = masukkan ke panci. Kupas bawang harus selesai sebelum potong sayur!

![Gambar: Contoh Praktis Age = 16](./images/14-contoh-praktis-age.jpg)

---

## BAGIAN 6: Precedence Operator (Urutan Evaluasi)

### Apa yang terjadi?
Instruktur menjelaskan bahwa NOT operator memiliki **precedence lebih tinggi** dibanding AND dan OR. Artinya, NOT dievaluasi duluan.

### Urutan Precedence:

| Prioritas | Operator | Artinya |
|-----------|----------|---------|
| 1 (tertinggi) | **NOT** (`!`) | Di-inversi duluan |
| 2 | **AND** (`&&`) | Digabung duluan |
| 3 (terendah) | **OR** (`||`) | Terakhir dievaluasi |

### Contoh: `A OR NOT B AND C`

```
Urutan evaluasi:
1. NOT B dulu     (NOT paling tinggi)
2. (NOT B) AND C  (AND kedua)
3. A OR ((NOT B) AND C)  (OR terakhir)
```

### Poin Penting:
- Urutan ini mirip matematika: `*` lebih tinggi dari `+`, NOT lebih tinggi dari AND
- Kalau bingung, **pakai tanda kurung** untuk memperjelas: `(NOT A) AND B`
- Precedence ini berlaku di **semua** bahasa pemrograman

> **Analogi Sederhana**: Bayangkan resep masakan: **NOT** itu seperti "kupas" — harus dikerjakan duluan sebelum yang lain. **AND** itu "iris dan campur". **OR** itu "masukkan ke wajan". Kupas harus selesai duluan baru yang lain!

---

## BAGIAN 7: Recap — Ringkasan Lengkap

### Semua Konsep yang Dipelajari:

| Operator | Simbol JS | Hasil TRUE jika... | Hasil FALSE jika... | Analogi |
|----------|-----------|-------------------|---------------------|---------|
| **AND** | `&&` | SEMUA operand true | Ada SATU false | Club VIP: semua syarat harus ada |
| **OR** | `||` | Salah SATU true | SEMUA false | Bayar parkir: salah satu cara cukup |
| **NOT** | `!` | - | - | Saklar lampu: balik kebalik |

### Cheat Sheet:

```
OPERATOR     SIMBOL    ATURAN
─────────────────────────────────────────────────
AND          &&        SEMUA harus true
                       Cukup satu false -> semua jadi false

OR           ||        Cukup satu true -> sudah true
                       Cuma false kalau SEMUA false

NOT          !         Membalik boolean
                       true -> false, false -> true

PRECEDENCE:
  1. NOT (!)     <- dievaluasi pertama
  2. AND (&&)
  3. OR (||)     <- dievaluasi terakhir
```

### Contoh Quick Reference:

```javascript
const age = 16;
const A = age >= 20;   // false
const B = age < 30;    // true

!A              // NOT false = true
A && B          // false AND true = false
A || B          // false OR true = true
!A && B         // true AND true = true
A || !B         // false OR false = false
```

### Yang Akan Datang:
- Di **lecture berikutnya**, kita akan menggunakan operator ini **di dalam kode JavaScript**
- Truth table akan terasa **lebih intuitif** setelah banyak latihan
- Kombinasi logical operator + if/else = **alat yang sangat kuat**!

![Gambar: Ringkasan Boolean Logic](./images/14-ringkasan-boolean-logic.jpg)

---

## Referensi Tambahan dari javascript.info & MDN

Berdasarkan dokumentasi JavaScript terkini:

- **`&&` (AND)** mengembalikan nilai **falsy pertama** atau nilai **terakhir** kalau semua truthy. Contoh: `1 && 2 && 3` = `3`, `1 && 0 && 3` = `0`
- **`||` (OR)** mengembalikan nilai **truthy pertama** atau nilai **terakhir** kalau semua falsy. Contoh: `0 || "" || "hello"` = `"hello"`, `0 || null || undefined` = `undefined`
- **`!` (NOT)** mengkonversi nilai ke boolean lalu membaliknya: `!0` = `true`, `!"hello"` = `false`, `!!value` = cara singkat untuk `Boolean(value)`
- **Precedence**: `!` > `&&` > `||` — sehingga `a && b || c && d` dievaluasi sebagai `(a && b) || (c && d)`
- **Short-circuit evaluation**: `&&` berhenti di falsy pertama, `||` berhenti di truthy pertama — tidak mengevaluasi sisa expression
- Boolean logic adalah konsep universal di seluruh pemrograman — apa yang dipelajari di sini berlaku di Python, Java, C++, dan bahasa lainnya
