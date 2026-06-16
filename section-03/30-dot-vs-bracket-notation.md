# Dot vs Bracket Notation (Mengakses Data Object)

> Transkrip ini menjelaskan **dua cara** untuk mengambil dan mengubah data di dalam object: **dot notation** (`obj.property`) dan **bracket notation** (`obj['property']`). Kita belajar kapan pakai yang mana, bagaimana bracket bisa pakai expression, apa itu `undefined`, cara menambah property baru, dan sebuah challenge untuk membuat kalimat dinamis dari data object.

---

## BAGIAN 1: Dot Notation — Cara Termudah

### Apa yang terjadi?
Instruktur menunjukkan cara **paling mudah** mengambil data dari object: dot notation. Cukup tulis `namaObject.namaProperty`. Tanda titik (`.`) adalah **operator** yang "pergi" ke object dan mengambil property dengan nama yang ditulis.

### Istilah Teknis:
- **Dot notation** = Cara akses property dengan titik: `obj.property`. Bayangkan titik seperti **tangan yang meraih** — `jonas.lastName` = "tangan meraih lastName dari jonas".
- **Operator** = Simbol yang melakukan operasi. Titik (`.`) adalah operator yang **mengambil property** dari object. Prioritasnya **sangat tinggi**.

### Kode:

```javascript
const jonas = {
  firstName: 'Jonas',
  lastName: 'Schmedtmann',
  age: 46,
  job: 'teacher',
  friends: ['Michael', 'Peter', 'Steven']
};

// Dot Notation - cara termudah
console.log(jonas.lastName);  // Output: 'Schmedtmann'
//             ^^^^^  ^^^^^^^^
//           object  nama property (HARUS exact sama!)
```

### Poin Penting:
- Sintaks: `namaObject.namaProperty`
- Tanda titik = **operator** yang ambil property dari object
- Nama property harus **EXACT sama** dengan yang ditulis di object
- Cara yang **paling sering dipakai** sehari-hari
- Lebih **clean dan mudah dibaca**

> **Analogi Sederhana**: Bayangkan object itu **lemari**. Dot notation seperti **tangan meraih laci**: "Lemari.laciLastName" = buka lemari, ambil isi laci lastName. Simpel, langsung, tinggal sebut nama lacinya!

![Gambar: Dot Notation](./images/30-dot-notation.jpg)

---

## BAGIAN 2: Bracket Notation — Kurung Siku dengan String

### Apa yang terjadi?
Cara kedua adalah **bracket notation**. Mirip seperti akses array, tapi di dalam kurung siku kita tulis **string** berisi nama property. Hasilnya **sama** dengan dot notation, tapi bracket notation lebih **fleksibel**.

### Istilah Teknis:
- **Bracket notation** = Cara akses property dengan kurung siku: `obj['property']`. Bayangkan seperti **mencari di buku telepon** — kamu ketik nama di kotak pencarian, sistem cari yang cocok.
- **String property name** = Di dalam `[]`, harus tulis **string** (dengan tanda kutip) berisi nama property.

### Kode:

```javascript
// Bracket Notation - kurung siku dengan string
console.log(jonas['lastName']);  // Output: 'Schmedtmann'
//             ^^^^^  ^^^^^^^^^^^^
//           object  STRING nama property

// Hasilnya SAMA dengan dot notation!
console.log(jonas.lastName === jonas['lastName']);  // true
```

### Poin Penting:
- Sintaks: `namaObject['namaProperty']`
- Di dalam `[]` harus **string** dengan tanda kutip
- Hasilnya **sama** dengan dot notation
- **PERBEDAAN UTAMA**: di dalam `[]` bisa taruh **expression**, bukan cuma string literal
- Dot notation tidak bisa pakai expression — harus nama property exact

> **Analogi Sederhana**: Dot notation = langsung **sebut nama**: "Hei Budi!" Bracket notation = **cari lewat formulir**: ketik "Budi" di kolom pencarian, sistem cari yang cocok. Hasilnya sama, tapi bracket lebih fleksibel — kamu bisa **hitung dulu** nama yang dicari!

![Gambar: Bracket Notation](./images/30-bracket-notation.jpg)

---

## BAGIAN 3: Expression di Bracket — Computed Property Name

### Apa yang terjadi?
Ini adalah **keunggulan utama** bracket notation: di dalam `[]` bisa taruh **expression apa saja** yang menghasilkan string. Expression akan **dihitung dulu**, hasilnya dipakai sebagai nama property. Dot notation **tidak bisa** begini!

### Istilah Teknis:
- **Computed property name** = Nama property yang **dihitung** dari expression, bukan ditulis langsung. Bayangkan seperti **rumus**: kamu tidak sebut nama langsung, tapi pakai rumus yang menghasilkan nama.
- **Expression** = Sesuatu yang **menghasilkan nilai**. `'first' + 'Name'` adalah expression karena hasilnya string `'firstName'`.

### Kode:

```javascript
// firstName dan lastName punya kata "Name" yang sama
const nameKey = 'Name';

// Bracket: bisa pakai EXPRESSION!
console.log(jonas['first' + nameKey]);  // jonas['firstName'] = 'Jonas'
console.log(jonas['last' + nameKey]);   // jonas['lastName'] = 'Schmedtmann'

// JavaScript: 'first' + 'Name' = 'firstName' -> cari property firstName!

// Dot TIDAK BISA expression:
jonas.'first' + nameKey  // ERROR! Syntax error!
```

### Poin Penting:
- Di `[]` bisa taruh **expression apa saja** yang hasilkan string
- Expression **dihitung dulu** -> hasilnya jadi nama property yang dicari
- Contoh: `'first' + nameKey` = `'firstName'`
- Dot notation **TIDAK BISA** pakai expression — hanya nama property exact
- Ini berguna saat nama property **dinamis** (dari input, variabel, perhitungan)

> **Analogi Sederhana**: Bayangkan kamu di **perpustakaan**. Dot notation = langsung bilang "Buku Harry Potter" — kamu harus tahu judul lengkapnya. Bracket notation = bilang "Buku penulis yang namanya dimulai dengan J dan diakhiri Rowling" — sistem **hitung dulu** siapa penulisnya, baru cari bukunya. Lebih fleksibel!

![Gambar: Expression di Bracket](./images/30-expression-bracket.jpg)

---

## BAGIAN 4: Dot vs Bracket — Kapan Pakai Yang Mana?

### Apa yang terjadi?
Instruktur merangkum aturan praktis kapan pakai dot dan kapan pakai bracket. Aturannya **sederhana**: kalau nama property sudah tahu pasti -> dot. Kalau nama property harus dihitung/dari input -> bracket.

### Aturan Praktis:

| Skenario | Pakai | Kenapa |
|---|---|---|
| Nama property **sudah tahu pasti** | **Dot** `jonas.age` | Lebih clean, mudah dibaca |
| Nama property **dari variabel** | **Bracket** `jonas[variabel]` | Dot tidak bisa baca variabel |
| Nama property **dari input user** | **Bracket** `jonas[prompt()]` | Dot tidak bisa baca input |
| Nama property **dari expression** | **Bracket** `jonas['first'+key]` | Dot tidak bisa hitung |

### Kode:

```javascript
const nameKey = 'Name';

// DOT: nama property sudah tahu -> CLEAN
console.log(jonas.firstName);    // OK!
console.log(jonas.age);          // OK!
console.log(jonas.job);          // OK!

// BRACKET: nama property harus dihitung -> FLEKSIBEL
console.log(jonas['first' + nameKey]);   // OK! -> jonas['firstName']
console.log(jonas[nameKey]);             // OK! -> jonas['Name']

// DOT TIDAK BISA expression:
jonas.'first' + nameKey    // ERROR!
jonas.nameKey              // Mencari property "nameKey", BUKAN isi variabel!
```

### Poin Penting:
- **Default**: pakai **dot notation** — lebih clean dan mudah dibaca
- **Wajib bracket** kalau nama property harus **dihitung** atau dari **input/variabel**
- `jonas.nameKey` = mencari property literal "nameKey", **bukan** isi variabel `nameKey`
- `jonas[nameKey]` = membaca **isi variabel** `nameKey`, lalu cari property itu

> **Analogi Sederhana**: 
> - **Dot** = pesan menu langsung di restoran: "Nasi Goreng." Kamu tahu persis mau apa.
> - **Bracket** = pilih menu dari kalkulasi: "Menu nomor hariIni + spesial." Kamu tidak tahu pasti nama menunya, tapi sistem akan **hitung dulu**. Kalau tahu pasti nama menu -> pakai dot. Kalau harus hitung -> pakai bracket.

![Gambar: Dot vs Bracket](./images/30-dot-vs-bracket.jpg)

---

## BAGIAN 5: Undefined + Contoh dengan prompt()

### Apa yang terjadi?
Instruktur menunjukkan contoh **real-world**: user memilih property lewat `prompt()`. Kalau user ketik property yang **tidak ada** di object, hasilnya `undefined`. Ini penting untuk dipahami dan ditangani dengan if-else.

### Istilah Teknis:
- **undefined** = Nilai yang menandakan property **tidak ditemukan** di object. Bayangkan **pencarian kosong** — kamu cari "location" di KTP, tapi tidak ada kolom location. Hasilnya: undefined = "tidak ada".
- **prompt()** = Function bawaan JavaScript yang menampilkan **popup dengan input field**. User bisa ketik jawaban, function return string jawaban user. Bayangkan **petugas tanya-jawab** yang bertanya lalu mencatat jawabanmu.
- **Falsy value** = Nilai yang dianggap `false` di kondisi if. `undefined` adalah falsy! Jadi `if (undefined)` = tidak jalan.

### Kode:

```javascript
// User pilih property lewat prompt
const interestedIn = prompt(
  'Apa yang mau tahu tentang Jonas? firstName, lastName, age, job, friends'
);
// User ketik: 'job'

// DOT TIDAK BEKERJA - mencari property literal "interestedIn"
console.log(jonas.interestedIn);  // undefined! (tidak ada property "interestedIn")

// BRACKET BEKERJA - membaca ISI variabel interestedIn
console.log(jonas[interestedIn]);  // 'teacher' (interestedIn = 'job')

// Handle kalau property tidak ada:
if (jonas[interestedIn]) {
  console.log(jonas[interestedIn]);      // kalau ada: tampilkan nilainya
} else {
  console.log('Wrong request! Pilih: firstName, lastName, age, job, friends');
  // kalau tidak ada: tampilkan pesan error
}
```

### Poin Penting:
- Akses property yang **tidak ada** -> hasilnya **`undefined`**
- `jonas.interestedIn` = cari property literal "interestedIn" -> **tidak ada** -> `undefined`
- `jonas[interestedIn]` = baca **isi variabel** interestedIn -> "job" -> cari property "job" -> `'teacher'`
- `prompt()` return **string** -> cocok untuk bracket notation
- `undefined` adalah **falsy** -> bisa dipakai di if-else untuk handle error
- `if (undefined)` = false -> masuk ke else block

> **Analogi Sederhana**: Bayangkan kamu tanya **customer service**: "Mau tahu apa tentang Jonas?" Customer service buka file Jonas. Kalau kamu tanya "pekerjaan" -> ada jawabannya: "teacher." Kalau tanya "lokasi" -> CS bingung: "Maaf, tidak ada data lokasi." Itulah **undefined** — property tidak ditemukan. Lalu CS bilang: "Wrong request, pilih topik yang tersedia!" Itulah **else block**.

![Gambar: Undefined dan Prompt](./images/30-undefined-prompt.jpg)

---

## BAGIAN 6: Menambah Property Baru ke Object

### Apa yang terjadi?
Dot dan bracket notation tidak hanya untuk **mengambil** data — juga bisa untuk **menambah** property baru! Caranya sama: tulis `object.propertyBaru = nilai`. Kalau property belum ada, dia **ditambahkan**. Kalau sudah ada, nilainya **diubah**.

### Kode:

```javascript
const jonas = {
  firstName: 'Jonas',
  lastName: 'Schmedtmann',
  age: 46,
  job: 'teacher',
  friends: ['Michael', 'Peter', 'Steven']
};  // 5 properties

// Tambah property baru dengan DOT:
jonas.location = 'Portugal';
// sekarang jonas punya 6 properties (location baru!)

// Tambah property baru dengan BRACKET:
jonas['twitter'] = '@jonasschmedtman';
// sekarang jonas punya 7 properties (twitter baru!)

console.log(jonas);
/*
{
  firstName: 'Jonas',
  lastName: 'Schmedtmann',
  age: 46,
  job: 'teacher',
  friends: ['Michael', 'Peter', 'Steven'],
  location: 'Portugal',        // <-- BARU!
  twitter: '@jonasschmedtman'  // <-- BARU!
}
*/
```

### Poin Penting:
- Cara tambah: `object.propertyBaru = nilai`
- Sintaks **sama** dengan cara ambil data — tinggal tambah `= nilai`
- Kalau property **belum ada** -> DITAMBAHKAN ke object
- Kalau property **sudah ada** -> nilainya DIOVERWRITE (diubah)
- Dot dan bracket **sama-sama** bisa untuk tambah property
- Bracket cocok kalau nama property dari variabel/expression

> **Analogi Sederhana**: Bayangkan object itu **formulir**. Kalau kamu isi kolom yang **sudah ada** (misal: Nama) -> isinya **diupdate**. Kalau kamu isi kolom **baru** yang belum ada (misal: "Hobi: Makan") -> kolom baru **dibuat**. Dot dan bracket = cara kamu menulis di formulir!

![Gambar: Tambah Property Baru](./images/30-tambah-property.jpg)

---

## BAGIAN 7: Challenge — Kalimat Dinamis + Operator Precedence

### Apa yang terjadi?
Instruktur memberi **challenge**: buat kalimat "Jonas has 3 friends and his best friend is called Michael" **tanpa hard code** nilai apapun. Semua nilai harus diambil dari object secara dinamis. Ini melibatkan **chaining** (menggabungkan multiple dots) dan memahami **operator precedence**.

### Challenge:

```javascript
// Object Jonas:
const jonas = {
  firstName: 'Jonas',
  friends: ['Michael', 'Peter', 'Steven']
};

// BUAT KALIMAT INI TANPA HARD CODE:
// "Jonas has 3 friends and his best friend is called Michael"
```

### Solusi:

```javascript
console.log(
  jonas.firstName +                                     // 'Jonas'
  ' has ' +
  jonas.friends.length +                                // 3 (jumlah friends)
  ' friends, and his best friend is called ' +
  jonas.friends[0]                                      // 'Michael' (elemen pertama)
);
// Output: "Jonas has 3 friends, and his best friend is called Michael"
```

### Penjelasan Operator Precedence:

```
jonas.friends.length
      ^       ^
      |       |
   dijalankan | dijalankan kedua
   pertama    pada hasil dari pertama

Step 1: jonas.friends -> ['Michael', 'Peter', 'Steven'] (array)
Step 2: array.length -> 3 (jumlah elemen)

jonas.friends[0]
      ^       ^
      |       |
   pertama   kedua

Step 1: jonas.friends -> ['Michael', 'Peter', 'Steven'] (array)
Step 2: array[0] -> 'Michael' (elemen pertama)
```

### Istilah Teknis:
- **Operator precedence** = Aturan urutan operator dijalankan. Dot dan bracket notation punya **prioritas tinggi** dan dijalankan **kiri ke kanan**. Artinya: yang paling kiri dulu, lalu lanjut ke kanan.
- **Chaining** = Menggabungkan multiple dot/bracket: `obj.prop1.prop2`. Dijalankan **kiri ke kanan**: pertama `obj.prop1` dapat hasil, lalu dari hasil itu akses `.prop2`.
- **Member access** = Nama resmi dot notation di tabel MDN operator precedence.
- **Computed member access** = Nama resmi bracket notation di tabel MDN.

### Poin Penting:
- `jonas.friends.length` = **chaining** dua dots
- Dijalankan **kiri ke kanan**: `jonas.friends` dulu -> dapat array -> `.length` pada array itu
- `jonas.friends[0]` = juga kiri ke kanan: `jonas.friends` -> dapat array -> `[0]` ambil elemen pertama
- `.length` = property bawaan semua array untuk tahu **jumlah elemen**
- Dot dan bracket notation = **prioritas tinggi**, selalu kiri ke kanan
- Tidak perlu hafal tabel precedence — dengan waktu akan jadi **second nature**

> **Analogi Sederhana**: Bayangkan `jonas.friends.length` seperti **membuka boneka Rusia** (matryoshka):
> 1. Buka luar pertama: `jonas.friends` -> dapat **kotak** (array friends)
> 2. Buka di dalam kotak: `.length` -> dapat **isi** (angka 3)
>
> Selalu dari luar ke dalam (kiri ke kanan). Tidak ada sihir — ada aturan yang jelas!

![Gambar: Challenge + Operator Precedence](./images/30-challenge-precedence.jpg)

---

## RINGKASAN LENGKAP

### Yang Sudah Kita Pelajari:

1. **Dot notation**: `obj.property` — cara termudah, nama property harus exact
2. **Bracket notation**: `obj['property']` — kurung siku dengan string
3. **Bracket lebih fleksibel**: bisa pakai expression di dalam `[]`
4. **Expression dihitung dulu** -> hasilnya jadi nama property
5. **Dot TIDAK BISA** expression — hanya nama property exact
6. **Aturan**: nama pasti -> dot. Nama dihitung -> bracket
7. **undefined** = property tidak ditemukan di object
8. **prompt()** return string -> cocok untuk bracket notation
9. **Tambah property**: `obj.propBaru = nilai` — sama untuk dot dan bracket
10. **Chaining**: `obj.prop1.prop2` — dijalankan kiri ke kanan
11. **Operator precedence**: dot/bracket = prioritas tinggi, kiri ke kanan

### Tabel Ringkasan:

| Operasi | Dot | Bracket |
|---|---|---|
| **Ambil property** | `obj.prop` | `obj['prop']` |
| **Expression** | Tidak bisa | `obj[expr]` |
| **Tambah property** | `obj.newProp = val` | `obj['newProp'] = val` |
| **Property tidak ada** | `undefined` | `undefined` |
| **Clean?** | Lebih clean | Lebih fleksibel |

### Tips Praktis:

- **Default**: selalu pakai **dot notation** kecuali ada alasan pakai bracket
- Pakai **bracket** kalau: nama property dari variabel, input, atau perlu dihitung
- **Chaining**: baca dari kiri ke kanan — tiap dot/bracket ambil hasil dari sebelumnya
- `undefined` = sinyal property tidak ada — handle dengan if-else

### Analogi Final:

- **Dot notation** = langsung **sebut nama**: "Hei Budi!" — kamu tahu persis siapa yang dipanggil.
- **Bracket notation** = **cari lewat rumus**: ketik nama di mesin pencari, sistem hitung dulu, baru cari yang cocok. Lebih fleksibel tapi sedikit lebih panjang.

---

> **Selanjutnya**: Kita akan belajar **Object Methods** — function yang disimpan di dalam object sebagai property. Object tidak hanya menyimpan data, tapi juga **perilaku** (behavior)!
