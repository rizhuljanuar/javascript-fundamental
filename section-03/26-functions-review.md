# Functions Review (Tinjauan Lengkap tentang Function)

> Transkrip ini adalah **review menyeluruh** tentang semua yang sudah kita pelajari tentang **functions** di JavaScript. Kita akan menulis ulang function `yearsUntilRetirement`, memahami aliran data antar function, belajar bahwa `return` langsung menghentikan function, dan mereview 3 jenis function secara lengkap. Ini adalah **rangkuman terakhir** sebelum coding challenge pertama di section ini.

---

## BAGIAN 1: Mengubah Arrow Function ke Function Expression + Memanggil Function Lain

### Apa yang terjadi?
Instruktur memulai dengan mengambil kembali function `yearsUntilRetirement` yang sebelumnya ditulis sebagai arrow function. Kali ini, dia mengubahnya menjadi **function expression** biasa. Selain itu, dia **memisahkan** logika perhitungan umur ke function terpisah bernama `calcAge`. Jadi sekarang ada **dua function** yang saling bekerja sama.

### Istilah Teknis:
- **Function Expression** = Cara menulis function di mana function disimpan dalam variabel. Bayangkan seperti **menulis resep di secambah kertas, lalu menyimpan kertas itu di laci berlabel**. Nama laci-nya adalah nama variabel.
- **Memanggil Function lain** = Function B memanggil Function A di dalamnya. Bayangkan **manajer yang mendelegasikan tugas** ke stafnya — manajer tidak mengerjakan sendiri, dia menyuruh staf, lalu staf melaporkan hasilnya.

### Kode:

```javascript
// FUNCTION A: hitung umur
const calcAge = function(birthYear) {
  return 2037 - birthYear;
};

// FUNCTION B: hitung tahun sampai pensiun
// (memanggil FUNCTION A di dalamnya!)
const yearsUntilRetirement = function(birthYear, firstName) {
  const age = calcAge(birthYear);     // <-- PANGGIL FUNCTION A!
  const retirement = 65 - age;

  // if-else untuk cek apakah sudah pensiun
  if (retirement > 0) {
    console.log(`${firstName} masih ${retirement} tahun lagi`);
    return retirement;
  } else {
    console.log(`${firstName} sudah pensiun!`);
    return -1;
  }
};

console.log(yearsUntilRetirement(1991, 'Jonas'));  // Output: 19
```

### Poin Penting:
- Arrow function diubah menjadi function expression dengan mengganti `=>` menjadi `function` keyword
- Logika perhitungan umur dipisah ke function `calcAge` terpisah
- Function `yearsUntilRetirement` **memanggil** function `calcAge` di dalamnya
- Hasil dari `calcAge` dipakai untuk lanjut menghitung tahun pensiun
- Jika `retirement` **positif** (> 0), return nilai retirement. Jika **negatif**, return `-1`

> **Analogi Sederhana**: Bayangkan **manajer** (Function B) yang ingin tahu berapa tahun lagi karyawannya pensiun. Manajer tidak menghitung umur sendiri — dia **menelepon staf HRD** (Function A) untuk menghitung umurnya. Staf HRD menghitung: "2037 dikurang tahun lahir = sekian tahun". Hasilnya dilaporkan ke manajer. Manajer baru menghitung: "65 dikurang umur = sekian tahun sampai pensiun".

![Gambar: Review - Dua Function Bekerja Sama](./images/26-review-dua-function.jpg)

---

## BAGIAN 2: Nama Parameter yang Sama di Function Berbeda — TIDAK MASALAH!

### Apa yang terjadi?
Instruktur menjelaskan bahwa `birthYear` muncul sebagai parameter di **kedua function** (`calcAge` dan `yearsUntilRetirement`). Ini bisa membingungkan! Tapi ternyata **tidak masalah sama sekali** — mereka adalah variabel yang **berbeda** meskipun namanya sama.

### Istilah Teknis:
- **Parameter lokal** = Variabel yang hanya hidup **di dalam** satu function. Bayangkan seperti **nama orang di kota berbeda** — ada "Budi" di Jakarta dan "Budi" di Surabaya. Nama sama, tapi orang yang berbeda, rumah yang berbeda.
- **Scope** = "Rumah" atau wilayah di mana variabel hidup. Variabel di luar function (`global scope`) juga bisa punya nama `birthYear` dan tetap tidak ada hubungannya.

### Kode:

```javascript
const calcAge = function(birthYear) {
  // birthYear di sini = variabel LOKAL milik calcAge
  return 2037 - birthYear;
};

const yearsUntilRetirement = function(birthYear, firstName) {
  // birthYear di sini = variabel LOKAL milik yearsUntilRetirement
  // TIDAK ADA hubungannya dengan birthYear di calcAge!
  const age = calcAge(birthYear);
  // ...
};
```

### Poin Penting:
- `birthYear` di `calcAge` dan `birthYear` di `yearsUntilRetirement` adalah **dua variabel berbeda**
- Mereka hidup di **"rumah" (scope) yang berbeda** — tidak saling kenal, tidak saling ganggu
- Bisa saja ganti nama parameter di salah satu function (misalnya jadi `year`) — hasilnya tetap sama
- Bahkan kalau ada variabel `birthYear` di **luar** kedua function (global scope), tetap tidak ada hubungannya
- Parameter = seperti **local variable** yang hanya berlaku di dalam function itu sendiri

> **Analogi Sederhana**: Bayangkan ada **dua kelas di sekolah**. Di Kelas A ada siswa bernama "Budi". Di Kelas B juga ada siswa bernama "Budi". Meskipun namanya sama, mereka **dua orang yang berbeda** — mungkin beda wajah, beda tinggi, beda rumah. Kalau guru di Kelas A panggil "Budi", yang Kelas B tidak akan dengar. Begitu juga parameter di function — masing-masing function punya "Budi" sendiri yang terpisah!

![Gambar: Parameter Names Tidak Saling Terkait](./images/26-parameter-names-independent.jpg)

---

## BAGIAN 3: Aliran Data (Data Flow) Step by Step

### Apa yang terjadi?
Instruktur memanggil `yearsUntilRetirement(1991, 'Jonas')` dan menjelaskan **bagaimana data mengalir** dari satu function ke function lain. Ini penting untuk benar-benar memahami cara kerja function yang memanggil function lain.

### Step-by-Step dengan Contoh `yearsUntilRetirement(1991, 'Jonas')`:

**LANGKAH 1:** Panggil `yearsUntilRetirement` dengan argument `1991` dan `'Jonas'`
```
yearsUntilRetirement(1991, 'Jonas')
// birthYear = 1991, firstName = 'Jonas'
```

**LANGKAH 2:** Function B memanggil `calcAge(1991)`
```
const age = calcAge(birthYear);
// kirim nilai 1991 ke calcAge
```

**LANGKAH 3:** Function A (`calcAge`) menerima `1991` dan menghitung
```
// di calcAge: birthYear = 1991
// 2037 - 1991 = 46
// return 46
```

**LANGKAH 4:** Hasil `46` dikembalikan ke Function B
```
age = 46  // nilai return dari calcAge
```

**LANGKAH 5:** Function B melanjutkan perhitungan
```
retirement = 65 - 46 = 19
// 19 > 0? YA -> return 19
```

**OUTPUT:** `19` ditampilkan di console.

### Poin Penting:
- Data mengalir: **argument -> parameter -> function A -> return -> function B -> return akhir**
- Nilai `1991` dikirim dari Function B ke Function A sebagai argument
- Hasil dari Function A (`46`) dikirim kembali ke Function B
- Function B menggunakan hasil itu untuk lanjut menghitung
- Meskipun namanya `birthYear` di kedua function, nilai yang dikirim bisa saja berbeda

> **Analogi Sederhana**: Bayangkan kamu mau pesan kue di **toko kue** (Function B). Kamu kasih bahan: "1991 gram tepung" dan "rasa Jonas". Toko kue tidak membuat tepung sendiri — mereka **telepon pabrik tepung** (Function A): "tolong ukur 1991 gram tepung!". Pabrik mengukur, hitung: "ini setara dengan 46 cup tepung". Hasil 46 cup dilaporkan ke toko kue. Toko kue pakai 46 cup itu untuk bikin kue. Kue jadi: "19 slice kue Jonas".

![Gambar: Aliran Data Step by Step](./images/26-data-flow-step-by-step.jpg)

---

## BAGIAN 4: Return LANGSUNG Keluar dari Function!

### Apa yang terjadi?
Ini adalah **konsep baru terpenting** di transkrip ini. Instruktur menunjukkan bahwa `return` tidak hanya mengeluarkan nilai — `return` juga **langsung menghentikan** function. Kode apa pun yang ditulis **setelah** `return` **tidak akan pernah dijalankan**!

### Istilah Teknis:
- **Return exits the function** = Begitu `return` dijalankan, function segera berhenti. Bayangkan seperti **keluar dari pintu** — begitu kamu keluar, kamu tidak akan melakukan apa pun yang masih di dalam ruangan.
- **Dead code** = Kode yang ditulis setelah `return` dan tidak akan pernah dieksekusi. Bayangkan **instruksi yang ditinggal di meja** setelah kamu keluar ruangan — tidak ada yang membacanya!

### Contoh SALAH (kode setelah return tidak jalan):

```javascript
if (retirement > 0) {
  return retirement;
  console.log(`${firstName} masih ${retirement} tahun`);  // TIDAK JALAN!
} else {
  return -1;
  console.log(`${firstName} sudah pensiun`);  // TIDAK JALAN!
}
```

### Contoh BENAR (console.log SEBELUM return):

```javascript
if (retirement > 0) {
  console.log(`${firstName} masih ${retirement} tahun`);  // JALAN!
  return retirement;
} else {
  console.log(`${firstName} sudah pensiun`);              // JALAN!
  return -1;
}
```

### Poin Penting:
- `return` = **mengeluarkan nilai** + **langsung keluar** dari function
- Kode setelah `return` **tidak akan pernah dijalankan** (dead code)
- Kalau mau `console.log` jalan, harus ditaruh **sebelum** `return`
- Di VS Code, bisa pakai shortcut `Alt + Up/Down` (atau `Option + Up/Down` di Mac) untuk **memindahkan baris** ke atas/bawah
- Shortcut `Ctrl + D` (atau `Cmd + D` di Mac) untuk **memilih semua teks yang sama** sekaligus

> **Analogi Sederhana**: Bayangkan kamu di sebuah **ruangan** (function). `return` itu seperti **pintu keluar**. Begitu kamu capai pintu keluar (return), kamu **langsung keluar** dan pulang. Apa pun yang masih tertinggal di dalam ruangan (kode setelah return) — entah itu TV yang belum dimatikan, AC yang belum dipadam — **tidak akan kamu sentuh lagi** karena kamu sudah di luar!

![Gambar: Return Langsung Keluar dari Function](./images/26-return-exits-function.jpg)

---

## BAGIAN 5: If-Else untuk Kasus Sudah Pensiun (Return -1)

### Apa yang terjadi?
Instruktur menunjukkan contoh lain: `yearsUntilRetirement(1970, 'Mike')`. Mike berusia 67 tahun (sudah melewati 65), jadi `retirement` hasilnya **negatif** (-2). Karena `retirement < 0`, function mengembalikan `-1` sebagai penanda bahwa Mike **sudah pensiun**.

### Istilah Teknis:
- **Return number, bukan string** = Kalau function menerima input berupa **angka** (birthYear), maka sebaiknya output juga **angka**. Ini disebut **konsistensi** — bayangkan seperti **mata uang**: kalau kamu masuk rupiah, keluar juga rupiah, bukan tiba-tiba keluar dalam bentuk "kata-kata".
- **-1 sebagai penanda** = Di dunia programming, `-1` adalah **angka standar** untuk menandai "tidak valid" atau "kasus khusus". Bayangkan seperti **stempel "TIDAK ADA"** di administrasi.

### Kode:

```javascript
const yearsUntilRetirement = function(birthYear, firstName) {
  const age = calcAge(birthYear);
  const retirement = 65 - age;

  if (retirement > 0) {
    console.log(`${firstName} masih ${retirement} tahun lagi`);
    return retirement;   // belum pensiun -> return angka positif
  } else {
    console.log(`${firstName} sudah pensiun!`);
    return -1;           // sudah pensiun -> return -1 (penanda)
  }
};

// KASUS 1: Jonas lahir 1991
console.log(yearsUntilRetirement(1991, 'Jonas'));
// age = 46, retirement = 19
// 19 > 0? YA -> return 19
// Output: 19

// KASUS 2: Mike lahir 1970
console.log(yearsUntilRetirement(1970, 'Mike'));
// age = 67, retirement = -2
// -2 > 0? TIDAK -> else -> return -1
// Output: -1
```

### Poin Penting:
- `if-else` untuk **mengambil keputusan**: return angka positif jika belum pensiun, `-1` jika sudah pensiun
- `-1` = penanda standar di programming untuk "tidak valid" atau "kasus khusus"
- Konsistensi: **input angka -> output angka** (jangan return string)
- Bisa juga pakai `null` atau nilai lain, tapi `-1` cukup umum dipakai
- Instruktur juga menyebut angka yang lebih jelas seperti `NaN` (Not a Number), tapi memutuskan tetap pakai `-1`

> **Analogi Sederhana**: Bayangkan kamu di **bank** untuk cek tabungan. Kalau tabungan kamu **cukup** (positif), kasir kasih tahu jumlahnya: "Anda punya Rp 19 juta". Tapi kalau tabungan kamu **minus/habis** (negatif), kasir kasih stempel **"-1, tabungan habis"**. Kasir tidak mengatakan "Anda punya Rp -2 juta" karena membingungkan. Pakai `-1` lebih jelas: **"ini kasus khusus, tidak ada uang"**.

![Gambar: If-Else untuk Kasus Negatif](./images/26-if-else-negative.jpg)

---

## BAGIAN 6: Review 3 Jenis Function

### Apa yang terjadi?
Instruktur melakukan review menyeluruh tentang **3 jenis function** yang sudah dipelajari. Semua 3 cara ini bisa melakukan hal yang sama: **menerima input, memproses data, dan mengeluarkan output**. Yang berbeda hanya cara penulisannya.

### Tiga Jenis Function:

#### 1. Function Declaration
```javascript
function calcAge(birthYear) {
  return 2037 - birthYear;
}
```
- **Keistimewaan:** Bisa dipakai **sebelum** didefinisikan dalam kode (hoisting)
- Punya **nama function sendiri** di awal

#### 2. Function Expression
```javascript
const calcAge = function(birthYear) {
  return 2037 - birthYear;
};
```
- Function value **disimpan dalam variabel**
- Tidak bisa hoisting

#### 3. Arrow Function
```javascript
const calcAge = birthYear => 2037 - birthYear;
```
- Bentuk **paling singkat** — tanpa `function` keyword, tanpa `{}`, tanpa `return` (untuk 1 baris)
- Sebenarnya adalah function expression bentuk khusus
- Tidak punya `this` keyword (akan dibahas di lecture mendatang)

### Poin Penting:
- Ketiganya **cara berbeda untuk hal yang sama**: input -> proses -> output
- Function Declaration = **hoisting** (bisa dipanggil sebelum didefinisikan)
- Function Expression = nilai function disimpan di variabel
- Arrow Function = singkat, untuk function 1 baris, tanpa `return` eksplisit
- Pilih yang mana? Tergantung kebutuhan dan gaya kamu

> **Analogi Sederhana**: Bayangkan **3 cara memesan makanan**:
> 1. **Function Declaration** = Pesan langsung di kasir restoran: "Saya mau nasi goreng!" — bisa pesan kapan saja, bahkan sebelum melihat menu (hoisting).
> 2. **Function Expression** = Pesan lewat aplikasi, simpan di keranjang: "Simpan pesanan nasi goreng di keranjang bernama `makanSiang`".
> 3. **Arrow Function** = Pesan lewat SMS singkat: cukup ketik "nasgor" dan langsung diproses — singkat, cepat, tanpa basa-basi!

![Gambar: Review 3 Jenis Function](./images/26-review-3-jenis-function.jpg)

---

## BAGIAN 7: Anatomi Function (Detail Lengkap)

### Apa yang terjadi?
Instruktur menyoroti **setiap bagian** dari function — dari keyword, nama, parameter, body, return, hingga cara memanggil function dengan argument. Ini adalah review struktur function secara **sangat detail** untuk memastikan tidak ada konsep yang terlewat.

### Anatomi Function:

```
function calcAge(birthYear) {
|       |       |
|       |       └── PARAMETER (placeholder / input)
|       └────────── NAMA function (untuk dipanggil)
└────────────────── KEYWORD function

  console.log(birthYear);     <-- FUNCTION BODY (kode yang memproses data)
  return 2037 - birthYear;    <-- RETURN (output nilai + EXIT function)
}

const age = calcAge(1991);
|         |       |
|         |       └── ARGUMENT (nilai asli yang dikirim)
|         └────────── NAMA + () = PANGGIL function
└────────────────── VARIABEL (simpan hasil return)

// age = 46  (nilai return dari function)
```

### Istilah Teknis:
- **Parameter** = Placeholder / tempat kosong untuk menerima input. Bayangkan seperti **formulir kosong** dengan label "Nama:" — belum diisi apa-apa.
- **Argument** = Nilai asli yang **mengisi** placeholder. Bayangkan seperti **menulis "Budi"** di formulir tadi.
- **Function body** = Kode di dalam `{}` yang memproses data. Bayangkan **dapur** di mana masakan diproses.
- **Return statement** = Output nilai dan langsung keluar. Bayangkan **menghidangkan masakan ke meja** dan dapur segera ditutup.
- **Calling/Invoking/Executing** = Memanggil function dengan `()`. Bayangkan **menyalakan mesin** — tanpa `()`, function cuma "mesin mati" yang masih nilai/value.

### Poin Penting:
- **Parameter** = placeholder (seperti local variable) di dalam function
- **Argument** = nilai asli yang **mengisi** parameter saat function dipanggil
- **Function body** = kode di dalam `{}` yang memproses data
- **return** = output nilai + **langsung keluar** dari function
- **console.log** = hanya **PRINT** ke layar, **bukan** return! Tidak bisa disimpan di variabel
- Memanggil function: `namaFunction()` — **dengan kurung**
- Tanpa `()`: function cuma **value**, tidak dijalankan
- `calcAge(1991)` akan menghasilkan nilai `46`, dan nilai itu disimpan di variabel `age`

> **Analogi Sederhana**: Bayangkan function seperti **mesin pembuat kopi**:
> - **Parameter** = slot kosong untuk gelas (placeholder)
> - **Argument** = gelas asli yang kamu masukkan (1991 = ukuran gelas)
> - **Function body** = mesin di dalam yang menggiling, menyeduh, menuang
> - **return** = kopi jadi keluar dari mesin + mesin berhenti
> - **console.log** = layar kecil di mesin yang cuma **tampilkan teks** "Kopi sedang dibuat..." — tapi bukan kopinya sendiri!

![Gambar: Anatomi Function Detail](./images/26-anatomi-function-detail.jpg)

---

## BAGIAN 8: console.log vs return — JANGAN TUKAR!

### Apa yang terjadi?
Instruktur menekankan perbedaan antara `console.log` dan `return`. Ini adalah **sumber kebingungan tersering** untuk pemula:
- `console.log` = cuma **menampilkan** ke layar browser console. Tidak mengeluarkan nilai dari function.
- `return` = **mengeluarkan** nilai dari function dan bisa disimpan di variabel.

### Perbandingan:

| Aspek | `console.log()` | `return` |
|---|---|---|
| **Tujuan** | PRINT pesan ke developer console | OUTPUT nilai dari function |
| **Return value** | `undefined` (tidak ada nilai) | Nilai yang direturn |
| **Bisa disimpan?** | TIDAK! `const x = console.log(...)` = `undefined` | BISA! `const x = calcAge(1991)` = `46` |
| **Keluar dari function?** | TIDAK | YA (langsung exit) |
| **Analogi** | Teriak ke layar | Kasih bungkusan ke seseorang |

### Kode:

```javascript
const calcAge = function(birthYear) {
  console.log(birthYear);   // PRINT ke layar (return value: undefined)
  return 2037 - birthYear;  // OUTPUT nilai + exit function
};

const age = calcAge(1991);
// console: 1991 (dari console.log)
// age = 46 (dari return)
```

### Poin Penting:
- `console.log` = **fungsi juga**, tapi fungsinya cuma **PRINT** ke developer console
- `console.log` **bukan return** — tidak mengeluarkan nilai dari function
- Kita pakai `console.log` untuk **melihat hasil eksperimen** di browser
- `return` = cara **sebenarnya** untuk mengeluarkan nilai dari function
- `console.log` di dalam `calcAge` adalah **function call lain** — `console.log` sendiri adalah function

> **Analogi Sederhana**: Bayangkan kamu di **rapat**:
> - `console.log` = kamu **berteriak** "Saya punya ide 46!" ke ruangan. Semua orang mendengar, tapi **tidak ada yang mencatat**. Begitu rapat selesai, ide itu hilang (undefined).
> - `return` = kamu **menulis** "46" di kertas dan **menyerahkan** ke ketua rapat. Ketua menyimpannya. Nilai 46 **tersimpan** dan bisa dipakai lagi nanti (return value)!

---

## RINGKASAN LENGKAP

![Gambar: Ringkasan Lengkap Functions](./images/26-ringkasan-lengkap.jpg)

### Yang Sudah Kita Pelajari Tentang Functions:

1. **Function** = kode reusable (mesin: input -> proses -> output)
2. **3 cara menulis**: Declaration, Expression, Arrow
3. **Function Declaration** = hoisting (bisa dipakai sebelum didefinisikan)
4. **Function Expression & Arrow** = tidak bisa hoisting
5. **Arrow Function** = singkat, untuk function 1 baris
6. **Function bisa memanggil function lain** di dalamnya
7. **Parameter** = variabel lokal (nama sama di function berbeda = tetap beda variabel)
8. **return** = output nilai + **LANGSUNG EXIT** function
9. **Kode setelah return** = TIDAK AKAN dijalankan!
10. **console.log** = PRINT saja, BUKAN return

### Tips Praktis:

- Input angka? Output juga **angka** (konsistensi!)
- Pisahkan logika ke function terpisah = **DRY principle** (Don't Repeat Yourself)
- `-1` = penanda standar untuk nilai tidak valid
- VS Code shortcut: `Alt+Up/Down` = pindah baris, `Ctrl+D` = pilih teks yang sama

### Analogi Final:

Function = **RESEP MASAKAN**. Kamu kasih bahan (argument), resep memprosesnya (body), lalu kasih hasil masakan (return). Begitu masakan jadi (return), dapur ditutup (function exit)!

---

> **Selanjutnya:** Coding challenge pertama di section ini — menulis function sendiri untuk pertama kalinya. Semua konsep di atas akan dipakai. Pastikan paham semuanya sebelum lanjut!
