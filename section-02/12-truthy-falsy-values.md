# Truthy & Falsy Values di JavaScript

> Transkrip ini menjelaskan konsep **truthy** dan **falsy** values di JavaScript — yaitu nilai-nilai yang **bukan** boolean `true`/`false`, tapi akan **dikategorikan** sebagai `true` atau `false` saat JavaScript perlu memutuskan sesuatu (misalnya di kondisi `if/else`). Ini adalah konsep penting yang melengkapi pembahasan type conversion & coercion sebelumnya.

---

## BAGIAN 1: Apa itu Truthy & Falsy Values?

### Apa yang terjadi?
Instruktur menjelaskan bahwa sebelumnya kita sudah belajar type conversion/coercion ke **number** dan **string**, tapi belum ke **boolean**. Kenapa? Karena untuk memahami konversi ke boolean, kita harus tahu dulu konsep **truthy** dan **falsy** values.

### Istilah Teknis:
- **Falsy Values** = Nilai yang **bukan** `false`, tapi akan **menjadi** `false` saat dikonversi ke boolean. Bayangkan orang yang **bukan** maling, tapi kalau di-intip dompetnya **kosong** — dia dianggap "tidak punya uang".
- **Truthy Values** = Nilai yang akan **menjadi** `true` saat dikonversi ke boolean. Semua nilai selain 5 falsy di bawah ini = truthy.

### Poin Penting:
- Di JavaScript, ada **HANYA 5 falsy values**: `0`, `""` (string kosong), `undefined`, `null`, `NaN`
- `false` sendiri sudah false, jadi tidak perlu dimasukkan ke daftar falsy — itu sudah jelas
- Semua nilai lain = **truthy** (dianggap `true`)
- Ini berbeda dengan bahasa pemrograman lain — JavaScript punya daftar yang **sangat pendek**

> **Analogi Sederhana**: Bayangkan kamu jadi satpam sekolah. Kamu punya **daftar 5 murid** yang **boleh masuk** (falsy). Kalau nama murid **tidak ada di daftar**, berarti dia **tidak boleh masuk** (truthy). Jadi kamu cuma perlu hafal 5 nama, sisanya otomatis ditolak!

![Gambar: Truthy & Falsy Overview](./images/12-truthy-falsy-overview.jpg)

---

## BAGIAN 2: Lima Falsy Values — Detail & Analogi

### Apa yang terjadi?
Instruktur menuliskan kelima falsy values dan menjelaskan satu per satu. Mari kita bedah:

### 1. `0` (Nol)
- Angka nol = tidak ada apa-apa
- **Analogi**: Dompet kamu kosong. Tidak ada uang sama sekali.
- `Boolean(0)` => `false`

### 2. `""` (String Kosong)
- String tanpa isi sama sekali
- **Analogi**: Surat tanpa tulisan. Amplop kosong yang tidak ada isinya.
- `Boolean("")` => `false`

### 3. `undefined`
- Variabel yang sudah dideklarasikan tapi **belum diisi** nilai
- **Analogi**: Gelas baru beli dari toko, belum diisi air. Gelasnya ada, tapi isinya belum ada.
- `Boolean(undefined)` => `false`

### 4. `null`
- Nilai yang **sengaja dikosongkan** oleh programmer
- **Analogi**: Kamu punya gelas berisi air, lalu kamu **tuang keluar** sengaja. Gelasnya masih ada, tapi isinya kamu kosongkan dengan sengaja.
- `Boolean(null)` => `false`

### 5. `NaN` (Not a Number)
- Hasil operasi matematika yang **gagal**
- **Analogi**: Mesin hitung error. Kamu coba hitung `"Jonas" / 2`, mesin kebingungan karena "Jonas" bukan angka!
- `Boolean(NaN)` => `false`

### Poin Penting:
- **Hanya 5 ini!** Tidak ada yang lain. Kalau bukan salah satu dari 5 ini, pasti truthy.
- Kelima nilai ini **bukan** `false` — mereka adalah tipe data lain (number, string, undefined, null, NaN) tapi **berperilaku** seperti `false` saat dikonversi ke boolean

![Gambar: 5 Falsy Values & Analoginya](./images/12-lima-falsy-values.jpg)

---

## BAGIAN 3: Boolean() — Explicit Conversion (Demonstrasi)

### Apa yang terjadi?
Instruktur menunjukkan cara mengubah berbagai nilai ke boolean menggunakan fungsi `Boolean()`. Ini cuma untuk **demonstrasi** — di praktik nyata, hampir tidak pernah dipakai!

### Contoh Kode:

```javascript
// FALSY => jadi false
console.log(Boolean(0));          // false
console.log(Boolean(undefined));  // false
console.log(Boolean(""));         // false
console.log(Boolean(NaN));        // false
console.log(Boolean(null));       // false

// TRUTHY => jadi true
console.log(Boolean("Jonas"));    // true  (string tidak kosong!)
console.log(Boolean({}));         // true  (object kosong pun truthy!)
console.log(Boolean(100));        // true  (angka selain 0 = truthy)
```

### Poin Penting:
- `Boolean()` huruf **B** harus besar
- Object kosong `{}` juga **truthy** — walaupun kosong, tetap dianggap "ada"
- String `"Jonas"` truthy karena **ada isinya**, berbeda dengan `""` yang kosong
- **Ini cuma demo!** Di praktik nyata, konversi ke boolean hampir selalu otomatis (implicit coercion)

> **Analogi Sederhana**: `Boolean()` itu seperti **alat detektor** — kamu masukkan sesuatu, dia cek apakah "ada isinya" (true) atau "kosong" (false). Tapi kamu hampir tidak pernah pakai alat ini sendiri karena JavaScript otomatis ngecek!

![Gambar: Boolean() Function](./images/12-boolean-function.jpg)

---

## BAGIAN 4: Coercion Otomatis di If/Else — Contoh Money

### Apa yang terjadi?
Ini bagian yang **paling penting**! Instruktur menunjukkan kapan truthy/falsy dipakai di dunia nyata: di dalam kondisi `if/else`. JavaScript **otomatis** mengubah nilai apapun di dalam `if()` menjadi boolean.

### Istilah Teknis:
- **Logical Context** = Situasi di mana JavaScript harus memutuskan true/false. Contoh: kondisi `if()`. Bayangkan **pos pemeriksaan** — semua orang harus diperiksa dulu sebelum masuk.
- **Implicit Boolean Coercion** = JavaScript otomatis mengubah tipe data ke boolean **tanpa kamu suruh**. Bayangkan **pintu otomatis** yang ngecek apakah kamu layak masuk atau tidak.

### Contoh Kode 1: `money = 0`

```javascript
let money = 0;

if (money) {
  console.log("Don't spend it all");
} else {
  console.log("You should get a job!");
}
// Output: "You should get a job!"  (ELSE yang dijalankan!)
```

### Kenapa ELSE yang dijalankan?

| Langkah | Yang Terjadi | Hasil |
|---------|--------------|-------|
| 1 | `money = 0` | money berisi angka 0 (bukan boolean!) |
| 2 | `if (money)` | JavaScript otomatis coerce ke boolean |
| 3 | `0` adalah falsy | `0` diubah jadi `false` |
| 4 | `false` masuk ke `else` | ELSE block dijalankan! |

### Contoh Kode 2: `money = 100`

```javascript
let money = 100;

if (money) {
  console.log("Don't spend it all");
} else {
  console.log("You should get a job!");
}
// Output: "Don't spend it all"  (IF yang dijalankan!)
```

- Karena `100` bukan `0`, maka `100` adalah **truthy**
- Truthy => dianggap `true` => IF block dijalankan!

### Poin Penting:
- Nilai di dalam `if()` **apapun tipenya** akan otomatis dikonversi ke boolean
- Konversi mengikuti aturan truthy/falsy yang sudah kita pelajari
- **Di praktik nyata, inilah yang terjadi!** Bukan `Boolean()` manual, tapi coercion otomatis di `if()`

> **Analogi Sederhana**: Bayangkan `if()` itu **pintu gerbang dengan satpam otomatis**. Kamu tidak perlu kasih kartu boolean — kamu cukup datang, dan satpam otomatis cek: "Dompetmu kosong? (0 = falsy) = tidak boleh masuk!" atau "Dompetmu ada isi? (100 = truthy) = silakan masuk!"

![Gambar: Coercion di If/Else](./images/12-coercion-if-else-money.jpg)

---

## BAGIAN 5: Kapan Boolean Coercion Terjadi?

### Apa yang terjadi?
Instruktur menjelaskan bahwa Boolean() hampir **tidak pernah dipakai langsung** di dunia nyata. Sebagai gantinya, konversi ke boolean selalu terjadi **otomatis** (implicit coercion). Tapi kapan tepatnya?

### Dua Skenario Boolean Coercion:

| Skenario | Penjelasan | Contoh |
|----------|------------|--------|
| **1. Logical Operators** | Saat pakai `&&`, `||`, `!` | `if (a && b)` — `a` dan `b` otomatis di-convert ke boolean |
| **2. Logical Context (if/else)** | Kondisi di `if()` | `if (money)` — `money` otomatis di-convert ke boolean |

- Logical operators akan dibahas di lecture **berikutnya**
- Yang sudah kita praktekkan sekarang: **if/else condition**

### Poin Penting:
- `Boolean()` = eksplisit (manual) — **jarang dipakai**
- Coercion di `if()` = implisit (otomatis) — **sangat sering dipakai**
- JavaScript melakukan coercion ini **di belakang layar** — kamu tidak perlu menulis `Boolean(money)` secara eksplisit

> **Analogi Sederhana**: Bayangkan kamu di bandara. Kamu tidak perlu tebus sendiri tiket boolean — **pintu gerbang otomatis ngecek** apakah kamu boleh masuk atau tidak. Begitu juga `if()` — dia otomatis ngecek truthy/falsy tanpa kamu suruh!

---

## BAGIAN 6: Contoh Height — Cek Apakah Variable Terdefinisi

### Apa yang terjadi?
Instruktur menunjukkan **use case lain** dari truthy/falsy: mengecek apakah sebuah variabel sudah didefinisikan atau belum. Ini kelihatannya aneh sekarang, tapi nanti di kursus akan sangat berguna.

### Contoh Kode:

```javascript
let height;  // belum diisi nilai!

if (height) {
  console.log("YAY! Height is defined");
} else {
  console.log("Height is UNDEFINED");
}
// Output: "Height is UNDEFINED"  (ELSE yang dijalankan!)
```

### Kenapa?
1. `height` belum diisi nilai => nilainya `undefined`
2. `undefined` adalah **falsy** value
3. Jadi `if (height)` => `if (undefined)` => `if (false)` => ELSE dijalankan

### Kalau height sudah diisi:

```javascript
let height = 185;

if (height) {
  console.log("YAY! Height is defined");
} else {
  console.log("Height is UNDEFINED");
}
// Output: "YAY! Height is defined"  (IF yang dijalankan!)
```

- `185` adalah truthy => IF dijalankan

### Poin Penting:
- Pola `if (variabel)` adalah cara umum untuk mengecek "apakah variabel ini punya nilai?"
- `undefined` => falsy => dianggap "tidak ada"
- Angka selain 0 => truthy => dianggap "ada"

> **Analogi Sederhana**: Bayangkan kamu cek apakah kotak sepatu ada isinya atau tidak. Kalau kotaknya kosong (`undefined`), kamu bilang "tidak ada". Kalau ada isinya (`185`), kamu bilang "ada!". Sederhana kan?

---

## BAGIAN 7: Bug dengan Falsy Values — Contoh height = 0

### Apa yang terjadi?
Ini contoh **PENTING** yang menunjukkan bahwa truthy/falsy bisa bikin **bug**! Kalau `height = 0`, hasilnya jadi salah.

### Contoh Bug:

```javascript
let height = 0;  // 0 adalah angka yang VALID!

if (height) {
  console.log("YAY! Height is defined");
} else {
  console.log("Height is UNDEFINED");
}
// Output: "Height is UNDEFINED"  (PADAHAL SUDAH DIDEFINISIKAN!)
```

### Kenapa ini bug?
1. `height = 0` — ini nilai yang **sah** dan **valid**! Tinggi badan 0 cm bisa jadi berarti "belum diukur"
2. Tapi `0` adalah **falsy** value
3. Jadi `if (height)` => `if (0)` => `if (false)` => ELSE dijalankan
4. Hasilnya: "Height is UNDEFINED" — **padahal height SUDAH didefinisikan!**

### Apa masalahnya?
- Kode kita hanya mempertimbangkan dua skenario: "defined" atau "undefined"
- Tapi kita **lupa** bahwa `0` juga falsy, padahal `0` adalah nilai yang valid
- Ini disebut **bug** — error dalam aplikasi kita karena kita tidak mempertimbangkan semua skenario

### Solusi?
- Bug ini bisa diperbaiki menggunakan **logical operators** yang akan dibahas nanti
- Hint: kita perlu cara untuk membedakan antara "0" dan "undefined" secara eksplisit

### Poin Penting:
- Truthy/falsy itu **berguna** tapi bisa **berbahaya** kalau tidak dipahami dengan baik
- Selalu pertimbangkan: apakah `0` mungkin muncul sebagai nilai yang valid?
- Pattern `if (variabel)` tidak bisa membedakan antara `0` dan `undefined` — keduanya falsy!
- **Solusi** menggunakan logical operators akan dibahas di lecture selanjutnya

> **Analogi Sederhana**: Bayangkan kamu jadi satpam yang cuma ngecek "dompet kosong atau tidak". Seseorang datang dengan dompet berisi uang Rp 0 — dompetnya **ada**, tapi satpam bilang "kamu tidak punya dompet!" karena cuma ngecek "ada isinya atau tidak". Ini salah! Rp 0 itu berbeda dengan tidak punya dompet sama sekali!

![Gambar: Contoh Height & Bug](./images/12-height-undefined-bug.jpg)

---

## BAGIAN 8: Analogi Visual — Saringan Truthy & Falsy

### Cara Kerja Truthy/Falsy dalam Bentuk Visual:

Bayangkan JavaScript punya **SARINGAN** besar yang memisahkan semua nilai:

```
SEMUA NILAI MASUK:
0, "", undefined, null, NaN, 1, "Jonas", 42, {}, [], true, false
                    |
                    v
            SARINGAN if()
                    |
        +-----------+-----------+
        |                       |
    TERTANGKAP              LOLOS SARINGAN
    (FALSY)                 (TRUTHY)
    => false                => true
    => ELSE dijalankan      => IF dijalankan
        |                       |
  - 0                   - 1, 42, -7, 3.14
  - "" (kosong)         - "Jonas", "hello", "0"
  - undefined           - {}, []
  - null                - true
  - NaN                 - function(){}
```

### Poin Penting:
- Saringan ini bekerja **setiap kali** ada kondisi `if()` atau logical operator
- Kamu tidak perlu hafal semua truthy — cukup hafal **5 falsy**, sisanya pasti truthy!
- Metode ini disebut "process of elimination" — kalau bukan yang salah, pasti yang benar

![Gambar: Analogi Saringan](./images/12-analogi-saringan.jpg)

---

## BAGIAN 9: Recap — Ringkasan Lengkap

### Semua Konsep yang Dipelajari:

| Konsep | Penjelasan | Analogi |
|--------|------------|---------|
| **Falsy Values** | 5 nilai yang jadi `false` saat dikonversi ke boolean | 5 orang yang dipecat |
| **Truthy Values** | Semua nilai selain 5 falsy = `true` | Semua orang lain diterima |
| **`Boolean()`** | Fungsi untuk convert manual ke boolean (jarang dipakai) | Detektor manual |
| **Boolean Coercion** | JavaScript otomatis convert ke boolean di `if()` | Satpam otomatis |
| **Bug `height = 0`** | `0` valid tapi falsy, bisa bikin error | Rp 0 dianggap tidak punya dompet |

### Cheat Sheet:

```javascript
// 5 FALSY VALUES (hafalkan ini!)
// 0, "", undefined, null, NaN
// Semua nilai lain = TRUTHY

// Boolean() explicit (jarang dipakai)
Boolean(0);          // false
Boolean("Jonas");    // true
Boolean(undefined);  // false
Boolean(null);       // false
Boolean(NaN);        // false
Boolean("");         // false
Boolean({});         // true  (object kosong pun truthy!)
Boolean(100);        // true

// If/else implicit coercion (SANGAT sering dipakai!)
let money = 0;
if (money) {
  // 0 = falsy = false => TIDAK dijalankan
}

let money = 100;
if (money) {
  // 100 = truthy = true => DIJALANKAN
}

// Bug yang harus diwaspadai!
let height = 0;
if (height) {
  // 0 = falsy = false => TIDAK dijalankan
  // PADAHAL height sudah didefinisikan! BUG!
}
```

### Yang Akan Datang:
- **Equality operators** (`==` vs `===`) — dibahas di lecture berikutnya
- **Logical operators** (`&&`, `||`, `!`) — solusi untuk bug `height = 0`

![Gambar: Ringkasan](./images/12-ringkasan-truthy-falsy.jpg)

---

## Referensi Tambahan dari javascript.info & MDN

Berdasarkan dokumentasi JavaScript terkini:

- **`Boolean()`** function mengikuti aturan yang sama: 5 falsy values menghasilkan `false`, sisanya `true`
- **Double NOT** (`!!value`) adalah shorthand untuk `Boolean(value)`: `!!0` = `false`, `!!"hello"` = `true`
- **String `"0"`** adalah TRUTHY (bukan falsy!) karena **ada isinya** — berbeda dengan angka `0` yang falsy
- **String `" "`** (spasi) juga TRUTHY karena spasi dihitung sebagai karakter — bukan string kosong
- **`if (…)` statement** selalu mengkonversi expression di dalam parentheses ke boolean sebelum mengevaluasi
- **Bug klasik**: menggunakan `if (variable)` untuk cek apakah variabel terdefinisi, tapi `0` dan `""` juga falsy — gunakan `typeof variable !== "undefined"` untuk cek yang lebih aman
