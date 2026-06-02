# Type Conversion & Type Coercion di JavaScript

> Transkrip ini menjelaskan dua cara JavaScript mengubah tipe data: **type conversion** (manual) dan **type coercion** (otomatis). Bayangkan kamu punya dua mata uang — rupiah dan dolar. Kadang kamu **sendiri** yang tukar di money changer (conversion), kadang **kasir otomatis** mengubahnya saat kamu bayar (coercion).

---

## BAGIAN 1: Perbedaan Type Conversion vs Type Coercion

### Apa yang terjadi?
Instruktur menjelaskan bahwa di JavaScript ada **dua cara** mengubah tipe data. Keduanya terdengar mirip tapi **beda banget**. Type conversion itu kamu yang manual ubah. Type coercion itu JavaScript diam-diam ubah sendiri di belakang layar.

### Istilah Teknis:
- **Type Conversion** = Kamu **sendiri** yang mengubah tipe data secara eksplisit (manual). Bayangkan kamu **sendiri menukar baju seragam** jadi baju olahraga karena kamu tahu waktunya olahraga.
- **Type Coercion** = JavaScript **otomatis** mengubah tipe data di belakang layar tanpa kamu suruh (implicit). Bayangkan **tukang parkir otomatis ganti sepatumu** saat kamu masuk mushola — kamu nggak suruh, tapi dia lakukan sendiri.
- **Explicit** = Sengaja dilakukan, tertulis jelas di kode.
- **Implicit** = Tersembunyi, tidak tertulis di kode tapi tetap terjadi.

### Poin Penting:
- Ini konsep yang **sangat penting** karena dipakai di **setiap** bahasa pemrograman
- JavaScript punya sifat coercion yang kadang **aneh** — makanya harus dipahami!
- JavaScript hanya bisa convert ke **3 tipe**: `Number`, `String`, `Boolean`
- Tidak bisa convert ke `undefined` atau `null` (tidak masuk akal)
- Convert ke Boolean punya aturan khusus (dibahas di materi **truthy & falsy** terpisah)

> **Analogi Sederhana**: Bayangkan kamu punya kartu member toko. Type Conversion = kamu sendiri sengaja mendaftar jadi member. Type Coercion = toko otomatis bikinkan kartu member tanpa kamu minta.

![Gambar: Conversion vs Coercion](./images/11-konversi-vs-koersi.jpg)

---

## BAGIAN 2: Number() — Mengubah String jadi Angka

### Apa yang terjadi?
Instruktur membuat contoh: input dari form HTML (misalnya tahun lahir) selalu berupa **string**, bukan number. Kalau kita coba hitung `"1991" + 18`, hasilnya bukan `2009`, tapi `"199118"` (disambung!). Solusinya: pakai fungsi `Number()` untuk mengubah string jadi angka.

### Istilah Teknis:
- **`Number()`** = Fungsi bawaan JavaScript yang mengubah value jadi tipe number. Huruf **N** harus besar! Bayangkan seperti **kasir toko yang ngecek uang** — kalau uang asli, bisa ditukar jadi koin. Kalau uang palsu, ditolak.
- **Concatenation** = Penyambungan string. `"1991" + 18` = `"199118"` (disambung, bukan dijumlahkan!). Seperti **menyambung kertas** — bukan menghitung.
- **Function** = Kode yang melakukan tugas tertentu. Dipanggil dengan `namaFunction()`. Akan dibahas detail di section berikutnya.

### Contoh Kode:

```javascript
const inputYear = "1991";  // string dari form HTML

// MASALAH: string + number = disambung!
console.log(inputYear + 18);        // "199118" (salah!)

// SOLUSI: pakai Number()
console.log(Number(inputYear));     // 1991 (number, warna pink di console)
console.log(Number(inputYear) + 18); // 2009 (benar!)
```

### PENTING: Variabel Asli Tidak Berubah!

```javascript
const inputYear = "1991";
console.log(Number(inputYear));   // 1991 (number)
console.log(inputYear);           // "1991" (masih string!)
// Number() bikin nilai BARU, tidak mengubah variabel asli
```

### Poin Penting:
- Input dari form HTML **selalu string** — wajib di-convert kalau mau dihitung!
- `Number()` hanya bikin **salinan** dalam bentuk number, variabel aslinya **tidak berubah**
- Di console Chrome: number = warna **pink/putih**, string = warna **putih**
- Huruf **N** harus besar: `Number()` benar, `number()` salah

> **Analogi Sederhana**: Bayangkan `Number()` itu seperti **mesin fotokopi khusus**. Kamu masukkan kertas "1991" (teks), mesin mengeluarkan 1991 (angka). Tapi kertas aslimu tetap teks "1991" — mesin tidak mengubah kertas aslimu!

![Gambar: Number() Function](./images/11-number-function.jpg)

---

## BAGIAN 3: NaN — Not a Number (Tapi Sebenarnya Number!)

### Apa yang terjadi?
Instruktur mencoba mengubah string yang **bukan angka** (seperti `"Jonas"`) ke number. Hasilnya: `NaN` (Not a Number). Yang aneh: `typeof NaN` tetap menghasilkan `"number"`! Artinya NaN sebenarnya adalah **"invalid number"**, bukan "bukan number".

### Istilah Teknis:
- **`NaN`** = Singkatan "Not a Number", tapi sebenarnya artinya **"invalid number"**. Muncul kalau operasi angka **gagal** menghasilkan angka yang valid.
- **Invalid number** = Angka yang tidak valid. `NaN` tetap punya tipe `number`, tapi nilainya tidak berguna.

### Contoh Kode:

```javascript
console.log(Number("Jonas"));   // NaN (gagal convert!)
console.log(typeof NaN);        // "number" (aneh tapi benar!)
```

### Poin Penting:
- `NaN` muncul kalau operasi yang melibatkan angka **gagal** menghasilkan angka baru
- `typeof NaN` = `"number"` — jadi NaN itu **tetap number**, cuma **invalid**
- Anggap NaN = **"angka rusak"**, bukan "bukan angka"

> **Analogi Sederhana**: Bayangkan NaN itu seperti **kertas putos** di mesin fotokopi Number(). Mesin tetap mengeluarkan kertas (masih "number"), tapi isinya kosong/tidak valid. Jadi NaN = "hasil yang gagal", bukan "tidak ada hasil".

---

## BAGIAN 4: String() — Mengubah Angka jadi Teks

### Apa yang terjadi?
Instruktur menunjukkan cara sebaliknya: mengubah angka jadi string pakai `String()`. Ini **kurang penting** dibanding `Number()` karena JavaScript sering otomatis menconvert ke string via coercion. Tapi tetap perlu diketahui.

### Contoh Kode:

```javascript
console.log(String(23));    // "23" (string, warna putih di console)
console.log(23);            // 23 (number, warna pink di console)
```

### Poin Penting:
- Huruf **S** harus besar: `String()` benar, `string()` salah
- **Lebih jarang dipakai** daripada `Number()` karena coercion sering menconvert otomatis
- Di console: number = warna **pink**, string = warna **putih**

> **Analogi Sederhana**: `String()` itu seperti **mesin label** — kamu masukkan angka 23, mesin bikin label "23". Bentuknya berbeda tapi isinya mirip.

![Gambar: String() Function](./images/11-string-function.jpg)

---

## BAGIAN 5: Type Coercion — JavaScript Otomatis Convert!

### Apa yang terjadi?
Di sinilah bagian yang **paling penting** dan paling sering bikin bug! Type coercion terjadi otomatis ketika operator berhadapan dengan dua value yang **tipenya berbeda**. JavaScript diam-diam mengubah salah satunya supaya operasi bisa dilakukan. Yang bikin rumit: **setiap operator punya aturan coercion yang berbeda!**

### Istilah Teknis:
- **Type Coercion** = JavaScript otomatis mengubah tipe data di belakang layar. Bayangkan **penerjemah otomatis** — kalau dua orang bicara bahasa beda, penerjemah mengubah salah satunya supaya ngobrol lancar.
- **Operand** = Value yang dioperasikan. Di `2 + 3`, angka `2` dan `3` adalah operand.
- **Operator** = Simbol yang melakukan operasi (`+`, `-`, `*`, `/`).

### Aturan Coercion per Operator:

| Operator | Yang Terjadi | Contoh | Hasil |
|----------|---------------|--------|-------|
| `+` (plus) | Convert ke **STRING** | `"I am " + 23` | `"I am 23"` |
| `-` (minus) | Convert ke **NUMBER** | `"23" - "10"` | `13` |
| `*` (kali) | Convert ke **NUMBER** | `"23" * "2"` | `46` |
| `/` (bagi) | Convert ke **NUMBER** | `"23" / "2"` | `11.5` |

### Contoh Kode Detail:

```javascript
// Plus operator => convert ke STRING
console.log("I am " + 23 + " years old");  // "I am 23 years old"
// 23 (number) otomatis diubah jadi "23" (string)

// Minus operator => convert ke NUMBER
console.log("23" - "10" - "3");  // 10
// "23" dan "10" dan "3" otomatis diubah jadi number

// Kali operator => convert ke NUMBER
console.log("23" * "2");  // 46
// string otomatis diubah jadi number

// Bagi operator => convert ke NUMBER
console.log("23" / "2");  // 11.5
// string otomatis diubah jadi number
```

### Kenapa Plus Berbeda?

```javascript
// PLUS: "3" + 3 = "33" (string disambung!)
console.log("3" + 3);       // "33" (string)

// MINUS: "3" - 3 = 0 (dihitung sebagai angka!)
console.log("3" - 3);       // 0 (number)
```

### Poin Penting:
- Operator `+` itu **penyambung string** kalau salah satu operand string — HATI-HATI INI!
- Operator `-`, `*`, `/` selalu convert ke **number** — karena operasi matematika harus pakai angka
- Template literal (`${...}`) juga melakukan coercion ke string
- Kalau JavaScript tidak punya coercion, kita harus tulis `String(23)` setiap kali
- **Banyak programmer pemula bingung** karena tidak tahu aturan ini!

> **Analogi Sederhana**: Bayangkan operator itu seperti **wasit di cabang olahraga berbeda**. Wasit renang (`-`, `*`, `/`) wajib semua pemain pakai baju renang (number). Wasit drama (`+`) wajib semua pemain pakai naskah (string). Wasitnya yang tentukan "seragam" apa yang harus dipakai!

![Gambar: Coercion per Operator](./images/11-koersi-operator.jpg)

---

## BAGIAN 6: Permainan "Tebak Output!"

### Apa yang terjadi?
Instruktur menguji pemahaman coercion dengan permainan "tebak output". Ini contoh-contoh yang bikin pusing kalau belum paham aturannya. Kuncinya: **evaluasi dari kiri ke kanan**, dan perhatikan **setiap operator**.

### Soal 1:

```javascript
let n = "1" + 1;   // "1" (string) + 1 (number)
n = n - 1;
console.log(n);
```

**Jawaban: `10`**

Langkah demi langkah:
1. `"1" + 1` → plus = convert ke string → `"1" + "1"` = `"11"` (string)
2. `n = "11" - 1` → minus = convert ke number → `11 - 1` = `10` (number)

### Soal 2:

```javascript
console.log(2 + 3 + 4 + "5");
```

**Jawaban: `"95"` (string)**

Langkah demi langkah:
1. `2 + 3` = `5` (number + number = number)
2. `5 + 4` = `9` (number + number = number)
3. `9 + "5"` → plus + string = convert ke string → `"9" + "5"` = `"95"` (string!)

### Soal 3:

```javascript
console.log("10" - "4" - "3" - 2 + "5");
```

**Jawaban: `"15"` (string)**

Langkah demi langkah:
1. `"10" - "4"` → minus = convert ke number → `10 - 4` = `6`
2. `6 - "3"` → minus = convert ke number → `6 - 3` = `3`
3. `3 - 2` = `1` (number)
4. `1 + "5"` → plus + string = convert ke string → `"1" + "5"` = `"15"` (string!)

### Poin Penting:
- Selalu evaluasi **dari kiri ke kanan**
- Perhatikan **operator apa** yang dipakai di setiap langkah
- Kalau operator `+` dan salah satu operand string = **sambung string**
- Kalau operator `-`, `*`, `/` = **hitung angka** (convert ke number dulu)
- Latihan ini **sangat penting** supaya kamu bisa menulis kode tanpa bug!

> **Analogi Sederhana**: Ini seperti matematika di sekolah — selesaikan yang di kiri dulu, baru lanjut ke kanan. Bedanya, setiap "tanda operasi" punya aturan coercion sendiri!

![Gambar: Tebak Output](./images/11-tebak-output.jpg)

---

## BAGIAN 7: Opini tentang Coercion — Teman atau Musuh?

### Apa yang terjadi?
Instruktur menjelaskan bahwa banyak programmer **tidak suka** type coercion karena bisa bikin **bug yang tidak terduga**. Tapi menurut instruktur, coercion sebenarnya **berguna** kalau kamu paham aturannya. Coercion membuat kode lebih pendek dan mudah dibaca.

### Poin Penting:
- **Bug terjadi kalau kamu TIDAK TAHU** aturan coercion — kalau tahu, bisa dihindari
- Coercion membuat kita bisa tulis `"I am " + 23` tanpa perlu `String(23)`
- Template literal juga memanfaatkan coercion
- Menurut instruktur: **pelajari aturannya, lalu embrace (terima) coercion di kodemu**
- Di bahasa lain (seperti Python), coercion tidak seagresif JavaScript

> **Analogi Sederhana**: Coercion itu seperti **pisau dapur**. Kalau kamu tahu cara pakainya, sangat berguna untuk masak. Kalau tidak tahu, bisa melukai jari. Jadi pelajari cara pakainya, jangan takut!

---

## BAGIAN 8: Recap — Ringkasan Lengkap

### Semua Konsep yang Dipelajari:

| Konsep | Penjelasan | Analogi |
|--------|------------|---------|
| **Type Conversion** | Manual, kamu yang tulis di kode | Kamu sendiri tukar baju |
| **Type Coercion** | Otomatis, JavaScript yang lakukan | Tukang parkir ganti sepatumu |
| **`Number()`** | Convert ke angka | Kasir cek uang |
| **`String()`** | Convert ke teks | Mesin label |
| **`NaN`** | Invalid number (bukan "bukan number") | Kertas putos dari mesin |
| **`+` operator coercion** | Convert ke string, lalu sambung | Wasit drama |
| **`- * /` operator coercion** | Convert ke number, lalu hitung | Wasit renang |

### Cheat Sheet:

```javascript
// TYPE CONVERSION (manual)
Number("1991")      // 1991 (number)
String(23)          // "23" (string)
Number("Jonas")     // NaN (invalid number)

// TYPE COERCION (otomatis)
"I am " + 23        // "I am 23"    (+ => string)
"23" - "10"         // 13           (- => number)
"23" * "2"          // 46           (* => number)
"23" / "2"          // 11.5         (/ => number)

// HATI-HATI!
"3" + 3             // "33" (string, disambung!)
"3" - 3             // 0 (number, dihitung!)

// NaN
typeof NaN           // "number" (aneh tapi bener!)
```

![Gambar: Ringkasan](./images/11-ringkasan-konversi.jpg)

---

## Referensi Tambahan dari MDN & javascript.info

Berdasarkan dokumentasi JavaScript terkini:

- **`Number()`** mengubah berbagai tipe ke number: `Number(true)` = `1`, `Number(false)` = `0`, `Number(null)` = `0`, `Number(undefined)` = `NaN`
- **String yang tidak valid** akan menghasilkan `NaN`: `Number("123z")` = `NaN`, `Number("   123   ")` = `123` (spasi di-trim)
- **Unary plus** (`+value`) adalah shorthand untuk `Number()`: `+"23"` = `23`, `+true` = `1`
- **`Number.isNaN()`** adalah cara yang lebih aman untuk cek NaN dibanding global `isNaN()`
- **Coercion bug klasik**: `"5" + 3` = `"53"` (string), tapi `"5" - 3` = `2` (number) — selalu perhatikan operator!
