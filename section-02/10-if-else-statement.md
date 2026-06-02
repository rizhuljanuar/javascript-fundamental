# If-Else Statement di JavaScript: Mengambil Keputusan dengan Kode

> Transkrip ini menjelaskan **if-else statement** — cara JavaScript mengambil keputusan. Bayangkan kamu jadi **satpam di gerbang**: kalau syarat terpenuhi, orang boleh masuk; kalau tidak, suruh nunggu. Kode kamu sekarang bisa "berpikir" dan memilih jalan mana yang harus dijalankan!

---

## BAGIAN 1: Masalah — Kode yang Bisa Mengambil Keputusan

### Apa yang terjadi?
Instruktur ingin membuat program yang **mengecek apakah seseorang boleh mengambil SIM**. Kalau umurnya sudah 18 atau lebih = boleh. Kalau belum = tampilkan berapa tahun lagi harus menunggu. Sebelumnya, kode kita cuma jalan lurus baris per baris. Sekarang, kode bisa **bercabang**!

### Istilah Teknis:
- **Decision making** = Mengambil keputusan di dalam kode. Bayangkan seperti **pos satpam di gerbang** — nanya dulu baru boleh lewat.
- **Condition (kondisi)** = Pertanyaan yang jawabannya cuma **true** atau **false**. Seperti pertanyaan "umurmu sudah 18 belum?" — jawabannya cuma ya atau tidak.
- **If-else statement** = Struktur kode yang bikin program bisa milih jalan. Kalau kondisi **true**, jalankan blok A. Kalau **false**, jalankan blok B.

### Poin Penting:
- Sebelumnya, kode kita dieksekusi **linear** (baris per baris, dari atas ke bawah)
- Dengan if-else, kode bisa **bercabang** — ada jalan yang dilewati, ada yang tidak
- Ini adalah salah satu konsep **TERPENTING** dalam programming — hampir semua program pakai ini

> **Analogi Sederhana**: Bayangkan kamu di perempatan jalan. Ada rambu: "Kalau umur >= 18, belok kiri (boleh SIM). Kalau belum, belok kanan (nunggu dulu)." Itulah if-else!

![Gambar: Analogi Mengambil Keputusan](./images/10-analogi-keputusan.jpg)

---

## BAGIAN 2: Operator Perbandingan `>=` (Greater or Equal)

### Apa yang terjadi?
Sebelum bisa pakai if-else, kita perlu cara untuk **mengecek kondisi**. Instruktur membuat variabel `age = 19` dan mengecek apakah `age >= 18`. Hasilnya bisa **true** atau **false** — ini yang disebut **Boolean**.

### Istilah Teknis:
- **Operator `>=`** = "lebih besar atau sama dengan". Bayangkan seperti **timbangan di pasar** — apakah beratnya sudah sama atau lebih dari 18 kg?
- **Comparison operator** = Operator yang membandingkan dua nilai dan menghasilkan `true` atau `false`. Seperti hakim yang bilang "benar" atau "salah".
- **Boolean** = Tipe data yang cuma punya dua nilai: `true` atau `false`. Seperti **lampu lalu lintas** — cuma hijau atau merah.

### Contoh Kode:

```javascript
const age = 19;
const isOldEnough = age >= 18;

console.log(isOldEnough); // true (karena 19 >= 18)
```

### Tabel Hasil Perbandingan `age >= 18`:

| Nilai age | Pertanyaan | Hasil | Arti |
|-----------|------------|-------|------|
| 19 | 19 >= 18 ? | `true` | Boleh ambil SIM |
| 18 | 18 >= 18 ? | `true` | Boleh ambil SIM |
| 17 | 17 >= 18 ? | `false` | Belum boleh |
| 15 | 15 >= 18 ? | `false` | Belum boleh |

### Poin Penting:
- `>=` berarti "lebih besar **ATAU sama dengan**" — jadi umur 18 **sudah** memenuhi syarat!
- Kalau kita pakai `>` saja (lebih besar), maka umur 18 tidak cukup — harus 19. Tapi hukumnya `>=` artinya 18 sudah boleh.
- Operator perbandingan lainnya: `>` (lebih besar), `<` (lebih kecil), `<=` (lebih kecil atau sama dengan), `===` (sama dengan), `!==` (tidak sama dengan)

> **Analogi Sederhana**: `age >= 18` itu seperti nanya ke guru: "Nilai ku lulus?" Kalau nilaimu 60 dan batasnya 60, kamu **lulus**. Kalau nilaimu 59, kamu **tidak lulus**.

![Gambar: Operator Perbandingan](./images/10-operator-perbandingan.jpg)

---

## BAGIAN 3: Statement `if` — Kalau BENAR, Lakukan Ini

### Apa yang terjadi?
Instruktur menggunakan `if` statement untuk menjalankan kode **hanya kalau kondisinya true**. Bentuknya: `if (kondisi) { kode }`. Kalau kondisi true, kode di dalam kurung kurawal `{ }` dijalankan. Kalau false, kode tersebut **dilewati**.

### Istilah Teknis:
- **`if` statement** = Perintah "kalau". Bayangkan seperti **pintu yang cuma terbuka kalau kuncinya cocok**.
- **Parenthesis `()`** = Kurung biasa. Di dalamnya kita taruh **kondisi** (sesuatu yang bernilai true atau false).
- **Curly braces `{}`** = Kurung kurawal. Di dalamnya kita taruh **kode yang mau dijalankan** kalau kondisinya true. Ini disebut **code block**.
- **Code block** = Kumpulan kode di antara `{ }`. Bisa 1 baris atau banyak baris.

### Contoh Kode:

```javascript
const age = 19;

// Versi 1: Pakai variabel boolean dulu
const isOldEnough = age >= 18;

if (isOldEnough) {
    console.log("Sarah can start driving license");
}

// Versi 2: Langsung tulis kondisinya (LEBIH UMUM)
if (age >= 18) {
    console.log("Sarah can start driving license");
}
```

### Poin Penting:
- **Versi 2 lebih umum dipakai** — langsung tulis kondisinya di dalam `()`, tidak perlu bikin variabel boolean dulu
- Kalau kondisi **true**, semua kode di dalam `{ }` dijalankan (bisa 1 baris atau banyak baris)
- Kalau kondisi **false**, kode di dalam `{ }` **tidak dijalankan** — JavaScript langsung lanjut ke baris setelah `}`
- Di dalam `()` harus ada sesuatu yang menghasilkan **true atau false**

> **Analogi Sederhana**: `if` itu seperti **kartu tiket masuk bioskop**. Kalau tiketmu valid (true), kamu boleh masuk nonton. Kalau tidak valid (false), kamu gak bisa masuk — dan bioskopnya diam saja, tidak terjadi apa-apa.

![Gambar: if Statement Flowchart](./images/10-if-flowchart.jpg)

---

## BAGIAN 4: Testing dengan Umur Berbeda

### Apa yang terjadi?
Instruktur menguji kode dengan dua umur berbeda. Pertama `age = 19` (di atas 18) — output muncul. Lalu `age = 15` (di bawah 18) — **tidak ada output sama sekali**. Ini membuktikan kalau kondisi false, kode di dalam if block dilewati.

### Hasil Pengujian:

```javascript
// Test 1: age = 19
const age = 19;

if (age >= 18) {
    console.log("Sarah can start driving license");
}
// Output: "Sarah can start driving license" (muncul!)

// Test 2: age = 15
const age = 15;

if (age >= 18) {
    console.log("Sarah can start driving license");
}
// Output: (tidak ada yang muncul! Kode di dalam if dilewati)
```

### Poin Penting:
- `19 >= 18` = **true** → kode dijalankan → output muncul
- `15 >= 18` = **false** → kode **tidak** dijalankan → tidak ada output
- Ini membuktikan bahwa if statement bekerja dengan benar!
- JavaScript **tidak error** kalau kondisi false — dia cuma diam dan lanjut

---

## BAGIAN 5: Statement `else` — Kalau SALAH, Lakukan Ini

### Apa yang terjadi?
Instruktur menambahkan blok `else` setelah `if`. Blok `else` akan dijalankan **kalau kondisi if-nya false**. Sekarang program punya **dua jalan**: kalau true jalan ke if block, kalau false jalan ke else block. Instruktur menghitung berapa tahun lagi Sarah harus menunggu: `18 - age`.

### Istilah Teknis:
- **`else` block** = Blok kode yang dijalankan **kalau kondisi if bernilai false**. Bayangkan seperti **jalur detour** — kalau jalan utama ditutup, kamu lewat jalur alternatif.
- **Template literal** = String pakai backtick (\`...\`) yang bisa menyisipkan variabel dengan `${...}`. Sudah dipelajari di materi sebelumnya!
- **`if-else` statement** = Kombinasi if dan else. Nama resminya: **if-else control structure**.

### Contoh Kode:

```javascript
const age = 15;

if (age >= 18) {
    // Kode ini jalan kalau TRUE (umur >= 18)
    console.log("Sarah can start driving license");
} else {
    // Kode ini jalan kalau FALSE (umur < 18)
    const yearsLeft = 18 - age;
    console.log(`Sarah is too young. Wait another ${yearsLeft} years.`);
}

// Output: "Sarah is too young. Wait another 3 years."
// Karena 15 >= 18 itu false, masuk ke else block
// 18 - 15 = 3 tahun lagi harus nunggu
```

### Poin Penting:
- Blok `else` **tidak punya kondisi** — dia otomatis jalan kalau if-nya false
- `yearsLeft = 18 - age` menghitung selisih umur dengan batas minimum
- Template literal (\`...\`) dipakai untuk menyisipkan variabel `yearsLeft` ke dalam kalimat
- Kalau `age = 15`, maka `18 - 15 = 3`, jadi output: "Wait another **3** years"
- **`else` block itu OPSIONAL** — boleh ada, boleh tidak
- Kalau tidak ada `else` dan kondisi false, JavaScript cuma lanjut ke baris berikutnya

> **Analogi Sederhana**: if-else itu seperti **pertanyaan pilihan ganda di ujian**. Kalau jawabanmu A (true), dapat nilai. Kalau jawabanmu bukan A (false), lanjut ke pilihan B. Tidak ada jawaban yang terlewat!

![Gambar: if-else Flowchart Lengkap](./images/10-if-else-flowchart.jpg)

---

## BAGIAN 6: Control Structure — Apa Itu dan Kenapa Penting?

### Apa yang terjadi?
Instruktur menjelaskan bahwa if-else statement disebut **control structure**. Namanya "control" karena struktur ini memberi kita **kontrol atas alur eksekusi kode**. Tanpa control structure, kode jalan lurus dari atas ke bawah. Dengan control structure, kode bisa **bercabang** — ada bagian yang dijalankan, ada yang dilewati.

### Istilah Teknis:
- **Control structure** = Struktur yang mengontrol alur eksekusi kode. Bayangkan seperti **rambu lalu lintas** — tanpa rambu, semua mobil jalan lurus. Dengan rambu, mobil bisa berbelok atau berhenti.
- **Linear execution** = Kode dieksekusi baris per baris dari atas ke bawah, tanpa percabangan. Seperti **jalan tol lurus tanpa keluaran**.
- **Branching** = Kode bisa bercabang ke jalur yang berbeda berdasarkan kondisi. Seperti **persimpangan jalan** — bisa belok kiri atau kanan.

### Perbandingan:

| Tanpa Control Structure | Dengan Control Structure |
|------------------------|--------------------------|
| Kode jalan **lurus** dari atas ke bawah | Kode bisa **bercabang** |
| Setiap baris pasti dieksekusi | Ada baris yang **dilewati** |
| Tidak bisa mengambil keputusan | Bisa mengambil **keputusan** |
| Seperti kereta api tanpa wesel | Seperti persimpangan jalan |

### Poin Penting:
- if-else adalah salah satu **control structure** — ada lagi yang lain (loop, switch, dll — akan dibahas nanti)
- Control structure = alasan kenapa program bisa "pintar" dan merespons situasi berbeda
- Tanpa control structure, program hanya bisa melakukan hal yang **sama persis** setiap kali dijalankan
- Dengan control structure, program bisa **berperilaku berbeda** tergantung kondisi

> **Analogi Sederhana**: Bayangkan kamu main game. Tanpa control structure, karaktermu cuma bisa jalan lurus terus. Dengan control structure, karaktermu bisa belok kiri, belok kanan, loncat, atau berhenti — tergantung apa yang ada di depanmu!

![Gambar: Control Structure](./images/10-control-structure.jpg)

---

## BAGIAN 7: Contoh Praktis — Variabel Kondisional (Century)

### Apa yang terjadi?
Instruktur membuat contoh baru: menentukan **abad kelahiran** seseorang. Kalau lahir <= tahun 2000 = abad 20. Kalau lahir > tahun 2000 = abad 21. Yang unik dari contoh ini: kita membuat **variabel secara kondisional** — nilainya tergantung kondisi if-else. Tapi variabelnya harus dideklarasi **di luar** blok if-else!

### Istilah Teknis:
- **Variable scope** = Area di mana variabel bisa diakses. Variabel di dalam `{ }` hanya hidup di dalamnya. Seperti **harta karung di dalam kamar** — orang di luar kamar tidak bisa melihatnya.
- **Declare outside** = Membuat variabel di **luar** blok if-else, lalu mengisi nilainya di dalam. Seperti menaruh **toples kosong di ruang tamu**, lalu mengisinya di kamar mana saja.
- **Reassign** = Mengubah nilai variabel yang sudah dibuat. Bukan bikin baru, tapi mengisi ulang.

### Contoh Kode:

```javascript
const birthYear = 1998;

// Deklarasi variabel di LUAR blok if-else!
let century;

if (birthYear <= 2000) {
    century = 20;  // Abad 20
} else {
    century = 21;  // Abad 21
}

console.log(century); // 20
```

### Kenapa Harus Deklarasi di Luar?

```javascript
// SALAH - Akan ERROR!
if (birthYear <= 2000) {
    let century = 20;  // century cuma hidup di dalam { } ini
} else {
    let century = 21;  // ini century yang lain, cuma hidup di sini
}
console.log(century);  // ERROR! century is not defined
// Kenapa? Karena century yang di dalam { } sudah "mati" saat keluar

// BENAR - Bekerja!
let century;  // Deklarasi di luar, jadi bisa diakses dari mana saja
if (birthYear <= 2000) {
    century = 20;  // Reassign (isi ulang)
} else {
    century = 21;  // Reassign (isi ulang)
}
console.log(century);  // OK! Berhasil
```

### Hasil Pengujian:

| birthYear | Kondisi | Hasil |
|-----------|---------|-------|
| 1991 | 1991 <= 2000 = true | century = 20 (Abad 20) |
| 2012 | 2012 <= 2000 = false | century = 21 (Abad 21) |

### Poin Penting:
- Variabel yang dibuat di dalam `{ }` **tidak bisa diakses** dari luar — ini konsep **scope**
- Solusi: deklarasi variabel di luar (pakai `let` karena nilainya bisa berubah), lalu reassign di dalam
- **Jangan khawatir terlalu banyak tentang scope sekarang** — yang penting paham logika if-else dulu
- Pakai `let` (bukan `const`) karena nilainya akan di-reassign secara kondisional

> **Analogi Sederhana**: Bayangkan variabel itu seperti **toples kue**. Kalau kamu taruh toples di dalam kamar yang dikunci, orang di luar tidak bisa ambil kukunya (scope). Makanya toplesnya harus ditaruh di ruang tamu (di luar blok), supaya semua orang bisa akses!

![Gambar: Contoh Century](./images/10-century-example.jpg)

---

## BAGIAN 8: Recap — Ringkasan Lengkap if-else

### Apa yang terjadi?
Instruktur merangkum semua yang sudah dipelajari tentang if-else statement. Ini adalah **konsep yang sangat penting** dan akan dipakai terus-menerus dalam programming.

### Langkah-langkah if-else:

1. **Tulis `if` dan kondisi di dalam `( )`**
   - Kondisi = kode yang menghasilkan `true` atau `false`
   - Contoh: `age >= 18`, `birthYear <= 2000`

2. **Kalau TRUE, kode di dalam `{ }` dijalankan**
   - Bisa 1 baris atau banyak baris
   - Semua kode di dalam blok ini akan dieksekusi

3. **Kalau FALSE, kode di `else { }` yang dijalankan**
   - `else` block = jalan alternatif kalau kondisi salah
   - JavaScript skip blok `if` dan langsung ke blok `else`

4. **`else` block itu OPSIONAL**
   - Boleh ada, boleh tidak
   - Kalau tidak ada `else` dan kondisi false, JavaScript cuma lanjut ke baris berikutnya

### Template if-else:

```javascript
if (condition) {
    // Kode yang dijalankan kalau condition === true
} else {
    // Kode yang dijalankan kalau condition === false
    // else block ini OPSIONAL (boleh tidak ada)
}
```

### Contoh Lengkap:

```javascript
const age = 15;

if (age >= 18) {
    // Kalau umur 18 atau lebih
    console.log("Sarah can start driving license");
} else {
    // Kalau umur di bawah 18
    const yearsLeft = 18 - age;
    console.log(`Sarah is too young. Wait another ${yearsLeft} years.`);
}
// Output: "Sarah is too young. Wait another 3 years."
```

### Konsep-Konsep Kunci:

| Konsep | Penjelasan | Analogi |
|--------|------------|---------|
| **if** | Kalau kondisi true, jalankan blok ini | Pintu yang terbuka kalau kunci cocok |
| **else** | Kalau kondisi false, jalankan blok ini | Jalur detour kalau jalan utama ditutup |
| **condition** | Sesuatu yang bernilai true/false | Pertanyaan ya/tidak |
| **code block `{ }`** | Kumpulan kode dalam kurung kurawal | Ruangan dengan isi tertentu |
| **control structure** | Struktur yang mengontrol alur kode | Rambu lalu lintas |
| **scope** | Area di mana variabel bisa diakses | Kamar yang dikunci |

![Gambar: Ringkasan if-else](./images/10-ringkasan-if-else.jpg)

---

## Referensi Tambahan dari MDN & javascript.info

Berdasarkan dokumentasi JavaScript terkini:

- **Operator perbandingan** (`>=`, `<=`, `>`, `<`, `===`, `!==`) selalu mengembalikan nilai **boolean** (`true` atau `false`)
- **if-else** bisa dirantai dengan `else if` untuk kondisi lebih dari dua (akan dibahas di materi berikutnya)
- **Block scope**: variabel `let` dan `const` yang dideklarasikan di dalam `{ }` tidak bisa diakses dari luar
- **if-else** adalah salah satu dari beberapa control structure di JavaScript. Yang lain: `for`, `while`, `switch`, `try-catch`

> **Catatan Penting**: if-else adalah **salah satu konsep TERPENTING** dalam programming. Hampir semua program yang kamu buat ke depan akan menggunakan if-else. Pastikan kamu benar-benar paham cara kerjanya sebelum lanjut ke materi berikutnya!
