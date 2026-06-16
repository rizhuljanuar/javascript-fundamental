# Object Methods (Function di dalam Object)

> Transkrip ini memperkenalkan **Object Methods** — function yang disimpan sebagai property di dalam object. Karena function adalah **value**, ia bisa disimpan di object. Kita belajar cara membuat method, memanggilnya, menggunakan keyword **`this`** untuk mengakses property object dari dalam method, optimasi dengan menyimpan hasil perhitungan, dan sebuah challenge `getSummary`. Plus fakta menarik: **array juga adalah object**!

---

## BAGIAN 1: Method = Function di dalam Object

### Apa yang terjadi?
Instruktur menjelaskan konsep kunci: **function adalah value**. Karena function adalah value, kita bisa menyimpannya di dalam object sebagai property. Function yang menempel pada object disebut **method**. Object tidak hanya menyimpan data (string, number, array), tetapi juga **perilaku** (function/method).

### Istilah Teknis:
- **Method** = Function yang menempel pada object. Bayangkan object sebagai **manusia**: properties = ciri-ciri (nama, umur), method = **kemampuan/skill** (bicara, jalan, hitung umur).
- **Function as value** = Function bukan sekadar "perintah", tapi juga **nilai** yang bisa disimpan di variabel atau property. Bayangkan function sebagai **resep** — resep bisa ditulis di buku (variabel) atau ditempel di papan tulis (property object).

### Kode:

```javascript
const jonas = {
  firstName: 'Jonas',                    // STRING value
  birthYear: 1991,                       // NUMBER value
  hasDriversLicense: true,               // BOOLEAN value
  friends: ['Michael', 'Peter', 'Steven'], // ARRAY value
  calcAge: function(birthYear) {         // FUNCTION value = METHOD!
    return 2037 - birthYear;
  }
};
```

### Poin Penting:
- Function adalah **value** — bisa disimpan di property object
- **Method** = function yang menempel pada object
- Method = property yang isinya **function**
- Object bisa simpan **semua tipe**: string, number, boolean, array, **dan function**
- **WAJIB** pakai function expression, **TIDAK BISA** function declaration
- Object = data (properties) + perilaku (methods)

> **Analogi Sederhana**: Bayangkan object itu **manusia**. `firstName` = nama orang (data). `age` = umur (data). `calcAge` = **kemampuan menghitung** (method). Manusia punya ciri-ciri **dan** kemampuan. Object juga! Data = ciri-ciri. Method = kemampuan. Sebelumnya object cuma bisa simpan data. Sekarang bisa **"melakukan sesuatu"** dengan method!

![Gambar: Method = Function di dalam Object](./images/31-method-adalah-function.jpg)

---

## BAGIAN 2: Cara Membuat Method di Object

### Apa yang terjadi?
Instruktur menunjukkan **cara menulis** method di dalam object. Sama seperti property biasa: `key: value`. Tapi value-nya adalah **function expression**. Penting: **harus** function expression, **tidak bisa** function declaration!

### Istilah Teknis:
- **Function expression** = Cara menulis function sebagai nilai: `function(params) { ... }`. Tanpa nama function di depan. Bayangkan seperti **menulis resep tanpa judul** — resepnya ada, tapi tidak diberi nama khusus.
- **Function declaration** = Cara menulis function dengan nama: `function calcAge() { ... }`. Ini **TIDAK BISA** dipakai sebagai value di object property!

### Kode:

```javascript
const jonas = {
  birthYear: 1991,

  // CARA BENAR: function expression sebagai value
  calcAge: function(birthYear) {    // <-- function expression
    return 2037 - birthYear;
  }
};

// CARA SALAH: function declaration TIDAK BISA!
// calcAge: function calcAge(birthYear) { ... }  // ERROR!
```

### Perbandingan:

```javascript
// Sebelumnya: function expression di VARIABEL
const calcAge = function(birthYear) {
  return 2037 - birthYear;
};

// Sekarang: function expression di PROPERTY OBJECT
const jonas = {
  calcAge: function(birthYear) {     // sama, cuma beda tempat!
    return 2037 - birthYear;
  }
};
```

### Poin Penting:
- Bikin method: `key: function(params) { ... }`
- **WAJIB** function expression — bukan declaration
- Sintaks mirip function expression biasa, cuma beda: pakai `:` bukan `=`
- Key = nama method (contoh: `calcAge`)
- Value = function expression
- Jangan lupa **koma** antar property/method!

> **Analogi Sederhana**: Bayangkan kamu menulis **resep di buku resep keluarga**. Function expression biasa = resep di **kertas lepas** (variabel). Method = resep **ditempel di halaman buku** (property object). Isi resepnya **sama persis**, cuma beda **tempat simpannya**. Dan di buku resep, kamu pakai `:` (bukan `=`) karena itu **property**, bukan variabel.

![Gambar: Cara Bikin Method](./images/31-cara-bikin-method.jpg)

---

## BAGIAN 3: Memanggil Method — Dot dan Bracket

### Apa yang terjadi?
Method dipanggil **seperti property biasa**, lalu tambah kurung `()`. Kurung `()` artinya **jalankan function**-nya. Tanpa `()`, kita cuma mendapat **function value**-nya (tidak dijalankan). Bisa pakai dot notation atau bracket notation.

### Kode:

```javascript
const jonas = {
  birthYear: 1991,
  calcAge: function(birthYear) {
    return 2037 - birthYear;
  }
};

// DOT NOTATION - paling sering dipakai
console.log(jonas.calcAge(1991));  // Output: 46
//          ^^^^^  ^^^^^^^  ^^^^
//        object   method   argument
//
// Step 1: jonas.calcAge -> dapat function value
// Step 2: (1991) -> jalankan function dengan argument 1991

// BRACKET NOTATION - juga bisa
console.log(jonas['calcAge'](1991));  // Output: 46
//          ^^^^^  ^^^^^^^^^^  ^^^^
//        object   string nama   argument

// Tanpa kurung () = cuma dapat function value, TIDAK dijalankan:
console.log(jonas.calcAge);  // Output: ƒ (birthYear) { return 2037 - birthYear; }
```

### Poin Penting:
- Panggil method: `namaObject.namaMethod(argument)`
- **Kurung `()`** = jalankan function. **Tanpa `()`** = cuma dapat function value
- Dot dan bracket notation **sama-sama** bisa untuk panggil method
- **Operator precedence**: dot/bracket dulu (dapat function), lalu `()` (panggil function)
- Sama seperti akses property biasa — method **adalah** property

> **Analogi Sederhana**: Bayangkan method itu **tombol di remote TV**. `jonas.calcAge` = **pegang tombol** (dapat function value, tapi TV belum nyala). `jonas.calcAge(1991)` = **tekan tombol** (TV jalan, hasil keluar!). Tanpa kurung `()` = cuma pegang tombol. Dengan `()` = tekan tombol!

![Gambar: Memanggil Method](./images/31-memanggil-method.jpg)

---

## BAGIAN 4: Masalah DRY — Duplikasi birthYear

### Apa yang terjadi?
Instruktur menunjukkan **masalah**: `birthYear` sudah ada di object (`jonas.birthYear = 1991`), tapi kita **pass lagi** sebagai argument ke `calcAge(1991)`. Ini melanggar **DRY principle** (Don't Repeat Yourself) dan bisa menyebabkan **kesalahan ketik**.

### Istilah Teknis:
- **DRY (Don't Repeat Yourself)** = Prinsip: jangan tulis data yang sama di dua tempat. Bayangkan **menulis nomor telepon di dua buku** — kalau nomornya berubah, harus update **dua-duanya**. Ribet dan rawan salah!
- **Duplikasi data** = Data yang sama ditulis berkali-kali. Bayangkan **menulis alamat di setiap halaman** — kalau pindah rumah, harus ganti semua!

### Kode:

```javascript
const jonas = {
  birthYear: 1991,                    // <-- pertama di sini
  calcAge: function(birthYear) {      // <-- terima parameter birthYear
    return 2037 - birthYear;
  }
};

jonas.calcAge(1991);   // <-- KEDUA di sini! DUPLIKASI!

// BISA SALAH KETIK:
jonas.calcAge(1992);   // SALAH! beda tahun dari object!
```

### Poin Penting:
- `birthYear` ditulis **dua kali**: di property object DAN di argument pemanggilan
- **Rawan salah**: bisa ketik `1992` padahal object-nya `1991`
- **Melanggar DRY**: data yang sama tidak boleh ditulis berkali-kali
- Kalau `birthYear` berubah, harus update di **dua tempat**
- **Solusi**: pakai keyword **`this`** untuk akses `birthYear` langsung dari object

> **Analogi Sederhana**: Bayangkan kamu menulis **nomor KTP** di formulir A dan formulir B. Kalau kamu salah tulis di salah satu (misal: ketukar angka), data jadi **tidak konsisten**. DRY principle bilang: tulis **sekali saja** di satu tempat, lalu rujuk dari sana. Jangan duplikasi!

![Gambar: Masalah DRY](./images/31-masalah-dry.jpg)

---

## BAGIAN 5: `this` Keyword — Akses Property Object dari Dalam Method

### Apa yang terjadi?
Ini adalah konsep **terpenting** di transkrip ini. JavaScript memberi kita **special variable** bernama `this` di dalam setiap method. `this` **menunjuk ke object yang memanggil method** tersebut. Jadi `this.birthYear` = akses `birthYear` dari object pemanggil, **tanpa perlu pass argument**!

### Istilah Teknis:
- **`this` keyword** = Special variable yang otomatis ada di dalam setiap method. `this` = **object yang sedang memanggil method**. Bayangkan `this` seperti kata **"aku"** dalam bahasa sehari-hari — "aku" merujuk ke **orang yang bicara**. Di method, `this` merujuk ke **object yang memanggil method**.
- **Hard-code** = Menulis nama object secara langsung di dalam method (misal: `jonas.birthYear`). Ini **buruk** karena kalau nama object berubah, method **rusak**. Pakai `this` lebih aman: `this` selalu menunjuk ke pemanggil, peduli siapa namanya.

### Kode:

```javascript
const jonas = {
  birthYear: 1991,
  calcAge: function() {              // <-- TIDAK perlu parameter!
    // console.log(this);            // this = jonas (object pemanggil)
    return 2037 - this.birthYear;    // this.birthYear = jonas.birthYear = 1991
  }
};

jonas.calcAge();  // Output: 46
// ^^^^^
// jonas = pemanggil. Jadi this di dalam calcAge = jonas!
// this.birthYear = jonas.birthYear = 1991
// 2037 - 1991 = 46

// Buktinya: console.log(this) di dalam method = cetak seluruh object jonas!
```

### Kenapa Tidak Pakai `jonas.birthYear` Langsung?

```javascript
// BURUK: hard-code nama object
calcAge: function() {
  return 2037 - jonas.birthYear;    // kalau object diganti nama -> ERROR!
}

// BAIK: pakai this
calcAge: function() {
  return 2037 - this.birthYear;     // this selalu = pemanggil, peduli namanya!
}

// Kalau nama object diganti dari jonas ke jonas2:
// jonas2.calcAge() -> this = jonas2 -> tetap bekerja!
```

### Poin Penting:
- `this` = **object yang memanggil method**
- `jonas.calcAge()` -> yang memanggil = `jonas` -> `this = jonas`
- `this.birthYear` = akses `birthYear` dari object pemanggil
- **Tidak perlu** pass `birthYear` sebagai parameter lagi!
- **JANGAN** hard-code `jonas.birthYear` — pakai `this.birthYear`
- Kalau nama object berubah, `this` tetap bekerja (selalu menunjuk ke pemanggil)
- `this` bisa dipakai untuk **console.log** — akan cetak seluruh object pemanggil

> **Analogi Sederhana**: Bayangkan `this` seperti kata **"aku"**. Kalau **Jonas** bicara: "Aku lahir 1991" -> "aku" = Jonas. Kalau **Sarah** bicara: "Aku lahir 1995" -> "aku" = Sarah. Sama dengan `this`! Kalau `jonas.calcAge()` memanggil -> `this` = jonas. Kalau `sarah.calcAge()` memanggil -> `this` = sarah. `this` selalu merujuk ke **siapa yang bicara** (memanggil)!

![Gambar: this Keyword](./images/31-this-keyword.jpg)

---

## BAGIAN 6: Optimasi — Simpan Hasil ke Property Baru

### Apa yang terjadi?
Kalau `calcAge()` dipanggil **berkali-kali**, perhitungan diulang terus. Untuk komputasi berat, ini boros. Solusi: hitung **sekali**, simpan hasilnya di property baru `this.age`. Setelah itu, tinggal akses `jonas.age` tanpa hitung ulang!

### Kode:

```javascript
const jonas = {
  birthYear: 1991,

  calcAge: function() {
    this.age = 2037 - this.birthYear;  // BUAT property baru!
    return this.age;
  }
};

// Versi 1: hitung berkali-kali (BOROS)
jonas.calcAge();  // hitung...
jonas.calcAge();  // hitung lagi...
jonas.calcAge();  // hitung lagi...

// Versi 2: hitung sekali, simpan ke property (EFISIEN)
jonas.calcAge();   // hitung SEKALI, simpan ke jonas.age
console.log(jonas.age);  // langsung dapat 46, tanpa hitung ulang!
console.log(jonas.age);  // langsung dapat 46 lagi, tanpa hitung!
console.log(jonas.age);  // langsung dapat 46 lagi!
```

### Poin Penting:
- `this.age = ...` = **BUAT property baru** bernama `age` di object pemanggil
- Setelah `calcAge()` dipanggil sekali, `jonas.age` **tersimpan** di object
- Akses `jonas.age` berkali-kali = **gratis** (tidak hitung ulang)
- **Best practice**: hitung sekali, simpan hasil, ambil dari property
- `this.newProperty = nilai` = cara menambah property dari **dalam method**

> **Analogi Sederhana**: Bayangkan kamu **menghitung uang kembalian**. Versi boros: setiap kali ditanya "berapa kembalian?", kamu **hitung ulang** dari awal. Versi efisien: hitung **sekali**, tulis hasil di **kertas tempel** (`this.age`). Setelah itu, tinggal **baca kertas** — tidak perlu hitung lagi! `this.age = hasil` = tempel hasil di object, tinggal baca kapan saja!

![Gambar: Optimasi Simpan ke Property](./images/31-optimasi-simpan-property.jpg)

---

## BAGIAN 7: Challenge getSummary + Array Adalah Object

### Apa yang terjadi?
Instruktur memberi **challenge**: bikin method `getSummary` yang mengembalikan ringkasan data Jonas dalam bentuk kalimat. Lalu dia mengungkap **fakta penting**: array seperti `friends.push()` juga punya method, yang berarti **array juga adalah object** (special kind of object)!

### Challenge getSummary:

```javascript
const jonas = {
  firstName: 'Jonas',
  birthYear: 1991,
  job: 'teacher',
  hasDriversLicense: true,
  calcAge: function() {
    this.age = 2037 - this.birthYear;
    return this.age;
  },

  // CHALLENGE: bikin getSummary method
  getSummary: function() {
    return `${this.firstName} is a ${this.calcAge()}-year-old ${
      this.job
    }, and he has ${this.hasDriversLicense ? 'a' : 'no'} driver's license`;
  }
};

console.log(jonas.getSummary());
// Output: "Jonas is a 46-year-old teacher, and he has a driver's license"

// Kalau hasDriversLicense = false:
// Output: "Jonas is a 46-year-old teacher, and he has no driver's license"
```

### Fakta: Array Juga Adalah Object!

```javascript
const friends = ['Michael', 'Steven', 'Peter'];

friends.push('Jay');    // push = METHOD!
friends.pop();          // pop = METHOD!
friends.indexOf('Steven');  // indexOf = METHOD!

// Kenapa array bisa punya method?
// Karena ARRAY = SPECIAL KIND OF OBJECT!
// Object bisa punya method -> array juga bisa (karena array = object)
```

### Poin Penting:
- `getSummary` = method yang pakai **multiple properties** + **ternary operator**
- `this.calcAge()` di dalam method lain = **memanggil method dari method lain**
- Ternary operator: `this.hasDriversLicense ? 'a' : 'no'` = kalau true "a", kalau false "no"
- **Array juga adalah object** — special kind of object
- Itulah kenapa array punya method: `push`, `pop`, `shift`, `unshift`, `indexOf`, `includes`
- Object method yang kita buat = **custom method**. Array method = **built-in method**

> **Analogi Sederhana**: `getSummary` itu seperti **biodata singkat** orang. "Jonas, 46 tahun, guru, punya SIM." Semua data diambil dari object, dirangkai jadi kalimat. Lalu **array juga object**? Bayangkan array itu **object khusus yang dirancang untuk daftar**. Karena dia object, dia bisa punya **method bawaan** seperti push, pop. Sama seperti HP (object) punya tombol-tombol (method) — array juga punya tombolnya sendiri!

![Gambar: Challenge + Array adalah Object](./images/31-challenge-array-object.jpg)

---

## RINGKASAN LENGKAP

### Yang Sudang Kita Pelajari:

1. **Method** = function yang disimpan sebagai property di object
2. **Bikin method**: `key: function(params) { ... }` — harus function expression
3. **Panggil method**: `obj.method()` atau `obj['method']()`
4. **Kurung `()`** = jalankan function. Tanpa `()` = cuma dapat function value
5. **DRY principle**: jangan duplikasi data — tulis sekali, rujuk dari sana
6. **`this` keyword** = special variable = object yang **memanggil** method
7. **`this.property`** = akses property object dari dalam method
8. **JANGAN hard-code** nama object — pakai `this` agar fleksibel
9. **`this.newProp = nilai`** = buat property baru dari dalam method
10. **Optimasi**: hitung sekali, simpan ke property, ambil berkali-kali
11. **Array juga object** — itulah kenapa array punya method

### Tabel Ringkasan:

| Konsep | Sintaks | Contoh |
|---|---|---|
| **Bikin method** | `key: function() {}` | `calcAge: function() { ... }` |
| **Panggil method** | `obj.method()` | `jonas.calcAge()` |
| **this** | `this` | `jonas.calcAge()` -> `this = jonas` |
| **Akses property** | `this.prop` | `this.birthYear` |
| **Buat property baru** | `this.prop = nilai` | `this.age = 46` |
| **Method panggil method** | `this.method()` | `this.calcAge()` di getSummary |

### Analogi Final:

- **Object** = **manusia**. Properties = ciri-ciri (nama, umur). Methods = kemampuan (bicara, hitung).
- **`this`** = kata **"aku"**. Siapa yang bicara (memanggil), `this` = dia.
- **Method** = **skill manusia**. `calcAge` = kemampuan menghitung umur.
- **Array** = **object khusus untuk daftar**. Karena dia object, dia punya skill (method) bawaan: push, pop, shift, unshift.

### VS Code Shortcuts yang Disebut:

- `Ctrl+D` / `Cmd+D` = **Add next occurrence** — pilih teks yang sama berikutnya, bisa edit sekalian
- `Alt+Up/Down` / `Option+Up/Down` = **Move line up/down** — pindahkan baris kode

---

> **Selanjutnya:** Coding Challenge #3 — kamu akan membuat object dengan methods sendiri, termasuk menghitung BMI (Body Mass Index)! Semua konsep di atas akan diuji. Pastikan paham `this` keyword sebelum lanjut!
