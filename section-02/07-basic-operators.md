# Basic Operators (Operator Dasar) di JavaScript

> Transkrip ini menjelaskan **berbagai jenis operator** di JavaScript: **arithmetic** (matematika), **string concatenation** (menyambung teks), **assignment** (penugasan), dan **comparison** (perbandingan). Bayangkan kamu sedang mengenal **kumpulan alat tukang** — tiap alat punya fungsi berbeda untuk mengolah nilai.

---

## BAGIAN 1: Apa Itu Operator?

### Apa yang terjadi?
Instruktur menjelaskan definisi operator: sesuatu yang memungkinkan kita **mentransformasi nilai**, **menggabungkan nilai**, atau **bekerja dengan nilai**. Ada banyak kategori operator.

### Istilah Teknis:
- **Operator** = Simbol/fungsi yang mengolah nilai. Bayangkan seperti **alat tukang** — ada palu, obeng, gergaji — tiap alat buat pekerjaan berbeda.
- **Value** = Nilai data (angka, teks, boolean, dll). Bayangkan seperti **bahan baku** yang diolah oleh alat tukang.
- **Transform** = Mengubah nilai dari satu bentuk ke bentuk lain. Bayangkan seperti **memotong kayu** jadi bentuk baru.
- **Operand** = Nilai yang dioperasikan oleh operator. Bayangkan seperti **bahan yang dipukul palu**.

### Kategori Operator yang Dipelajari:

| Kategori | Fungsi | Contoh |
|----------|--------|--------|
| **Arithmetic** | Matematika (hitung) | `+`, `-`, `*`, `/`, `**`, `%` |
| **String** | Menyambung teks | `+` (concatenation) |
| **Assignment** | Mengisi/mengubah variabel | `=`, `+=`, `-=`, `*=`, `++`, `--` |
| **Comparison** | Membandingkan nilai | `>`, `<`, `>=`, `<=`, `==`, `===` |
| **Logical** | Logika (dan/atau/bukan) | `&&`, `||`, `!` *(dibahas nanti)* |
| **typeof** | Cek tipe data | `typeof value` |

> **Analogi**: Bayangkan kamu punya **kotak peralatan**. Ada kalkulator (arithmetic), lem (string), pena (assignment), timbangan (comparison), dan lup (typeof). Tiap alat dipakai sesuai kebutuhan!

![Gambar: Kategori Operator](./images/07-operator-overview.jpg)

---

## BAGIAN 2: Arithmetic Operators — Operator Matematika

### Apa yang terjadi?
Instruktur menunjukkan semua operator matematika dasar. Dimulai dari menghitung umur Jonas (2037 - 1991 = 46) dan Sarah (2037 - 2018 = 19). Lalu menunjukkan bahwa nilai `2037` yang berulang sebaiknya disimpan di variabel `now`.

### Istilah Teknis:
- **Arithmetic operators** = Operator untuk hitung matematika. Bayangkan seperti **tombol di kalkulator**.
- **Repeating value** = Nilai yang muncul berulang-ulang di kode. Bayangkan seperti **menulis nama yang sama di 10 tempat** — lebih baik disingkat jadi satu variabel.
- **Descriptive variable names** = Nama variabel yang jelas dan menggambarkan isinya (`ageJonas`, bukan `age1`). Bayangkan seperti **label nama di kotak** — "Buku Matematika" jauh lebih jelas dari "Kotak 1".

### Contoh Kode:

```javascript
// Simpan tahun sekarang di variabel supaya tidak berulang
const now = 2037;

// Hitung umur (kurang)
const ageJonas = now - 1991;    // 2037 - 1991 = 46
const ageSarah = now - 2018;    // 2037 - 2018 = 19

console.log(ageJonas, ageSarah);  // 46 19

// Kali dan bagi
console.log(ageJonas * 2);       // 92
console.log(ageJonas / 10);      // 4.6

// Pangkat (exponentiation)
console.log(2 ** 3);             // 8 (2 * 2 * 2)
```

### Daftar Operator Matematika:

| Simbol | Nama | Contoh | Hasil |
|--------|------|--------|-------|
| `+` | Penjumlahan | `10 + 5` | `15` |
| `-` | Pengurangan | `2037 - 1991` | `46` |
| `*` | Perkalian | `46 * 2` | `92` |
| `/` | Pembagian | `46 / 10` | `4.6` |
| `**` | Pangkat | `2 ** 3` | `8` |
| `%` | Sisa bagi (modulo) | `8 % 3` | `2` |

### Poin Penting:
- Operator `-` dipakai untuk menghitung umur: `tahunSekarang - tahunLahir`
- Kalau ada nilai yang berulang (misalnya `2037`), simpan di **variabel** — jangan tulis berkali-kali
- Gunakan nama variabel **deskriptif** (`ageJonas`, `ageSarah`) bukan (`age1`, `age2`)
- `console.log(a, b)` bisa mencetak **beberapa nilai sekaligus**, pisahkan dengan koma
- Operator `**` artinya pangkat: `2 ** 3` = 2 x 2 x 2 = 8

> **Analogi Sederhana**: Operator matematika itu persis seperti **kalkulator**. Kamu ketik `46 - 1991` di kalkulator, hasilnya keluar. Di JavaScript juga sama — tinggal pakai simbol-simbolnya!

![Gambar: Arithmetic Operators](./images/07-arithmetic-operators.jpg)

---

## BAGIAN 3: String Concatenation — Menyambung Teks

### Apa yang terjadi?
Instruktur menunjukkan bahwa operator `+` punya **dua fungsi**: selain menambah angka, juga bisa **menyambung string** (teks). Contoh: `"Jonas" + " " + "Schmedtmann"` menghasilkan `"Jonas Schmedtmann"`.

### Istilah Teknis:
- **Concatenation** = Menyambung/menggabungkan dua string atau lebih jadi satu. Bayangkan seperti **menyambung kertas** dengan selotip — kertas 1 + kertas 2 = kertas panjang.
- **String literal** = Teks yang ditulis langsung di kode, diapit tanda kutip (`"..."` atau `'...'`). Bayangkan seperti **kata-kata yang diapit tanda kutip** di buku.

### Contoh Kode:

```javascript
const firstName = "Jonas";
const lastName = "Schmedtmann";

// Menyambung tanpa spasi
console.log(firstName + lastName);        // "JonasSchmedtmann"

// Menyambung DENGAN spasi (tambah string " ")
console.log(firstName + " " + lastName);  // "Jonas Schmedtmann"
```

### Poin Penting:
- Operator `+` punya **dua fungsi**: (1) menambah angka, (2) menyambung teks
- Kalau kedua operand string, `+` akan **menyambung**, bukan menambah
- Untuk bikin spasi antar kata, tambahkan string `" "` (string berisi satu spasi)
- Urutan sambungan: `firstName + " " + lastName` = "Jonas" + " " + "Schmedtmann"
- Ada cara lebih baik yaitu **template strings** (dibahas nanti)

> **Analogi Sederhana**: Bayangkan kamu punya tiga potong kertas: (1) "Jonas", (2) " " (spasi kosong), (3) "Schmedtmann". Operator `+` itu seperti **selotip** yang menyambung ketiga kertas jadi satu: "Jonas Schmedtmann".

![Gambar: String Concatenation](./images/07-string-concatenation.jpg)

---

## BAGIAN 4: typeof Operator

### Apa yang terjadi?
Instruktur menyebutkan operator `typeof` yang sudah pernah dipakai sebelumnya. Operator ini dipakai untuk **mengecek tipe data** suatu nilai.

### Istilah Teknis:
- **typeof** = Operator yang mengembalikan tipe data suatu nilai dalam bentuk string. Bayangkan seperti **pemindai** yang mengecek "ini barang apa?" — angka, teks, boolean, dll.

### Contoh Kode:

```javascript
console.log(typeof 46);           // "number"
console.log(typeof "Jonas");      // "string"
console.log(typeof true);         // "boolean"
console.log(typeof undefined);    // "undefined"
```

### Poin Penting:
- `typeof` dipakai untuk **mengecek tipe data** suatu nilai
- Hasilnya selalu berupa **string** (misalnya `"number"`, `"string"`, `"boolean"`)
- Sudah dipelajari sebelumnya, jadi tidak dibahas ulang detail di sini

---

## BAGIAN 5: Assignment Operators — Operator Penugasan

### Apa yang terjadi?
Instruktur menjelaskan berbagai operator assignment. Dimulai dari `=` (yang sebenarnya juga operator!), lalu shortcut seperti `+=`, `-=`, `*=`, `++`, dan `--`.

### Istilah Teknis:
- **Assignment operator** = Operator yang **mengisi nilai ke variabel**. Bayangkan seperti **menulis di buku tulis** — kamu mengisi buku dengan sesuatu.
- **Compound assignment** = Shortcut yang menggabungkan operasi matematika + assignment. `x += 10` sama dengan `x = x + 10`. Bayangkan seperti **cara cepat nulis** — daripada nulis panjang, singkat saja.
- **Increment (`++`)** = Menambah 1. Bayangkan seperti **hitungan naik** di lift: lantai 1, 2, 3...
- **Decrement (`--`)** = Mengurangi 1. Bayangkan seperti **hitungan mundur**: 3, 2, 1...

### Contoh Kode (Jejak nilai `x`):

```javascript
let x = 10 + 5;    // x = 15 (10+5 dihitung dulu, baru diisi ke x)
x += 10;           // x = 25 (sama dengan x = x + 10 = 15 + 10)
x *= 4;            // x = 100 (sama dengan x = x * 4 = 25 * 4)
x++;               // x = 101 (sama dengan x = x + 1 = 100 + 1)
x--;               // x = 100 (sama dengan x = x - 1 = 101 - 1)
x--;               // x = 99  (sama dengan x = x - 1 = 100 - 1)
```

### Tabel Shortcut Assignment:

| Shortcut | Arti | Contoh |
|----------|------|--------|
| `x = value` | Isi x dengan nilai | `x = 15` |
| `x += n` | `x = x + n` | `x += 10` → 15+10=25 |
| `x -= n` | `x = x - n` | `x -= 5` → 25-5=20 |
| `x *= n` | `x = x * n` | `x *= 4` → 25*4=100 |
| `x /= n` | `x = x / n` | `x /= 2` → 100/2=50 |
| `x++` | `x = x + 1` | x=100 → 101 |
| `x--` | `x = x - 1` | x=101 → 100 |

### Poin Penting:
- Tanda `=` itu sendiri **adalah operator** (assignment operator), bukan "sama dengan" matematika
- Dalam satu baris bisa ada **lebih dari satu operator**: `let x = 10 + 5` ada `+` dan `=`
- Operator `+` dieksekusi **dulu** sebelum `=` (10+5=15, baru diisi ke x)
- Shortcut assignment (`+=`, `*=`, `++`, `--`) bikin kode lebih **ringkas**
- Karena nilai x berubah-ubah, kita pakai **`let`**, bukan `const`

> **Analogi Sederhana**: Bayangkan variabel `x` itu seperti **papan skor** di pertandingan. Skornya bisa naik (`++`), turun (`--`), ditambah poin (`+=`), atau dikali (`*=`). Dan `x = 10 + 5` artinya: hitung dulu 10+5=15, baru tulis hasilnya di papan skor!

![Gambar: Assignment Operators](./images/07-assignment-operators.jpg)

---

## BAGIAN 6: Comparison Operators — Operator Perbandingan

### Apa yang terjadi?
Instruktur menjelaskan operator perbandingan yang **selalu menghasilkan Boolean** (`true` atau `false`). Contoh: apakah umur Jonas > umur Sarah? Apakah Sarah sudah dewasa (>= 18)?

### Istilah Teknis:
- **Comparison operator** = Operator yang membandingkan dua nilai dan menghasilkan `true` atau `false`. Bayangkan seperti **hakim** yang menjawab "YA" atau "TIDAK".
- **Boolean result** = Hasil dari comparison selalu `true` (benar) atau `false` (salah). Bayangkan seperti **lampu lalu lintas** — cuma hijau atau merah, tidak ada "mungkin".
- **Full age** = Dewasa (minimal 18 tahun). Contoh praktis operator `>=`.
- **Condition** = Kondisi/pernyataan yang bisa benar atau salah. Bayangkan seperti **pertanyaan ya/tidak**.

### Contoh Kode:

```javascript
const now = 2037;
const ageJonas = now - 1991;   // 46
const ageSarah = now - 2018;   // 19

// Perbandingan umur
console.log(ageJonas > ageSarah);         // true (46 > 19)
console.log(ageSarah >= 18);              // true (19 >= 18) — Sarah dewasa!

// Simpan hasil di variabel
const isFullAge = ageSarah >= 18;         // true

// Perbandingan langsung tanpa variabel perantara
console.log(now - 1991 > now - 2018);     // true (46 > 19)
```

### Daftar Operator Perbandingan:

| Simbol | Arti | Contoh | Hasil |
|--------|------|--------|-------|
| `>` | Lebih besar | `46 > 19` | `true` |
| `<` | Lebih kecil | `19 < 46` | `true` |
| `>=` | Lebih besar atau sama dengan | `18 >= 18` | `true` |
| `<=` | Lebih kecil atau sama dengan | `17 <= 18` | `true` |
| `==` | Sama dengan (nilai saja) | `"19" == 19` | `true` |
| `===` | Sama persis (nilai DAN tipe) | `"19" === 19` | `false` |

### Poin Penting:
- Operator perbandingan **SELALU** menghasilkan `true` atau `false` (Boolean)
- `>=` artinya "lebih besar ATAU sama dengan" — jadi `18 >= 18` itu `true`
- Hasil perbandingan bisa **disimpan di variabel**: `const isFullAge = ageSarah >= 18`
- Ini akan sangat berguna nanti saat membuat **keputusan di kode** (if/else)
- VS Code cukup pintar untuk **menebak tipe variabel** dari kode yang kita tulis

### Contoh Tiga Skenario Sarah:

```
Sarah lahir 2018 → umur 19 → 19 >= 18 → true  (Dewasa!)
Sarah lahir 2019 → umur 18 → 18 >= 18 → true  (Dewasa! karena >= termasuk 18)
Sarah lahir 2020 → umur 17 → 17 >= 18 → false (Belum dewasa)
```

> **Analogi Sederhana**: Operator perbandingan itu seperti **petugas keamanan** di pintu club. Dia cek KTP: "Umur kamu >= 18?" Kalau ya, jawabannya `true` (boleh masuk). Kalau tidak, `false` (ditolak). Selalu hanya dua jawaban: ya atau tidak!

![Gambar: Comparison Operators](./images/07-comparison-operators.jpg)

---

## BAGIAN 7: Operator Precedence — Urutan Eksekusi (Preview)

### Apa yang terjadi?
Instruktur menunjukkan kode yang menggabungkan beberapa operator sekaligus: `now - 1991 > now - 2018`. JavaScript harus tahu mana yang dihitung dulu — pengurangan atau perbandingan? Ternyata JavaScript bisa menghitungnya dengan benar karena ada **aturan urutan operator** (precedence).

### Istilah Teknis:
- **Operator precedence** = Aturan urutan eksekusi operator. Bayangkan seperti **antrian** — siapa yang dilayani dulu di kasir.
- **Expression** = Kombinasi nilai dan operator yang menghasilkan nilai baru. Bayangkan seperti **resep masakan** — ikuti urutannya, hasilnya jadi makanan.

### Contoh Kode:

```javascript
const now = 2037;

// Kode ini:
console.log(now - 1991 > now - 2018);

// JavaScript memprosesnya seperti ini:
// Langkah 1: now - 1991 = 46
// Langkah 2: now - 2018 = 19
// Langkah 3: 46 > 19 = true

// JADI BUKAN dari kiri ke kanan! Matematika dulu, baru perbandingan
```

### Poin Penting:
- JavaScript punya **aturan urutan** (precedence) operator mana yang dijalankan duluan
- Matematika (`-`, `+`, `*`) dijalankan **lebih dulu** dari perbandingan (`>`, `<`)
- Seperti di matematika sekolah: `2 + 3 * 4` = 14 (kali dulu, baru tambah)
- Detail lengkap precedence akan dibahas di **video berikutnya**
- Ini penting supaya kode yang banyak operator bisa berjalan benar

> **Analogi Sederhana**: Bayangkan kamu di **restoran**. Masakannya dimasak khusus dulu (arithmetic), baru disajikan di meja (comparison). Tidak bisa dibandingkan sebelum keduanya siap!

---

## BAGIAN 8: Ringkasan dan Kesimpulan

### Gambaran Besar Seluruh Topik:

```
OPERATOR JAVASCRIPT DASAR
├── Arithmetic (+, -, *, /, **, %)
│   └── Seperti KALKULATOR — buat hitung matematika
├── String Concatenation (+)
│   └── Seperti SELOTIP — nyambungin teks jadi satu
├── typeof
│   └── Seperti PEMINDAI — cek tipe data
├── Assignment (=, +=, -=, *=, ++, --)
│   └── Seperti PENA — nulis/ngisi variabel
├── Comparison (>, <, >=, <=)
│   └── Seperti HAKIM — jawab true atau false
└── Precedence (aturan urutan)
    └── Seperti ANTRIAN — siapa duluan, siapa belakangan
```

### Istilah-Istilah yang Dipelajari:

| Istilah | Arti | Analogi |
|---------|------|---------|
| **Operator** | Simbol untuk mengolah nilai | Alat tukang |
| **Operand** | Nilai yang dioperasikan | Bahan baku |
| **Arithmetic** | Operator matematika | Kalkulator |
| **Exponentiation (`**`)** | Pangkat | 2x2x2 |
| **Concatenation** | Menyambung string | Selotip |
| **Assignment (`=`)** | Mengisi variabel | Menulis di buku |
| **Compound assignment** | Shortcut hitung+isi | Cara cepat nulis |
| **Increment (`++`)** | Tambah 1 | Hitungan naik |
| **Decrement (`--`)** | Kurang 1 | Hitungan mundur |
| **Comparison** | Membandingkan dua nilai | Hakim ya/tidak |
| **Boolean** | true/false | Lampu hijau/merah |
| **Precedence** | Urutan eksekusi operator | Antrian kasir |
| **Descriptive name** | Nama variabel yang jelas | Label di kotak |

### Tips dari Instruktur:
1. Gunakan **`const` secara default** — lihat bagaimana instruktur selalu pakai `const` untuk variabel yang tidak berubah
2. Pakai **nama variabel deskriptif** — `ageJonas` lebih baik dari `age1`
3. Kalau nilai berulang, **simpan di variabel** supaya tidak nulis berkali-kali
4. Hasil comparison bisa **disimpan di variabel** untuk dipakai nanti
5. **Belajar tidak linear** — ada hal yang belum dipahami sekarang, tapi akan dipahami nanti

![Gambar: Ringkasan Operator](./images/07-ringkasan-operator.jpg)

---

## Referensi Tambahan (dari MDN Web Docs)

Menurut dokumentasi resmi MDN:

1. **Arithmetic operators** mencakup `+` (addition), `-` (subtraction), `*` (multiplication), `/` (division), `%` (remainder/modulo), dan `**` (exponentiation). Mereka mengambil nilai numerik dan menghasilkan satu nilai numerik.

```javascript
// Remainder/Modulo — sisa dari pembagian
console.log(8 % 3);   // 2 (karena 8/3 = 2 sisa 2)
console.log(10 % 2);  // 0 (karena 10/2 = 5 sisa 0)

// Operator + bisa tambah angka ATAU sambung string
console.log(2 + 2);              // 4 (angka + angka)
console.log("hello " + "world"); // "hello world" (string + string)
console.log(2 + true);           // 3 (true diubah jadi 1)
```

2. **Compound assignment** seperti `+=`, `-=`, `*=` masing-masing sama dengan bentuk panjangnya. `++` dan `--` bisa dipakai sebagai **prefix** (`++x`) atau **postfix** (`x++`) — ada perbedaan halus yang akan dipelajari nanti.

3. **Comparison operators** menghasilkan Boolean. Perhatikan perbedaan `==` (loose equality — hanya cek nilai) dan `===` (strict equality — cek nilai DAN tipe):

```javascript
console.log(19 == "19");   // true  (nilai sama, tipe berbeda tapi masih "sama")
console.log(19 === "19");  // false (nilai sama, TAPI tipe beda: number vs string)
// BEST PRACTICE: Selalu gunakan === (strict equality)!
```

---

*Bagian ini merupakan penjelasan dari Section 1 tentang Basic Operators. Topik selanjutnya: **Operator Precedence** (Urutan Eksekusi Operator).*
