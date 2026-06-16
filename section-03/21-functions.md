# Functions di JavaScript

> Transkrip ini menjelaskan **Functions** — building block utama di JavaScript. Function itu potongan kode yang bisa **dipakai ulang** berulang kali. Function bisa **menerima input** (parameters/arguments), **memproses data** (function body), dan **mengembalikan output** (return). Konsep ini dijelaskan dengan analogi **food processor** dan prinsip **DRY (Don't Repeat Yourself)**.

---

## BAGIAN 1: Apa Itu Function?

### Apa yang terjadi?
Instruktur mengenalkan function sebagai **building block fundamental** di JavaScript — potongan kode yang bisa dipakai berulang kali, seperti variabel tapi untuk **blok kode** utuh, bukan cuma satu nilai.

### Istilah Teknis:
- **Function** = Potongan kode yang bisa **dipakai ulang**. Bayangkan **stempel** — kamu ukir sekali (bikin function), terus bisa cap berkali-kali (panggil function) di mana saja.
- **Function Declaration** = Cara bikin function baru. Pakai keyword `function`, lalu nama, lalu `()`, lalu `{ }`.

### Anatomi Function:

```javascript
function logger() {       // function declaration
  console.log("My name is Jonas");  // function body
}

logger();  // calling / running / invoking
logger();  // bisa panggil berkali-kali!
logger();  // output muncul 3x
```

### 3 Istilah yang Artinya Sama:
- **Calling** the function
- **Running** the function
- **Invoking** the function

Ketiganya artinya: **memanggil/menjalankan** function yang sudah didefinisikan.

### Poin Penting:
- Function = seperti variabel tapi untuk **blok kode** (bukan cuma satu nilai)
- Bikin sekali, pakai **berulang kali** — ini inti dari function!
- Function **tidak jalan** kalau tidak dipanggil (calling/running/invoking)
- Bisa dipanggil **sebanyak apapun** yang kamu mau

> **Analogi Sederhana**: Bayangkan kamu punya **stempel nama**. Sekali kamu bikin stempelnya (function declaration), kamu bisa cap stempel itu di mana saja, kapan saja, sebanyak apapun (calling). Nggak perlu tulis nama manual berkali-kali!

![Gambar: Anatomi Function](./images/21-anatomi-function.jpg)

---

## BAGIAN 2: Parameters dan Arguments

### Apa yang terjadi?
Instruktur menjelaskan bahwa function bisa **menerima data masuk** (input) lewat **parameters**, dan saat function dipanggil, data asli yang dimasukkan disebut **arguments**.

### Istilah Teknis:
- **Parameters** = Tempat kosong/placeholder yang didefinisikan saat **membuat** function. Bayangkan **mangkuk kosong** di meja — nanti akan diisi dengan bahan makanan.
- **Arguments** = Nilai asli yang dimasukkan saat **memanggil** function. Bayangkan **bahan makanan** yang kamu masukkan ke mangkuk kosong.

### Contoh:

```javascript
//              parameters (tempat kosong)
//                 ↓       ↓
function fruitProcessor(apples, oranges) {
  console.log(apples, oranges);  // pakai seperti variabel
  const juice = `Juice with ${apples} apples and ${oranges} oranges`;
  return juice;
}

//           arguments (nilai asli)
//              ↓   ↓
fruitProcessor(5, 0);   // apples = 5, oranges = 0
fruitProcessor(2, 4);   // apples = 2, oranges = 4
```

### Hubungan Parameters dan Arguments:

```
DEFINISI:  function fruitProcessor(apples, oranges) { ... }
                                 ↑         ↑
                              parameters (tempat kosong)

PANGGIL:   fruitProcessor(5, 0);
                             ↑ ↑
                          arguments (nilai asli)

Hasilnya:  apples = 5,  oranges = 0
```

### Poin Penting:
- **Parameters** = di definisi function = **tempat kosong** (seperti mangkuk)
- **Arguments** = saat panggil function = **nilai asli** (seperti bahan makanan)
- Arguments **mengisi** parameters saat function dipanggil
- Function bisa punya **0 parameter** (tanpa input) atau **banyak parameter**
- Kalau tidak ada parameter, arguments yang dimasukkan **diabaikan**

> **Analogi Sederhana**: Bayangkan **formulir pendaftaran**. Parameters = kotak-kotak kosong di formulir ("Nama:", "Umur:"). Arguments = data yang kamu isi di kotak itu ("Budi", "20"). Formulir (function) butuh kotak kosong dulu, baru kamu isi saat daftar (calling).

![Gambar: Parameters vs Arguments](./images/21-parameters-vs-arguments.jpg)

---

## BAGIAN 3: Function Seperti Mesin (Food Processor)

### Apa yang terjadi?
Instruktur memperkenalkan **analogi terbaik** untuk function: **food processor** (blender/juicer). Kamu masukkan bahan (input), mesin memproses (body), dan keluar hasil (return).

### Analogi Food Processor:

```
INPUT (bahan)  →  MESIN (function body)  →  OUTPUT (hasil)
5 apel + 0 jeruk → blender memproses     → juice apel
(arguments)       (function body)         (return value)
```

### Kode Lengkap:

```javascript
function fruitProcessor(apples, oranges) {
  // BODY: mesin memproses data
  const juice = `Juice with ${apples} apples and ${oranges} oranges`;
  
  // RETURN: keluarkan hasil
  return juice;
}

// PANGGIL dengan input berbeda = output berbeda!
const appleJuice = fruitProcessor(5, 0);
// appleJuice = "Juice with 5 apples and 0 oranges"

const appleOrangeJuice = fruitProcessor(2, 4);
// appleOrangeJuice = "Juice with 2 apples and 4 oranges"
```

### Flow Lengkap:

1. **Definisikan** function (bikin mesinnya)
2. **Panggil** function dengan arguments (masukin bahan ke mesin)
3. Arguments masuk ke **parameters** (bahan masuk ke mangkuk mesin)
4. **Function body** dijalankan (mesin memproses)
5. **Return** mengeluarkan nilai (mesin keluarkan hasil)
6. Hasil **tertangkap** di variabel (hasil disimpan)

### Poin Penting:
- Function itu seperti **mesin**: terima input → proses → kasih output
- **Input** = arguments yang masuk ke parameters
- **Proses** = kode di dalam function body
- **Output** = nilai yang di-return
- Panggil dengan **input berbeda** = **output berbeda** — itu kekuatan function!

> **Analogi Sederhana**: Bayangkan **blender/juicer**. Kamu masukin buah (arguments = 5 apel, 0 jeruk). Blender memproses (function body = bikin string juice). Keluar hasil (return = "Juice with 5 apples and 0 oranges"). Kalau kamu masukin buah lain (2 apel, 4 jeruk), hasilnya beda!

![Gambar: Function Seperti Mesin](./images/21-function-seperti-mesin.jpg)

---

## BAGIAN 4: Return — Mengembalikan Nilai

### Apa yang terjadi?
Instruktur menjelaskan **return** — keyword yang bikin function **menghasilkan nilai** yang bisa dipakai di luar function. Ini bagian **paling penting** dari function karena tanpa return, function tidak menghasilkan apa-apa.

### Istilah Teknis:
- **Return** = Keyword yang **mengembalikan nilai** dari function ke pemanggil. Bayangkan **resi/orderan** — setelah mesin selesai kerja, dia kasih kamu resi (return value) yang bisa kamu simpan atau pakai.

### Cara 1: Tangkap Hasil di Variabel

```javascript
function fruitProcessor(apples, oranges) {
  const juice = `Juice with ${apples} apples and ${oranges} oranges`;
  return juice;  // kirim nilai keluar dari function
}

const appleJuice = fruitProcessor(5, 0);
//                 ↑ hasil return TERTANGKAP di variabel
console.log(appleJuice);
// "Juice with 5 apples and 0 oranges"
```

### Cara 2: Langsung Pakai Tanpa Variabel

```javascript
console.log(fruitProcessor(2, 4));
// "Juice with 2 apples and 4 oranges"
// Hasil return LANGSUNG di-log ke console
```

### Function Tanpa Return:

```javascript
function logger() {
  console.log("My name is Jonas");
  // TIDAK ADA return!
}

const result = logger();   // result = undefined
// Function tanpa return menghasilkan undefined
```

**Catatan penting**: `console.log()` itu sendiri **bukan return value** — dia cuma **print** ke console. `console.log()` tidak menghasilkan nilai yang bisa disimpan.

### Perbedaan:

| Aspek | Dengan Return | Tanpa Return |
|-------|--------------|--------------|
| Menghasilkan nilai? | Ya! | Tidak (`undefined`) |
| Bisa disimpan di variabel? | Ya! | Tidak berguna |
| Contoh | `fruitProcessor(5,0)` → string juice | `logger()` → undefined |

### Poin Penting:
- **`return`** = keyword yang bikin function **menghasilkan nilai**
- Tanpa return, function menghasilkan **`undefined`**
- Hasil return bisa **disimpan di variabel** atau **langsung dipakai**
- `console.log()` di dalam function **bukan return** — dia cuma print
- Return value = hasil function yang bisa dipakai di mana saja di program

> **Analogi Sederhana**: Bayangkan kamu pesan makan di restoran. **Return** itu seperti pelayan **membawakan makanan ke meja kamu**. Kalau tidak ada return, pelayan masak di dapur (console.log) tapi **tidak bawa makanan ke kamu** — kamu nggak dapet apa-apa (undefined). Dengan return, makanan sampai di meja dan kamu bisa makan (pakai hasilnya)!

![Gambar: Return dan Menangkap Hasil](./images/21-return-nilai.jpg)

---

## BAGIAN 5: DRY Principle dan Built-in Functions

### Apa yang terjadi?
Instruktur menutup dengan menjelaskan **prinsip DRY** (Don't Repeat Yourself) — kenapa function itu penting untuk menulis kode yang bersih. Lalu dia menunjukkan bahwa `console.log()` dan `Number()` sebenarnya juga function (built-in functions).

### Istilah Teknis:
- **DRY (Don't Repeat Yourself)** = Prinsip terpenting di programming: **jangan tulis kode yang sama berulang-ulang**. Function adalah cara utama untuk implementasi DRY.
- **Built-in Functions** = Function yang sudah **ada di JavaScript** — kamu tidak perlu bikin sendiri. Tinggal pakai!

### DRY Principle:

```javascript
// ❌ TIDAK DRY (buruk) — tulis ulang kode yang sama:
console.log("My name is Jonas");
console.log("My name is Jonas");
console.log("My name is Jonas");

// ✅ DRY (baik) — bikin function, pakai berulang:
function logger() {
  console.log("My name is Jonas");
}
logger();
logger();
logger();
```

### Built-in Functions:

```javascript
// console.log = built-in function untuk print ke console
console.log("hello");   // argument = "hello"

// Number = built-in function untuk konversi ke number
const num = Number("23");  // argument = "23", return = 23
// Number() sama seperti fruitProcessor() — terima input, return output!

// String = built-in function untuk konversi ke string
const str = String(23);  // argument = 23, return = "23"
```

### Kesamaan Custom Function dan Built-in:

| Aspek | Custom Function | Built-in Function |
|-------|----------------|-------------------|
| Contoh | `fruitProcessor(5, 0)` | `console.log("hi")`, `Number("23")` |
| Terima input? | Ya (arguments) | Ya (arguments) |
| Return value? | Ya | `Number()` → ya, `console.log()` → tidak |
| Cara panggil | `namaFunction()` | `namaFunction()` |
| Kamu bikin sendiri? | Ya | Tidak (sudah ada di JS) |

### Poin Penting:
- **DRY** = prinsip paling penting: **jangan ulangi diri sendiri**
- Function = **cara utama** implementasi DRY
- Tulis kode sekali di function → pakai **berulang kali**
- `console.log()` dan `Number()` = **built-in functions** (sudah ada di JavaScript)
- Cara pakai built-in functions **sama persis** seperti custom functions
- Function = **building block utama** semua aplikasi JavaScript

> **Analogi Sederhana**: Bayangkan kamu mau kirim surat ke 100 orang dengan pesan yang sama. **Tanpa DRY**: kamu tulis surat manual 100 kali ( capek! ). **Dengan DRY**: kamu bikin **template surat** (function), terus cukup ganti nama penerima (arguments) — 100 surat selesai dalam sekejap!

![Gambar: DRY dan Built-in Functions](./images/21-dry-builtin.jpg)

---

## BAGIAN 6: Ringkasan — Cheat Sheet Functions

### Cheat Sheet:

```
SINTAKS:
  function namaFunction(param1, param2) {
    // function body: kode yang dijalankan saat dipanggil
    return hasil;    // kembalikan nilai
  }

  // Memanggil:
  const hasil = namaFunction(arg1, arg2);

ISTILAH:
  Parameters  = tempat kosong di definisi function
  Arguments   = nilai asli saat panggil function
  Return      = nilai yang dikembalikan function
  Body        = kode di dalam { }
  Calling     = memanggil/menjalankan function (running = invoking = calling)
```

### Poin-Poin Penting dari Seluruh Transkrip:

1. **Function** = kode yang bisa **dipakai ulang** (reusable code block)
2. Function seperti **mesin**: terima input → proses → kasih output
3. **Parameters** = tempat kosong saat definisi, **Arguments** = nilai asli saat panggil
4. **Return** = keyword untuk mengembalikan nilai dari function
5. **Calling = Running = Invoking** — tiga istilah, satu arti (memanggil function)
6. Function **tidak jalan** kalau tidak dipanggil!
7. **DRY** = Don't Repeat Yourself — function adalah cara utamanya
8. `console.log()` dan `Number()` = contoh **built-in functions**
9. Function tanpa return menghasilkan **`undefined`**
10. Function = **building block utama** semua aplikasi JavaScript

> **Analogi Terakhir**: Bayangkan kamu bikin **restoran**. Function itu seperti **resep masakan** — kamu tulis resep sekali (function declaration), terus bisa masak berkali-kali (calling). Setiap kali masak, kamu bisa pakai **bahan berbeda** (arguments) dan dapet **hasil yang beda** (return value). Kalau nggak pernah masak (tidak memanggil function), resepnya cuma kertas — nggak berguna. Seluruh restoran (aplikasi) tersusun dari banyak resep (function) yang saling bekerja sama!

![Gambar: Ringkasan Functions](./images/21-ringkasan-functions.jpg)
