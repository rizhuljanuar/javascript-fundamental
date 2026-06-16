# Logical Operators dalam Praktik (JavaScript)

> Transkrip ini adalah **lanjutan** dari lecture sebelumnya tentang Boolean Logic. Kali ini kita menerapkan teori AND, OR, NOT ke dalam **kode JavaScript nyata** menggunakan variabel boolean, dan menggunakannya untuk membuat keputusan di dalam `if/else`.

---

## BAGIAN 1: Simbol Logical Operator di JavaScript

### Apa yang terjadi?
Instruktur mengingatkan variabel boolean dari lecture sebelumnya (punya SIM dan penglihatan baik), lalu menunjukkan **simbol** operator di JavaScript.

### Istilah Teknis:
- **`&&` (AND)** = Operator "dan" di JavaScript. Menggabungkan dua nilai boolean. Hasilnya `true` hanya kalau **keduanya** `true`. Bayangkan pintu dengan **2 gembok** — kedua gembok harus terbuka baru pintu bisa dibuka.
- **`||` (OR)** = Operator "atau" di JavaScript. Hasilnya `true` kalau **salah satu** `true`. Bayangkan pintu dengan **2 cara buka** — kunci ATAU kartu, salah satu cukup.
- **`!` (NOT)** = Operator "bukan/kebalikan" di JavaScript. Membalik boolean: `true` jadi `false`, `false` jadi `true`. Bayangkan **tombol inversi**.

### Setup Variabel:

```javascript
const hasDriversLicense = true;   // Variabel A (dari lecture sebelumnya)
const hasGoodVision = true;       // Variabel B (dari lecture sebelumnya)
```

### Contoh di Console:

```javascript
console.log(hasDriversLicense && hasGoodVision);
// true && true = true

// Kalau hasGoodVision = false:
console.log(hasDriversLicense && hasGoodVision);
// true && false = false

// OR operator:
console.log(hasDriversLicense || hasGoodVision);
// true || false = true  (cukup satu true!)

// NOT operator:
console.log(!hasDriversLicense);
// !true = false  (dibalik!)
```

### Poin Penting:
- `&&` = dua ampersand (bukan satu!)
- `||` = dua pipe/garis vertikal (bukan satu!)
- `!` = tanda seru (exclamation mark)
- Operator ini mengembalikan **boolean** (`true`/`false`)
- Cara kerjanya **persis sama** dengan truth table yang kita pelajari di lecture sebelumnya

> **Analogi Sederhana**: Di lecture sebelumnya kita belajar **resep** (teori truth table). Sekarang kita masuk **dapur** (kode nyata) dan masak pakai resep itu!

![Gambar: Operator Simbol di JS](./images/15-operator-simbol-js.jpg)

---

## BAGIAN 2: Keputusan dengan 2 Variabel — Sarah Boleh Mengemudi?

### Apa yang terjadi?
Instruktur menggunakan variabel boolean untuk menentukan **apakah Sarah boleh mengemudi**. Modelnya sederhana: Sarah boleh mengemudi kalau punya SIM **DAN** penglihatan baik.

### Contoh Kode Lengkap:

```javascript
const hasDriversLicense = true;   // A
const hasGoodVision = false;      // B (diubah ke false!)

// Test langsung operator:
console.log(hasDriversLicense && hasGoodVision);  // true && false = false
console.log(hasDriversLicense || hasGoodVision);  // true || false = true
console.log(!hasDriversLicense);                  // !true = false

// Menggunakan dalam if/else:
if (hasDriversLicense && hasGoodVision) {
  console.log("Sarah is able to drive");
} else {
  console.log("Someone else should drive");
}
// Output: "Someone else should drive"
```

### Kenapa "Someone else should drive"?

```
PROSES:
1. hasDriversLicense = true
2. hasGoodVision = false
3. true && false = false  (AND butuh SEMUA true!)
4. false -> masuk ELSE block
5. Output: "Someone else should drive"
```

### Kalau hasGoodVision diubah ke true:

```
PROSES:
1. hasDriversLicense = true
2. hasGoodVision = true
3. true && true = true  (SEMUA true!)
4. true -> masuk IF block
5. Output: "Sarah is able to drive"
```

### Poin Penting:
- Kondisi `if (A && B)` artinya "kalau A **dan** B keduanya true"
- Bisa langsung tulis kondisi di `if()` — tidak perlu buat variabel boolean terpisah
- Ini adalah **use case nyata** dari AND operator: menggabungkan syarat-syarat
- `hasDriversLicense && hasGoodVision` = model keputusan yang sederhana tapi powerful

> **Analogi Sederhana**: Bayangkan Sarah mau pinjam mobil ayah. Ayahnya bilang: "Boleh, TAPI harus punya SIM DAN penglihatan baik." Kalau salah satu tidak terpenuhi — Sarah tidak boleh pinjam!

![Gambar: Sarah Driving 2 Variabel](./images/15-sarah-driving-2var.jpg)

---

## BAGIAN 3: Keputusan dengan 3 Variabel — Ditambah isTired

### Apa yang terjadi?
Instruktur menaikkan level dengan menambah variabel ketiga: `isTired`. Sekarang keputusan Sarah mengemudi menjadi lebih kompleks dan realistis.

### Setup Baru:

```javascript
const hasDriversLicense = true;   // A
const hasGoodVision = true;       // B
const isTired = true;             // C (BARU!)
```

### Model Keputusan Baru:
Sarah boleh mengemudi kalau:
1. Punya SIM (`hasDriversLicense`)
2. Penglihatan baik (`hasGoodVision`)
3. **TIDAK** lelah (`!isTired`)

### Test dengan 3 Variabel:

```javascript
// OR dengan 3 variabel:
console.log(hasDriversLicense || hasGoodVision || isTired);
// true || true || true = true  (semua true, pasti true!)

// AND dengan 3 variabel:
console.log(hasDriversLicense && hasGoodVision && isTired);
// true && true && true = true  (semua true!)

// Tapi kalau salah satu false:
const hasDriversLicense = true;
const hasGoodVision = true;
const isTired = false;
console.log(hasDriversLicense && hasGoodVision && isTired);
// true && true && false = false  (cukup satu false!)
```

### Kode Keputusan Final:

```javascript
const hasDriversLicense = true;
const hasGoodVision = true;
const isTired = true;

// Sarah boleh mengemudi kalau punya SIM, penglihatan baik, DAN TIDAK lelah:
if (hasDriversLicense && hasGoodVision && !isTired) {
  console.log("Sarah is able to drive");
} else {
  console.log("Someone else should drive");
}
```

### Analisis Kasus 1: isTired = true (Sarah lelah!)

```
EVALUASI KONDISI:
hasDriversLicense = true
hasGoodVision = true
!isTired = !true = false   <- INI YANG BIKIN FALSE!

true && true && false = FALSE
-> ELSE dijalankan: "Someone else should drive"

Kenapa? Sarah punya SIM dan penglihatan baik, tapi dia LE LAH.
Lelah = bahaya untuk mengemudi! Jadi orang lain yang harus nyetir.
```

### Analisis Kasus 2: isTired = false (Sarah segar!)

```
EVALUASI KONDISI:
hasDriversLicense = true
hasGoodVision = true
!isTired = !false = true   <- Sekarang true!

true && true && true = TRUE
-> IF dijalankan: "Sarah is able to drive"

Sarah punya SIM, penglihatan baik, DAN tidak lelah -> BOLEH MENGE MUDI!
```

### Poin Penting:
- Bisa **menambah lebih dari 2** variabel: `A && B && C` — cukup tambahkan `&&` lagi
- `!isTired` artinya "TIDAK lelah" — kita **membalik** nilai isTired
- `!isTired` = true ketika `isTired` = false, dan sebaliknya
- Ini menunjukkan kekuatan boolean logic: bisa **model situasi kompleks** dengan kombinasi operator
- AND + NOT = "semua syarat harus terpenuhi, dan kondisi tertentu harus **TIDAK** terjadi"

> **Analogi Sederhana**: Sekarang ayah Sarah tambah syarat: "Boleh pinjam mobil, TAPI harus punya SIM DAN penglihatan baik DAN TIDAK boleh ngantuk." Tiga syarat sekaligus! Satu saja tidak terpenuhi -> Sarah jalan kaki!

![Gambar: Sarah Driving 3 Variabel](./images/15-sarah-driving-3var.jpg)

---

## BAGIAN 4: Diagram Alur Keputusan

### Visualisasi Alur:

```
                 MULAI CEK
                    |
                    v
        Cek 1: hasDriversLicense?
          |                |
        true             false -> ELSE (orang lain nyetir)
          |
          v
        Cek 2: hasGoodVision?
          |                |
        true             false -> ELSE (orang lain nyetir)
          |
          v
        Cek 3: !isTired? (TIDAK lelah?)
          |                |
        true             false -> ELSE (orang lain nyetir)
          |
          v
    SEMUA true? -> "Sarah is able to drive!"
```

### Cara Baca Kondisi:

```javascript
if (hasDriversLicense && hasGoodVision && !isTired)
```

Baca seperti kalimat: "Kalau Sarah punya SIM **dan** penglihatan baik **dan** tidak lelah, maka dia boleh mengemudi."

### Poin Penting:
- JavaScript mengecek dari **kiri ke kanan**
- `&&` bersifat **short-circuit**: kalau ketemu `false`, langsung berhenti dan hasilnya `false`
- Jadi kalau `hasDriversLicense` = false, JavaScript tidak perlu cek sisanya
- Ini membuat kode **efisien** — tidak buang waktu cek yang tidak perlu

> **Analogi Sederhana**: Bayangkan **antrian pemeriksaan keamanan bandara**. Cek 1: tiket? Kalau tidak punya tiket, langsung ditolak — tidak perlu cek tas dan metal detector. Begitu juga `&&` — kalau ketemu false, langsung berhenti!

![Gambar: Diagram Alur Sarah](./images/15-diagram-alur-sarah.jpg)

---

## BAGIAN 5: Recap — Ringkasan Lengkap

### Semua Konsep yang Dipelajari:

| Konsep | Penjelasan | Contoh |
|--------|------------|--------|
| **`&&`** | AND — semua harus true | `true && false` = `false` |
| **`||`** | OR — cukup satu true | `true || false` = `true` |
| **`!`** | NOT — membalik boolean | `!true` = `false` |
| **Multi-variabel** | Bisa lebih dari 2 variabel | `A && B && C` |
| **NOT + AND** | "Tidak" dalam kondisi | `hasSIM && !isTired` |
| **If/else + logical** | Keputusan kompleks | `if (A && B && !C)` |

### Cheat Sheet:

```javascript
// SETUP
const hasDriversLicense = true;
const hasGoodVision = true;
const isTired = false;

// TEST OPERATOR
console.log(hasDriversLicense && hasGoodVision);  // true && true = true
console.log(hasDriversLicense || hasGoodVision);  // true || true = true
console.log(!hasDriversLicense);                   // !true = false
console.log(!isTired);                             // !false = true

// KEPUTUSAN KOMPLEKS
if (hasDriversLicense && hasGoodVision && !isTired) {
  console.log("Sarah is able to drive");
} else {
  console.log("Someone else should drive");
}
// true && true && !false = true && true && true = TRUE!
// Output: "Sarah is able to drive"
```

### Pelajaran Penting:
1. Logical operators memungkinkan kita **model keputusan kompleks** dalam kode
2. `&&` = semua syarat harus terpenuhi
3. `||` = cukup satu syarat terpenuhi
4. `!` = membalik kondisi (negasi)
5. Bisa **menggabungkan** semua operator dalam satu kondisi
6. Jangan panik kalau bingung — **semua orang bingung** saat pertama kali belajar!
7. **Latihan** adalah cara terbaik untuk menguasai konsep ini

![Gambar: Ringkasan Logical Operators](./images/15-ringkasan-logical-operators.jpg)

---

## Referensi Tambahan dari javascript.info & MDN

Berdasarkan dokumentasi JavaScript terkini:

- **`&&` (AND)** bersifat **short-circuit**: kalau operand kiri falsy, operand kanan **tidak dievaluasi**. Ini berguna untuk conditional execution: `x && doSomething()` hanya menjalankan `doSomething()` kalau `x` truthy
- **`||` (OR)** juga short-circuit: kalau operand kiri truthy, operand kanan tidak dievaluasi. Sering dipakai untuk **default values**: `const name = input || "Anonymous"`
- **`!` (NOT)** mengkonversi ke boolean lalu membalik: `!0` = `true`, `!""` = `true`, `!"hello"` = `false`
- **`!!` (Double NOT)** adalah shorthand untuk `Boolean()`: `!!value` = `Boolean(value)`
- Precedence: `!` > `&&` > `||`, sehingga `a || b && c` dievaluasi sebagai `a || (b && c)`
- Logical operators di JavaScript **tidak selalu mengembalikan boolean** — mereka mengembalikan nilai operand yang menentukan hasil (short-circuit evaluation)
