# Objects (Struktur Data Kedua)

> Transkrip ini memperkenalkan **Objects** — struktur data kedua dan **paling fundamental** di JavaScript. Object menyelesaikan masalah array: di array, elemen tidak punya nama (hanya nomor index). Object memberi **nama (key)** ke setiap nilai, sehingga data lebih terstruktur dan mudah dipahami. Kita belajar tentang key-value pairs, property, object literal syntax, dan perbedaan utama antara array dan object.

---

## BAGIAN 1: Masalah Array — Tidak Bisa Memberi Nama

### Apa yang terjadi?
Instruktur mengulang contoh array `jonas` dari lecture sebelumnya. Array menyimpan data Jonas: nama depan, nama belakang, umur, pekerjaan, dan teman-teman. Tapi ada **masalah besar**: elemen array **tidak punya nama field**. Kita hanya bisa akses dengan nomor index (`jonas[0]`, `jonas[1]`), dan tidak ada cara untuk tahu bahwa index 0 = "firstName" atau index 2 = "age".

### Istilah Teknis:
- **Index-based access** = Cara akses elemen hanya dengan nomor urut. Bayangkan **mencari buku di rak tanpa label** — kamu cuma tahu "buku nomor 0, nomor 1" tapi tidak tahu judulnya.
- **Unlabeled data** = Data tanpa nama/label. Bayangkan **formulir kosong** tanpa keterangan — ada angka "46" tapi tidak tahu itu umur, berat, atau tinggi.

### Kode:

```javascript
// Array - elemen TANPA nama field
const jonas = [
  'Jonas',                              // index 0 - tapi apa ini?
  'Schmedtmann',                        // index 1 - nama depan? belakang?
  2037 - 1991,                          // index 2 - umur? tahun?
  'teacher',                            // index 3 - pekerjaan?
  ['Michael', 'Peter', 'Steven']        // index 4 - siapa?
];

// Hanya bisa akses dengan NOMOR index:
console.log(jonas[0]);  // 'Jonas' - tapi TIDAK tahu ini firstName!
console.log(jonas[2]);  // 46 - tapi TIDAK tahu ini age!
```

### Poin Penting:
- Array **tidak bisa** memberi nama ke setiap elemen
- Hanya bisa akses dengan **nomor index** (`arr[0]`, `arr[1]`, dst.)
- `jonas[0]` = Jonas, tapi kita **tidak tahu** itu adalah "firstName"
- `jonas[2]` = 46, tapi kita **tidak tahu** itu adalah "age"
- Kode bisa ditulis dalam **multiple lines** (beberapa baris) — asal koma tidak lupa
- Ini masalah yang akan diselesaikan oleh **Objects**

> **Analogi Sederhana**: Bayangkan kamu lihat **formulir kosong** di meja. Ada tulisan: "Jonas", "Schmedtmann", "46", "teacher". Tanpa label, kamu **tidak tahu** mana yang nama depan, mana umur, mana pekerjaan. Mungkin "46" itu umur, tapi bisa juga nomor rumah! **Array seperti formulir tanpa label** — ada data tapi tidak ada penjelasan.

![Gambar: Masalah Array Tanpa Nama](./images/29-masalah-array-tanpa-nama.jpg)

---

## BAGIAN 2: Solusi — Object dengan Key-Value Pairs

### Apa yang terjadi?
Instruktur memperkenalkan **Object** sebagai solusi. Object menggunakan **kurung kurawal `{}`** (bukan `[]` seperti array). Di dalam object, setiap nilai diberi **nama (key)**. Jadi setiap data adalah pasangan **KEY: VALUE** — key adalah nama field, value adalah isi datanya.

### Istilah Teknis:
- **Key** = Nama field/label untuk sebuah nilai. Bayangkan **label di formulir**: "Nama:", "Umur:", "Pekerjaan:". Key = nama kolom di formulir.
- **Value** = Isi data dari sebuah key. Bayangkan **jawaban di formulir**: "Jonas", "46", "teacher". Value = isi kolom.
- **Key-Value Pair** = Pasangan key dan value. `firstName: 'Jonas'` = satu pasangan. Key = `firstName`, Value = `'Jonas'`.
- **Property** = Satu pasang key-value di dalam object. Object Jonas punya **5 properties**: firstName, lastName, age, job, friends.

### Kode:

```javascript
// Object - setiap nilai PUNYA NAMA (key)!
const jonas = {
  firstName: 'Jonas',                      // KEY: firstName, VALUE: 'Jonas'
  lastName: 'Schmedtmann',                 // KEY: lastName, VALUE: 'Schmedtmann'
  age: 2037 - 1991,                        // KEY: age, VALUE: 46 (expression!)
  job: 'teacher',                          // KEY: job, VALUE: 'teacher'
  friends: ['Michael', 'Peter', 'Steven']  // KEY: friends, VALUE: array
};
```

### Poin Penting:
- Object dibuat dengan **kurung kurawal `{}`** (bukan `[]`)
- Setiap nilai punya **nama field (key)**
- Format: `key: value` — dipisah titik dua
- Antar pasangan dipisah **koma** — jangan lupa!
- Value bisa berupa: string, number, expression, array, bahkan **object lain**
- `2037 - 1991` dihitung dulu jadi `46`, lalu disimpan sebagai value `age`
- Object Jonas punya **5 properties** (5 pasang key-value)

> **Analogi Sederhana**: Bayangkan **KTP**. Di KTP, setiap data punya **label jelas**:
> - Nama: Jonas
> - Umur: 46
> - Pekerjaan: teacher
>
> Kamu **tahu persis** apa arti setiap data karena ada labelnya! Itulah object — setiap nilai punya **nama (key)** yang jelas. Array seperti daftar belanja tanpa keterangan: "Jonas, 46, teacher" — bingung mana yang mana!

![Gambar: Solusi Object dengan Key-Value](./images/29-solusi-object-key-value.jpg)

---

## BAGIAN 3: Anatomi Object — Object Literal Syntax

### Apa yang terjadi?
Instruktur menjelaskan **cara menulis** object secara detail. Cara ini disebut **Object Literal Syntax** — kita "menulis langsung" seluruh isi object menggunakan kurung kurawal. Ini adalah cara **termudah dan paling umum** untuk membuat object.

### Istilah Teknis:
- **Object Literal Syntax** = Cara membuat object dengan menulis langsung isi object di dalam kurung kurawal `{}`. Bayangkan seperti **menulis langsung isi formulir** di kertas — tidak perlu panggil function atau pakai `new`, tinggal tulis.
- **Curly braces `{}`** = Tanda kurung kurawal untuk membuat object. **Perhatian**: `{}` juga dipakai untuk code block (di if-else, function body). Tapi di sini, `{}` setelah `=` berarti **membuat object baru**.

### Anatomi:

```javascript
const jonas = {           // { = mulai object
  firstName: 'Jonas',     // key: value, dipisah koma
  lastName: 'Schmedtmann',
  age: 2037 - 1991,       // value bisa EXPRESSION (dihitung dulu -> 46)
  job: 'teacher',
  friends: ['Michael', 'Peter', 'Steven']  // value bisa ARRAY
};                        // } = akhir object
```

### Poin Penting:
- **Kurung kurawal `{}`** = bikin object baru (setelah tanda `=`)
- **Format**: `key: value` untuk setiap pasangan
- **Koma** antar pasangan — **jangan lupa!** (kesalahan umum)
- **Value** bisa berupa apa saja:
  - String: `'Jonas'`
  - Number: `46`
  - Expression: `2037 - 1991` (dihitung dulu)
  - Array: `['Michael', 'Peter', 'Steven']`
  - Bahkan **object lain** (nested object)
- **Multi-line**: Bisa ditulis dalam beberapa baris untuk readability
- Ini disebut **Object Literal** karena kita "literally" (harfiah) menulis isi object
- `{}` di sini **berbeda** dengan `{}` di if-else atau function body

> **Analogi Sederhana**: Bayangkan kamu **mengisi buku tamu** di sebuah acara. Buku tamu itu kurung kurawal `{}`. Setiap baris di buku tamu punya format: **Label: Jawaban**. "Nama: Jonas, Umur: 46, Pekerjaan: teacher". Kamu menulis langsung semuanya di buku tamu — itu **object literal syntax**. Gampang dan langsung!

![Gambar: Anatomi Object Literal](./images/29-anatomi-object.jpg)

---

## BAGIAN 4: Array vs Object — Perbedaan Utama

### Apa yang terjadi?
Instruktur menjelaskan perbedaan **fundamental** antara array dan object:
- **Array**: urutan elemen **SANGAT PENTING**. Akses by index (nomor urut).
- **Object**: urutan property **TIDAK PENTING**. Akses by key (nama field).

Ini menentukan **kapan pakai yang mana**.

### Perbandingan:

| Aspek | Array `[]` | Object `{}` |
|---|---|---|
| **Kurung** | Square brackets `[]` | Curly braces `{}` |
| **Akses elemen** | By index: `arr[0]` | By key: `obj.firstName` |
| **Nama field** | Tidak ada | Ada (key) |
| **Urutan** | **PENTING!** | **TIDAK penting** |
| **Cocok untuk** | Data berurutan | Data terstruktur |

### Kode:

```javascript
// ARRAY - urutan PENTING, akses by index
const friends = ['Michael', 'Steven', 'Peter'];
console.log(friends[0]);  // 'Michael' - harus ingat urutan!

// OBJECT - urutan TIDAK penting, akses by key
const jonas = {
  firstName: 'Jonas',
  lastName: 'Schmedtmann',
  age: 46,
  job: 'teacher'
};
// Tidak peduli urutan firstName dan age!
// Kita akses by KEY, bukan by urutan.
```

### Poin Penting:
- **Array**: urutan **SANGAT penting** — `arr[0]` selalu elemen pertama
- **Object**: urutan **TIDAK penting** — `obj.age` selalu mengembalikan age, peduli di posisi mana ditulis
- **Array** cocok untuk data **berurutan**: daftar teman, nilai ujian, jadwal harian
- **Object** cocok untuk data **terstruktur**: data diri, detail produk, pengaturan aplikasi
- Kalau data punya **nama field** yang jelas -> pakai Object
- Kalau data hanya **daftar biasa** tanpa nama -> pakai Array

> **Analogi Sederhana**:
> - **Array** = **Antrian di bank**. Urutan sangat penting! Orang pertama dilayani duluan. Kalau tukar posisi, hasilnya beda. Akses: "orang nomor 3" = index.
> - **Object** = **KTP**. Urutan tidak penting! Nama bisa di atas, umur di bawah, atau sebaliknya — tetap KTP yang sama. Akses: "nama di KTP" = key. Tidak peduli urutan penulisannya.

![Gambar: Array vs Object](./images/29-array-vs-object.jpg)

---

## BAGIAN 5: Ringkasan Object + Property

### Apa yang terjadi?
Instruktur merangkum semua konsep object yang dipelajari. Object adalah konsep yang **paling fundamental** di seluruh JavaScript — hampir segala sesuatu di JavaScript berhubungan dengan object. Di lecture berikutnya, kita akan belajar cara **mengakses data** dari object.

### Yang Sudah Kita Pelajari:

1. **Object** = data structure untuk data dengan **nama field (key)**
2. Dibuat dengan **kurung kurawal `{}`** — Object Literal Syntax
3. Format: `key: value` untuk setiap pasangan
4. **KEY** = nama field (contoh: `firstName`, `age`, `job`)
5. **VALUE** = isi data (bisa string, number, expression, array, object)
6. **PROPERTY** = satu pasang key + value
7. **Koma** antar pasangan — jangan lupa!
8. **Array** = urutan penting, akses by index
9. **Object** = urutan tidak penting, akses by key
10. Object = konsep **paling fundamental** di JavaScript

### Istilah yang Dikuasai:

| Istilah | Arti | Contoh |
|---|---|---|
| **Object** | Wadah data dengan key-value pairs | `{ name: 'Jonas' }` |
| **Key** | Nama field | `firstName`, `age`, `job` |
| **Value** | Isi data | `'Jonas'`, `46`, `'teacher'` |
| **Property** | Satu pasang key + value | `firstName: 'Jonas'` |
| **Object Literal** | Cara bikin object dengan `{}` | `const obj = { ... };` |

### Kapan Pakai Array vs Object:

| Data | Pakai | Kenapa |
|---|---|---|
| Daftar teman | **Array** | Urutan ada, tidak butuh nama field |
| Data diri seseorang | **Object** | Butuh nama field (nama, umur, alamat) |
| Nilai ujian [90, 85, 70] | **Array** | Cukup daftar angka berurutan |
| Detail produk toko | **Object** | Butuh nama (harga, stok, nama) |
| Koordinat [x, y] | **Array** | Urutan x lalu y sudah jelas |
| Pengaturan aplikasi | **Object** | Setiap setting butuh nama |

> **Analogi Final**: Object itu seperti **KTP atau formulir pendaftaran**. Setiap data punya **LABEL jelas**: Nama, Umur, Alamat, Pekerjaan. Tidak peduli urutan penulisan label — yang penting labelnya ada dan jelas. Kamu bisa cari "Umur" di KTP tanpa peduli dia di baris ke berapa. Itulah kekuatan object: **akses by nama (key), bukan by urutan (index)**!

---

## RINGKASAN LENGKAP

![Gambar: Ringkasan Object](./images/29-ringkasan-object.jpg)

### Inti dari Transkrip Ini:

1. **Masalah array**: elemen tidak punya nama, hanya nomor index
2. **Solusi object**: setiap nilai punya nama (key)
3. **Key-value pair**: `key: value` format di dalam `{}`
4. **Property** = satu pasang key + value
5. **Object literal syntax** = bikin object dengan `{}`
6. **Array** = urutan penting, **Object** = urutan tidak penting
7. **Array** cocok untuk data berurutan, **Object** untuk data terstruktur
8. Object = konsep **paling fundamental** di JavaScript

### Selanjutnya:

> Di lecture berikutnya, kita akan belajar **cara mengambil data dari object** — menggunakan dot notation (`obj.key`) dan bracket notation (`obj['key']`). Object akan jauh lebih berguna setelah kita bisa mengakses isinya!

---

> **Catatan**: Object adalah konsep yang **sangat penting** di JavaScript. Hampir semua hal di JavaScript adalah object atau berhubungan dengan object. Pastikan paham konsep key-value pair dan property sebelum lanjut!
