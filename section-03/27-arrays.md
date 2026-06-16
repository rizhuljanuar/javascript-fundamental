# Arrays (Struktur Data Pertama)

> Transkrip ini memperkenalkan **Arrays** — struktur data pertama dan paling penting di JavaScript. Array adalah **wadah besar** untuk menyimpan banyak nilai dalam satu variabel. Kita belajar cara membuat array, mengakses elemennya, mengubah isinya, memahami kenapa array bisa dimutasi walau pakai `const`, dan menggunakan array dengan function.

---

## BAGIAN 1: Kenapa Kita Butuh Arrays?

### Apa yang terjadi?
Instruktur menunjukkan **masalah** tanpa array: untuk menyimpan 3 nama teman, kita harus membuat 3 variabel terpisah. Bayangkan kalau 100 teman — 100 variabel! Array adalah **solusi**: satu wadah untuk menyimpan semua nilai sekaligus.

### Istilah Teknis:
- **Data Structure** = Cara untuk menyimpan dan mengorganisir data. Bayangkan seperti **perabotan rumah** — ada lemari untuk baju, rak untuk buku, laci untuk peralatan. Data structure adalah "furniture" untuk data.
- **Array** = Wadah/kontainer besar yang bisa menyimpan banyak nilai sekaligus. Bayangkan seperti **buku catatan** — satu buku bisa catat banyak nama, tidak perlu satu kertas per nama.

### Kode:

```javascript
// CARA LAMA (tidak praktis):
const friend1 = 'Michael';
const friend2 = 'Steven';
const friend3 = 'Peter';
// Bayangkan 100 teman = 100 variabel!

// CARA BARU dengan Array (praktis!):
const friends = ['Michael', 'Steven', 'Peter'];
// Semua nama dalam SATU wadah!
```

### Poin Penting:
- Tanpa array: 1 nilai = 1 variabel. 100 nilai = 100 variabel. **Tidak praktis!**
- Dengan array: berapapun nilai, cukup **1 variabel** saja
- Array = salah satu dari **dua data structure terpenting** di JavaScript (yang satu lagi: Objects)
- Programming sebagian besar = **mengelola data**: terima data, simpan, proses, keluarkan
- Data structure = tempat data disimpan dan diorganisir

> **Analogi Sederhana**: Bayangkan kamu mau simpan nama teman-teman. **Tanpa array**: kamu tulis setiap nama di **kertas terpisah** — 3 teman = 3 kertas, 100 teman = 100 kertas. Berantakan! **Dengan array**: kamu tulis semua nama di **satu buku catatan**. Berapapun temannya, cukup 1 buku. Rapi dan praktis!

![Gambar: Kenapa Butuh Arrays](./images/27-kenapa-butuh-arrays.jpg)

---

## BAGIAN 2: Dua Cara Membuat Array

### Apa yang terjadi?
Instruktur menunjukkan **dua cara** untuk membuat array. Cara pertama (literal syntax `[]`) adalah yang paling sering dipakai. Cara kedua (`new Array()`) lebih jarang dipakai tapi juga valid.

### Istilah Teknis:
- **Literal Syntax** = Cara membuat array dengan kurung siku `[]`. Bayangkan seperti **menulis langsung** isi daftar di kertas: `[Michael, Steven, Peter]`. Ini cara yang "natural" dan paling sering dipakai.
- **Array Function** = Cara membuat array dengan `new Array()`. Bayangkan seperti **memesan kotak kosong dulu** lewat aplikasi, lalu mengisinya. Lebih ribet, jarang dipakai.
- **Comma placement** = Koma pemisah harus di **luar** tanda kutip string, bukan di dalam. Contoh: `'Michael',` (benar), bukan `'Michael,'` (salah).

### Kode:

```javascript
// Cara 1: Literal Syntax (PALING SERING DIPAKAI)
const friends = ['Michael', 'Steven', 'Peter'];
//            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
//            kurung siku = bikin array baru

// Cara 2: new Array (jarang dipakai)
const years = new Array(1991, 1984, 2008, 2020);
//           ^^^^^^^^^^
//           harus pakai keyword new

// Array bisa simpan tipe data apa saja:
const strings = ['Michael', 'Steven'];     // string
const numbers = [1991, 1984, 2008];        // number
const mixed = ['Jonas', 46, true];         // campuran
```

### Poin Penting:
- Cara 1 (`[]`) = **literal syntax**, cara yang paling sering dipakai
- Cara 2 (`new Array()`) = jarang dipakai, butuh keyword `new`
- Array bisa simpan **string, number, boolean**, atau tipe apa saja
- Koma harus di **luar** tanda kutip string: `'Michael',` bukan `'Michael,'`
- Tiap elemen dipisahkan koma

> **Analogi Sederhana**: Bayangkan membuat daftar belanja. **Cara 1 (literal)**: kamu langsung tulis daftar di kertas: `[beras, gula, minyak]`. Cepat dan praktis. **Cara 2 (new Array)**: kamu pesan "buku daftar kosong" dulu dari toko, baru isi satu-satu. Valid, tapi lebih ribet. Pakai cara 1 saja!

![Gambar: Dua Cara Membuat Array](./images/27-dua-cara-membuat-array.jpg)

---

## BAGIAN 3: Mengakses Elemen Array (Zero-Based Index)

### Apa yang terjadi?
Setelah tahu cara menyimpan elemen di array, kita perlu cara untuk **mengeluarkannya**. Instruktur menjelaskan bahwa array menggunakan **index** (nomor posisi) dan index **dimulai dari NOL**, bukan satu.

### Istilah Teknis:
- **Index** = Nomor posisi elemen di dalam array. Bayangkan **nomor laci** di lemari — laci pertama bukan nomor 1, tapi nomor **0**.
- **Zero-based** = Hitungan dimulai dari **nol**, bukan satu. Ini konsep yang **sangat penting** di programming dan sering bikin bingung pemula!
- **Square bracket syntax** = Cara mengakses elemen: `namaArray[index]`. Bayangkan seperti **membuka laci** — sebut nomor lacinya, isi keluar.

### Kode:

```javascript
const friends = ['Michael', 'Steven', 'Peter'];
//                 [0]        [1]       [2]
//                 ^^^        ^^^       ^^^
//              index 0    index 1   index 2

console.log(friends[0]);  // Output: 'Michael'
console.log(friends[1]);  // Output: 'Steven'
console.log(friends[2]);  // Output: 'Peter'
```

### Poin Penting:
- Array **zero-based**: elemen pertama = index **0**, bukan 1
- `friends[0]` = elemen pertama = Michael
- `friends[1]` = elemen kedua = Steven
- `friends[2]` = elemen ketiga = Peter
- Sintaks: `namaArray[nomorIndex]` — kurung siku dengan nomor index

> **Analogi Sederhana**: Bayangkan **rak buku perpustakaan**. Rak punya banyak laci, tapi laci pertama bernomor **NOL**, bukan satu. Jadi: Laci 0 = buku pertama, Laci 1 = buku kedua, Laci 2 = buku ketiga. Kalau mau ambil buku pertama, kamu bilang: `rakBuku[0]`. **Kenapa dari nol?** Karena di dunia programming, komputer suka hitung dari nol — itu "bahasa asli" mereka!

![Gambar: Mengakses Elemen Array](./images/27-mengakses-elemen-array.jpg)

---

## BAGIAN 4: .length Property + Dapatkan Elemen Terakhir

### Apa yang terjadi?
Instruktur menunjukkan cara tahu **berapa elemen** di array dengan `.length`, lalu menggunakan trik `length - 1` untuk mendapatkan **elemen terakhir** tanpa harus menghitung manual.

### Istilah Teknis:
- **Property** = Karakteristik/atribut yang melekat pada sesuatu. Bayangkan seperti **stiker info** di kotak sepatu: "isi: 3 pasang". `.length` adalah stiker yang bilang berapa elemen di array.
- **Expression** = Sesuatu yang **menghasilkan nilai**. `friends.length - 1` adalah expression karena hasilnya angka. Di dalam `[]`, JavaScript **mengharapkan expression**, bukan statement.

### Kode:

```javascript
const friends = ['Michael', 'Steven', 'Peter'];

// .length = jumlah elemen
console.log(friends.length);  // Output: 3
// length = 3 (hitung dari 1)
// index terakhir = 2 (hitung dari 0)

// Trik: ambil elemen TERAKHIR tanpa hitung manual
console.log(friends[friends.length - 1]);
// friends.length = 3
// 3 - 1 = 2
// friends[2] = 'Peter'

// [] bisa berisi expression apa saja yang hasilkan angka:
console.log(friends[2 - 1]);  // friends[1] = 'Steven'
```

### Poin Penting:
- `.length` = **jumlah elemen** di array (bukan index terakhir!)
- `.length` menghitung dari **1**, index menghitung dari **0**
- Contoh: array 3 elemen -> length = 3, index terakhir = 2
- **Trik elemen terakhir**: `array[array.length - 1]`
- Di dalam `[]` bisa taruh **expression apa saja** yang hasilkan angka
- Tidak bisa taruh **statement** di dalam `[]` — hanya expression

> **Analogi Sederhana**: Bayangkan **3 anak di kelas**. Kalau ditanya "berapa anak?" jawabnya **3** (itu `.length`). Tapi kalau ditanya "anak terakhir di posisi berapa?" jawabnya **2** (karena posisi dihitung dari 0: anak ke-0, ke-1, ke-2). Jadi anak terakhir selalu di posisi `jumlahAnak - 1`. **Kenapa trik ini berguna?** Karena kalau array punya 1000 elemen, kamu tidak perlu hitung manual!

![Gambar: .length dan Ambil Elemen Terakhir](./images/27-length-elemen-terakhir.jpg)

---

## BAGIAN 5: Mutasi Array (Ubah Elemen) + Misteri const

### Apa yang terjadi?
Ini adalah konsep **paling mengejutkan** di transkrip ini. Instruktur menunjukkan bahwa array yang dibuat dengan `const` **BISA diubah isinya** (elemen individual), padahal `const` seharusnya tidak bisa diubah! Tapi kita **tidak bisa mengganti seluruh array** dengan array baru.

### Istilah Teknis:
- **Mutate** = Mengubah isi dari sesuatu. Bayangkan seperti **mengganti isi kotak** — kotaknya tetap sama, tapi isinya diganti. `friends[2] = 'Jay'` = ganti isi laci nomor 2.
- **Immutable** = Tidak bisa diubah. Nilai **primitive** (string, number, boolean) adalah immutable. Array **bukan primitive**, jadi bisa diubah.
- **Primitive values** = string, number, boolean, null, undefined, symbol. Ini disimpan **langsung** di variabel.
- **Non-primitive (reference types)** = Array, Object, Function. Ini disimpan **berdasarkan referensi** — variabel hanya menyimpan "alamat" ke lokasi data di memory.

### Kode:

```javascript
const friends = ['Michael', 'Steven', 'Peter'];

// BISA: Ubah elemen individual
friends[2] = 'Jay';  // Ganti Peter jadi Jay!
console.log(friends);  // ['Michael', 'Steven', 'Jay']

// TIDAK BISA: Ganti seluruh array
friends = ['Bob', 'Alice'];  // ERROR!
// TypeError: Assignment to constant variable
```

### Poin Penting:
- Array dengan `const` **BISA** diubah elemennya (mutasi)
- Array dengan `const` **TIDAK BISA** diganti seluruhnya
- Kenapa? Karena `const` mengunci **variabel** (reference), bukan **isi** array
- Nilai **primitive** = immutable (tidak bisa diubah)
- Array = **non-primitive** = bisa di-mutasi
- Ini karena cara JavaScript menyimpan data di memory (akan dibahas detail di section mendatang)

> **Analogi Sederhana**: Bayangkan `const` itu seperti **kotak tersegel dengan lakban**. Kotaknya tidak bisa kamu ganti dengan kotak lain. Tapi **isi di dalam kotak** masih bisa kamu ubah! Jadi kamu bisa keluarkan Peter, masukkan Jay. Tapi kamu tidak bisa buang kotaknya dan ganti dengan kotak baru berisi Bob dan Alice. **Intinya: kotak terkunci, isinya tidak!**

![Gambar: Mutasi Array + const](./images/27-mutasi-array-const.jpg)

---

## BAGIAN 6: Array dengan Tipe Campuran + Nested Array

### Apa yang terjadi?
Instruktur menunjukkan bahwa array **bisa campur tipe data** — string, number, boolean, bahkan **array lain** di dalamnya! Dan setiap posisi array bisa berisi **expression** (bukan cuma nilai literal).

### Istilah Teknis:
- **Mixed types** = Array bisa berisi tipe data berbeda sekaligus. Bayangkan **kotak sepatu** yang bisa isi kaos, bola, buku, bahkan kotak kecil lain.
- **Expression in array** = Setiap posisi array bisa berisi expression yang menghasilkan nilai. Expression akan **dihitung dulu**, hasilnya disimpan. Bayangkan seperti **mesin hitung** — kamu masukkan rumus, dia keluarkan hasilnya.
- **Nested Array** = Array di dalam array. Bayangkan **laci dalam laci** — laci besar berisi laci kecil, yang juga berisi barang.

### Kode:

```javascript
const firstName = 'Jonas';
const friends = ['Michael', 'Steven', 'Peter'];

const jonas = [
  firstName,        // string dari variabel -> 'Jonas'
  'Schmedtmann',    // string literal
  2037 - 1991,      // expression -> 46 (dihitung dulu!)
  friends           // array lain di dalam array!
];

console.log(jonas);
// ['Jonas', 'Schmedtmann', 46, Array(3)]
console.log(jonas.length);  // 4
```

### Poin Penting:
- Array bisa **campur tipe data**: string, number, boolean, array lain
- Setiap posisi bisa berisi **expression** (variabel, operasi matematika, function call)
- Expression akan **dihitung dulu** sebelum disimpan di array
- Array bisa berisi **array lain** (nested array)
- `.length` menghitung jumlah elemen di array terluar (termasuk nested array sebagai 1 elemen)

> **Analogi Sederhana**: Bayangkan **kotak sepatu besar** (array). Di dalamnya kamu bisa taruh: kaos (string), bola (number), foto (boolean), dan **kotak kecil lain** (nested array). Isinya bisa beda-beda! Dan kalau kamu taruh **kalkulator** (expression) di kotak, dia akan menghitung dulu, lalu simpan hasilnya. Misal `2037 - 1991` jadi `46` di kotak.

![Gambar: Array Tipe Campuran + Nested](./images/27-tipe-campuran-nested.jpg)

---

## BAGIAN 7: TIDAK BISA Operasi Aritmatik dengan Array

### Apa yang terjadi?
Instruktur menunjukkan bahwa kita **tidak bisa** melakukan operasi aritmatik langsung dengan array. `calcAge(years)` atau `years + 10` tidak akan bekerja seperti yang diharapkan. Yang bisa adalah mengakses **elemen individual** lalu mengoperasikannya.

### Istilah Teknis:
- **NaN (Not a Number)** = Hasil operasi matematika yang **tidak valid**. Bayangkan seperti **kalkulator error** — kamu minta hitung "apel dikali jeruk", kalkulator bilang "bukan angka!".
- **Type coercion** = JavaScript otomatis mengubah tipe data. Dengan operator `+`, array diubah jadi **string** (semua elemen jadi teks disambung). Dengan `-`, `*`, `/` hasilnya **NaN**.

### Kode:

```javascript
const years = [1990, 1967, 2002, 2010, 2018];
const calcAge = function(birthYear) {
  return 2037 - birthYear;
};

// YANG TIDAK BISA:
calcAge(years);  // NaN! Function tidak tahu apa yang harus dilakukan
years + 10;      // "1990,1967,2002,2010,201810" (string aneh!)
years - 10;      // NaN
years * 2;       // NaN

// YANG BISA: Akses elemen individual
calcAge(years[0]);              // calcAge(1990) = 47
calcAge(years[1]);              // calcAge(1967) = 70
calcAge(years[years.length-1]); // elemen terakhir
```

### Poin Penting:
- Array **bukan angka** — tidak bisa langsung dioperasikan
- `years + 10` = operator `+` mengubah array jadi **string**, lalu sambung dengan "10"
- `years - 10` = **NaN** (tidak bisa kurangi string dengan angka)
- `calcAge(years)` = **NaN** (function tidak bisa proses array)
- Yang **bisa**: ambil elemen individual dengan index, lalu operasikan
- Setiap expression di dalam `[]` akan **dihitung dulu**

> **Analogi Sederhana**: Bayangkan array itu **kotak peralatan** berisi palu, obeng, gergaji. Kamu **tidak bisa mengalikan kotak itu dengan 2** — itu tidak masuk akal! Tapi kamu bisa **ambil satu alat** (elemen) lalu pakai. Sama dengan array: ambil satu elemen dengan `years[0]`, baru bisa dihitung!

![Gambar: Tidak Bisa Operasi Aritmatik Array](./images/27-tidak-bisa-operasi-array.jpg)

---

## BAGIAN 8: Exercise — calcAge dengan Array + Ringkasan

### Apa yang terjadi?
Instruktur mengerjakan exercise: hitung umur dari beberapa tahun lahir di array, lalu simpan hasilnya di **array baru**. Kuncinya: **function call** bisa ditaruh langsung sebagai elemen array karena function call adalah **expression** yang menghasilkan nilai.

### Kode:

```javascript
const years = [1990, 1967, 2002, 2010, 2018];

const calcAge = function(birthYear) {
  return 2037 - birthYear;
};

// Buat array baru berisi hasil calcAge
const ages = [
  calcAge(years[0]),              // calcAge(1990) = 47
  calcAge(years[1]),              // calcAge(1967) = 70
  calcAge(years[years.length - 1]) // elemen terakhir: calcAge(2018) = 19
];

console.log(ages);  // Output: [47, 70, 19]
```

### Poin Penting:
- **Function call** = expression yang menghasilkan nilai, jadi bisa ditaruh di array
- JavaScript akan **menjalankan function call dulu**, lalu simpan hasilnya di array
- Mulai dengan array -> akhiri dengan array = **praktik yang baik**
- Bisa pakai `years[years.length - 1]` di dalam function call untuk elemen terakhir
- Hasil: `[47, 70, 19]` — semua umur dalam array baru yang rapi

> **Analogi Sederhana**: Bayangkan kamu punya **kotak berisi umur** (array tahun lahir). Kamu ambil beberapa umur, bawa ke **mesin hitung** (calcAge function), mesin menghitung, lalu kamu taruh hasilnya di **kotak baru** (array ages). Jadi: kotak lama -> mesin -> kotak baru. Rapi dan terorganisir!

---

## RINGKASAN LENGKAP

![Gambar: Exercise + Ringkasan Arrays](./images/27-exercise-ringkasan.jpg)

### Yang Sudah Kita Pelajari Tentang Arrays:

1. **Array** = wadah untuk menyimpan banyak nilai dalam satu variabel
2. **Dua cara membuat**: literal `[]` (sering dipakai) atau `new Array()` (jarang)
3. **Index dimulai dari 0** — elemen pertama = index 0, bukan 1
4. **`.length`** = jumlah elemen. Elemen terakhir = `array[array.length - 1]`
5. **Array bisa di-mutasi** (ubah elemen) walau dibuat dengan `const`
6. **Tidak bisa ganti seluruh array** yang dibuat dengan `const`
7. **Array bisa campur tipe data**: string, number, boolean, array lain
8. **Setiap posisi bisa berisi expression** (termasuk function call!)
9. **Tidak bisa operasi aritmatik langsung** dengan array (hasilnya NaN atau string aneh)
10. **Ambil elemen individual** dengan `[]` baru bisa dioperasikan

### Tips Praktis:

- Selalu pakai **literal syntax** `[]` untuk membuat array
- Untuk elemen terakhir, pakai `array[array.length - 1]` — tidak perlu hitung manual
- Kalau mulai dengan array, **akhiri juga dengan array** (konsistensi)
- `const` tidak mencegah mutasi isi array — hanya mencegah penggantian seluruh array
- Array bisa berisi **apa saja**, termasuk function call dan array lain

### Analogi Final:

Array = **BUKU CATATAN**. Setiap halaman punya nomor (index), dimulai dari halaman 0. Kamu bisa tulis apa saja di tiap halaman (string, angka, gambar). Kamu bisa hapus dan tulis ulang halaman tertentu (mutasi). Tapi kamu tidak bisa ganti bukunya dengan buku baru kalau dibungkus plastik `const`!

---

> **Selanjutnya:** Di lecture berikutnya, kita akan belajar **array methods** — operasi yang bisa kita lakukan pada array seperti menambah, menghapus, dan mencari elemen. Arrays akan menjadi jauh lebih berguna!
