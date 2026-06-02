# Template Literals (Template String) di JavaScript

> Transkrip ini menjelaskan **template literals** — cara modern dan mudah untuk membuat string di JavaScript menggunakan **backtick** (`) dan sintaks **${variable}**. Bayangkan kamu sedang belajar mengisi **formulir dengan titik-titik** — tinggal isi kotak kosongnya, tanpa perlu menyambung kertas satu per satu.

---

## BAGIAN 1: Masalah dengan Cara Lama (String Concatenation)

### Apa yang terjadi?
Instruktur membuat variabel tentang dirinya (`firstName`, `job`, `birthYear`, `year`), lalu mencoba menyambungnya jadi satu kalimat panjang pakai operator `+`. Ternyata **sangat merepotkan** — harus atur spasi, hati-hati kutip tunggal/ganda, dan kodenya susah dibaca.

### Istilah Teknis:
- **String Concatenation** = Menyambung string pakai operator `+`. Bayangkan seperti **menyambung kertas pakai selotip** — satu per satu, bisa berantakan.
- **Single quote** (`'`) = Kutip tunggal untuk string. Masalah: tidak bisa dipakai untuk kata seperti `"I'm"` karena `'` di `I'm` akan menutup string.
- **Double quote** (`"`) = Kutip ganda untuk string. Dipakai kalau di dalam string ada kutip tunggal (seperti `I'm`).
- **Escape character** = Cara khusus menulis karakter yang bermasalah. Contoh: `"I'm"` pakai kutip ganda supaya `'` tidak menutup string.

### Contoh Kode (Cara Lama):

```javascript
const firstName = "Jonas";
const job = "teacher";
const birthYear = 1991;
const year = 2037;

// CARA LAMA: String concatenation (SUSAH!)
const jonas = "I'm " + firstName + ", a " + (year - birthYear)
    + " year old " + job + "!";

console.log(jonas);
// Output: "I'm Jonas, a 46 year old teacher!"
```

### Masalah yang Dihadapi:

| Masalah | Penjelasan |
|---------|------------|
| **Spasi susah diatur** | Harus ingat tambah `" "` di antara variabel |
| **Kutip bikin bingung** | `I'm` pakai kutip tunggal? Harus ganti kutip ganda |
| **Banyak operator +** | `teks + var + teks + hitungan + teks + var + teks` |
| **Perhitungan butuh kurung** | `(year - birthYear)` harus dibungkus kurung |
| **Kode susah dibaca** | Panjang dan berantakan |

### Poin Penting:
- Kalau mau tulis `I'm` (ada kutip tunggal), string harus pakai **kutip ganda** `"I'm "`
- Penting: dalam satu string, **harus mulai dan tutup dengan simbol yang sama** (`'...'` atau `"..."`)
- Perhitungan `(year - birthYear)` harus di kurung supaya dihitung duluan
- Hasil perhitungan (number) otomatis diubah jadi string oleh JavaScript (**type coercion** — dibahas nanti)
- Mengatur spasi di antara potongan string itu **"pain" (menyebalkan)**

> **Analogi Sederhana**: Cara lama itu seperti **menyambung kereta api** — satu gerbong disambung, tambah gerbong lagi, sambung lagi. Repot! Lupa satu sambungan, keretanya putus. Lupa satu spasi, kalimatnya salah.

![Gambar: Cara Lama String Concatenation](./images/09-concat-cara-lama.jpg)

---

## BAGIAN 2: Template Literals — Solusi Modern!

### Apa yang terjadi?
Instruktur memperkenalkan **template literals** — cara baru (ES6) yang jauh lebih mudah. Cukup tulis string dalam **backtick** (` ` `), lalu sisipkan variabel langsung dengan **`${namaVariabel}`**. Spasi otomatis benar, kode bersih, dan mudah dibaca.

### Istilah Teknis:
- **Template Literal** = String yang ditulis dalam backtick (\`...\`) yang bisa menyisipkan variabel/ekspresi. Bayangkan seperti **formulir dengan titik-titik** — tinggal isi blank-nya!
- **Backtick** (`) = Simbol kutip miring yang ada **di atas tombol Tab** di keyboard. Bukan kutip tunggal `'` dan bukan kutip ganda `"`.
- **Placeholder** = Bagian `${...}` di dalam template literal yang akan diganti dengan nilai variabel/ekspresi. Bayangkan seperti **titik-titik di formulir** yang nanti diisi jawabannya.
- **String interpolation** = Proses menyisipkan nilai variabel ke dalam string. Bayangkan seperti **mengisi blank pada kalimat**.
- **Expression** = Kode JavaScript yang menghasilkan nilai. Bisa variabel (`firstName`), perhitungan (`year - birthYear`), atau kode lainnya. Di dalam `${...}`, kita bisa tulis **expression apapun**.

### Contoh Kode (Cara Baru):

```javascript
const firstName = "Jonas";
const job = "teacher";
const birthYear = 1991;
const year = 2037;

// CARA BARU: Template Literal (MUDAH!)
const jonasNew = `I'm ${firstName}, a ${year - birthYear} year old ${job}!`;

console.log(jonasNew);
// Output: "I'm Jonas, a 46 year old teacher!"
```

### Perbandingan Langsung:

```
CARA LAMA (concatenation):
"I'm " + firstName + ", a " + (year - birthYear) + " year old " + job + "!"
         ↑          ↑        ↑                      ↑                ↑
     harus +   harus +   harus +                harus +          harus +

CARA BARU (template literal):
`I'm ${firstName}, a ${year - birthYear} year old ${job}!`
       ↑↑↑↑↑↑↑↑      ↑↑↑↑↑↑↑↑↑↑↑↑↑↑             ↑↑↑↑↑
       langsung       langsung hitung             langsung
       sisip!         di dalam string!            sisip!
```

### Poin Penting:
- Template literals pakai **backtick** (` ` `), BUKAN kutip tunggal atau ganda
- Sintaks placeholder: **`${namaVariabel}`** — dollar sign + kurung kurawal
- Di dalam `${...}` bisa ditulis **expression apapun**: variabel, perhitungan, dll.
- Spasi **otomatis benar** — ikuti apa yang kamu tulis di dalam backtick
- Tidak perlu operator `+` untuk menyambung string
- Ini fitur **ES6** dan merupakan salah satu fitur ES6 **yang paling sering dipakai**
- Jika ada bug, **selalu baca error message** untuk cari tahu salahnya di mana

> **Analogi Sederhana**: Template literal itu seperti **formulir isi otomatis**. Kamu tulis template-nya: "Nama saya ____, umur ____ tahun, pekerjaan ____." Tinggal isi titik-titiknya pakai `${namaVariabel}`. Gampang, kan?

![Gambar: Template Literals Cara Baru](./images/09-template-literals.jpg)

---

## BAGIAN 3: Tiga Jenis Kutip di JavaScript

### Apa yang terjadi?
Instruktur menjelaskan bahwa ada **3 jenis kutip** untuk membuat string, dan backtick adalah yang paling fleksibel. Banyak developer mulai pakai backtick untuk **semua string** supaya konsisten.

### Tabel Perbandingan:

| Jenis | Simbol | Contoh | Bisa Sisip `${...}`? | Bisa Multiline? |
|-------|--------|--------|---------------------|-----------------|
| **Kutip Tunggal** | `'...'` | `'Hello world'` | Tidak | Tidak |
| **Kutip Ganda** | `"..."` | `"Hello world"` | Tidak | Tidak |
| **Backtick** | `` `...` `` | `` `Hello ${name}` `` | **YA!** | **YA!** |

### Poin Penting:
- Kutip tunggal `'...'` dan kutip ganda `"..."` fungsinya **sama persis** — cuma beda simbol
- Yang penting: **mulai dan tutup dengan simbol yang sama**
- Backtick `` `...` `` adalah yang paling kuat: bisa sisip variabel dan multiline
- Backtick juga bisa dipakai untuk **string biasa** (tanpa placeholder)
- Banyak developer pakai backtick untuk **semua string** supaya konsisten
- Kalau nanti perlu sisip variabel, tidak perlu ganti kutip lagi
- Posisi backtick di keyboard: **di atas tombol Tab** (sebelah kiri angka 1)

> **Analogi Sederhana**: Bayangkan 3 jenis amplop. Amplop putih (`'`) dan amplop biru (`"`) sama saja — cuma beda warna. Tapi amplop emas (`` ` ``) spesial: bisa masukin surat **dan** foto **dan** uang sekaligus!

![Gambar: Tiga Jenis Kutip](./images/09-jenis-kutip.jpg)

---

## BAGIAN 4: Multiline Strings — String Banyak Baris

### Apa yang terjadi?
Instruktur menunjukkan keunggulan lain template literals: bisa membuat **string yang terdiri dari beberapa baris** tanpa repot. Sebelum ES6, harus pakai `\n` (escape character untuk baris baru). Dengan template literals, cukup **tekan Enter** di dalam backtick.

### Istilah Teknis:
- **Multiline string** = String yang terdiri dari beberapa baris. Bayangkan seperti **surat panjang** yang ditulis di banyak baris, bukan satu baris panjang.
- **`\n` (newline)** = Karakter khusus di programming yang artinya "pindah ke baris baru". Bayangkan seperti **menekan tombol Enter** di keyboard.
- **Escape character** = Karakter khusus yang dimulai dengan backslash `\`. Bayangkan seperti **kode rahasia** — `\n` artinya baris baru, `\t` artinya tab, dll.

### Contoh Kode — Perbandingan:

```javascript
// CARA LAMA: Pakai \n (SUSAH!)
const oldWay = "String with \n\
multiple \n\
lines.";
// Harus pakai \n dan \ di tiap akhir baris
// Ini sebenarnya karena "bug" di bahasa JavaScript!

// CARA BARU: Template Literal (MUDAH!)
const newWay = `String with
multiple
lines.`;
// Langsung tekan Enter! Bersih dan rapi!
```

### Poin Penting:
- Sebelum ES6, multiline string harus pakai `\n` di tiap baris baru
- `\n` = karakter khusus yang artinya **pindah baris baru**
- Cara lama sebenarnya bekerja karena **bug** di bahasa JavaScript (bukan fitur resmi)
- Dengan template literals, cukup **tekan Enter** di dalam backtick
- Ini akan **sangat berguna nanti** saat membuat HTML dari JavaScript
- Selalu pakai template literals untuk multiline string — lebih bersih

> **Analogi Sederhana**: Cara lama pakai `\n` itu seperti **menulis surat dalam satu baris panjang**, lalu kasih tanda "ENTER DI SINI". Cara baru (backtick) itu seperti menulis surat **normal** — tinggal tekan Enter dan lanjut di baris baru!

![Gambar: Multiline Strings](./images/09-multiline-strings.jpg)

---

## BAGIAN 5: Type Coercion — Preview (Konversi Otomatis)

### Apa yang terjadi?
Saat instruktur menyambung string dengan angka (hasil perhitungan `year - birthYear`), JavaScript secara otomatis mengubah angka menjadi string. Ini disebut **type coercion** dan akan dibahas detail nanti.

### Istilah Teknis:
- **Type Coercion** = Konversi tipe data secara otomatis oleh JavaScript. Bayangkan seperti **penerjemah otomatis** — JavaScript mengubah angka jadi teks supaya bisa disambung.
- **Implicit conversion** = Konversi yang dilakukan JavaScript **tanpa disuruh**. Berbeda dengan explicit conversion yang kita lakukan sendiri sengaja.

### Contoh:

```javascript
const year = 2037;
const birthYear = 1991;

// year - birthYear = 46 (number)
// Tapi saat disambung ke string pakai +:
"I'm " + firstName + ", a " + (year - birthYear) + " year old"
//                               ^^^^^^^^^^^^^^^^
//                               46 (number) otomatis jadi "46" (string)!

// Dengan template literal juga otomatis:
`I'm ${firstName}, a ${year - birthYear} year old ${job}!`
//                     ^^^^^^^^^^^^^^^^
//                     46 (number) otomatis jadi "46" (string)!
```

### Poin Penting:
- JavaScript otomatis mengubah number ke string saat disambung ke string
- Ini terjadi baik di concatenation (`+`) maupun template literal (`${...}`)
- Konsep ini disebut **type coercion** — akan dibahas detail di video terpisah
- Template literal mengubah **semua expression** di `${...}` menjadi string otomatis

> **Analogi Sederhana**: Bayangkan kamu punya **kertas putih** (string) dan **batu** (number). JavaScript otomatis mengubah batu jadi kertas supaya bisa disatukan dengan kertas lainnya. Tanpa kamu minta, JavaScript sudah pintar mengonversi sendiri!

![Gambar: Type Coercion Preview](./images/09-type-coercion-preview.jpg)

---

## BAGIAN 6: Ringkasan dan Kesimpulan

### Gambaran Besar:

```
STRING di JavaScript
├── Cara Lama (Concatenation)
│   ├── "teks" + variabel + "teks"
│   ├── Susah atur spasi
│   ├── Kutip bikin bingung
│   └── Kode panjang dan berantakan
│
└── Cara Baru (Template Literals) ← PAKAI INI!
    ├── `teks ${variabel} teks ${ekspresi} teks`
    ├── Spasi otomatis benar
    ├── Bisa multiline (tekan Enter langsung)
    ├── Bisa sisip ekspresi apapun di ${...}
    ├── Pakai backtick (`) bukan kutip biasa
    └── Fitur ES6 yang PALING sering dipakai!
```

### Istilah-Istilah yang Dipelajari:

| Istilah | Arti | Analogi |
|---------|------|---------|
| **Template Literal** | String dengan backtick yang bisa sisip variabel | Formulir isi titik-titik |
| **Backtick** (`) | Kutip miring untuk template literal | Amplop emas spesial |
| **Placeholder** `${...}` | Tempat menyisipkan variabel/ekspresi | Titik-titik di formulir |
| **String Interpolation** | Proses sisip nilai ke dalam string | Mengisi blank pada kalimat |
| **Expression** | Kode yang menghasilkan nilai | Pertanyaan yang punya jawaban |
| **Multiline string** | String yang terdiri banyak baris | Surat panjang |
| **`\n`** | Karakter baris baru | Tombol Enter |
| **Escape character** | Karakter khusus dimulai `\` | Kode rahasia |
| **Type Coercion** | Konversi tipe otomatis | Penerjemah otomatis |
| **Concatenation** | Menyambung string pakai `+` | Nyambung kertas pakai selotip |

### Aturan Emas:

> **1. Selalu pakai Template Literals (backtick)** untuk string yang butuh variabel di dalamnya!
>
> **2. Placeholder `${...}` bisa berisi expression apapun**: variabel, perhitungan, dll.
>
> **3. Spasi otomatis benar** — ikuti apa yang kamu tulis dalam backtick.
>
> **4. Untuk multiline string**, selalu pakai backtick — tekan Enter langsung!
>
> **5. Banyak developer pakai backtick untuk semua string** supaya konsisten.

![Gambar: Ringkasan Template Literals](./images/09-ringkasan-template-literals.jpg)

---

## Referensi Tambahan (dari MDN Web Docs & javascript.info)

Menurut dokumentasi resmi:

1. **Template literals** menggunakan backtick (\` \`) dan memungkinkan **string interpolation** dengan sintaks `${expression}`:

```javascript
const name = "Lev";
const time = "today";
`Hello ${name}, how are you ${time}?`
// Output: "Hello Lev, how are you today?"
```

2. **Di dalam `${...}` bisa ditulis expression apapun** — termasuk perhitungan, pemanggilan fungsi, dan bahkan template literal lain:

```javascript
alert(`1 + 2 = ${1 + 2}`);           // "1 + 2 = 3"
alert(`the result is ${sum(1, 2)}`);  // bisa panggil fungsi!
alert(`hello ${"name"}`);             // "hello name" (string literal)
```

3. **Tiga cara mendefinisikan string** — backtick adalah yang paling powerful:

```javascript
let single = 'single-quoted';       // standar
let double = "double-quoted";       // standar
let backticks = `backticks`;        // bisa interpolation & multiline
```

4. **Multiline dengan backtick** — jauh lebih bersih daripada `\n`:

```javascript
let guestList = `Guests:
 * John
 * Pete
 * Mary
`;
// Spasi dan baris baru persis seperti yang ditulis!
```

5. **Penting**: Template literals adalah fitur **ES6** — salah satu fitur ES6 yang **paling banyak digunakan** oleh developer JavaScript modern.

---

*Bagian ini merupakan penjelasan dari Section 1 tentang Template Literals. Topik selanjutnya: **Taking Decisions** (membuat keputusan di kode).*
