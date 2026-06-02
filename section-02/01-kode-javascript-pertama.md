# Kode JavaScript Pertamaku! - Console Browser & Konsep Dasar

> Transkrip ini tentang menulis baris kode JavaScript pertama menggunakan Console di Google Chrome. Di bawah ini kita pecah jadi 7 bagian secara kronologis, dijelaskan pakai bahasa paling gampang.

---

## Gambaran Besar (Visual)

### Simulasi Console Chrome & Kode:
![Console Demo](./images/console-demo.jpg)

### Peta Konsep JavaScript Pertama:
![Peta Konsep JS](./images/js-concept-map.jpg)

---

## Bagian 1: Membuka Console di Google Chrome

### Apa yang dikatakan:
Sebelum menulis kode, kita harus buka **Developer Tools Console** di Chrome. Ada **3 cara** untuk membukanya. Console ini memungkinkan kita nulis dan test JavaScript langsung di browser.

### Poin Penting:
- Console = tempat menulis dan test kode JavaScript di browser
- **Bukan** tempat buat bikin aplikasi asli (itu nanti di VS Code)
- Console berguna buat debugging dan eksperimen cepat
- Ada 3 cara buka Console:

### 3 Cara Buka Console:
```
Cara 1: Keyboard Shortcut
  Mac:     Cmd + Option + J
  Windows: Ctrl + Alt + J

Cara 2: Klik Kanan
  Klik kanan di halaman → "Inspect" → klik tab "Console"

Cara 3: Menu Chrome
  Menu (⋮) → View → Developer → JavaScript Console
```

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **Console** | Layar tempat nulis dan jalankan kode JavaScript | Kayak kertas kosong buat corat-coret - kamu tulis, komputer jawab |
| **Developer Tools** | Kumpulan alat khusus buat programmer di browser | Kayak toolkit tukang - ada palu, obeng, meteran, semuanya ada |
| **Tab** | Kategori-kategori di Developer Tools (Elements, Console, dll) | Kayak tab di buku tulis - satu tab buat gambar, satu tab buat tulis |
| **Evaluate / Evaluasi** | Komputer memproses dan menghitung kode yang kamu tulis | Kayak guru yang mengoreksi jawabanmu - kamu tulis "2+3", guru jawab "5" |

---

## Bagian 2: Kode Pertama - alert("Hello World")

### Apa yang dikatakan:
Kode pertama yang kita tulis adalah `alert("Hello World")`. Ini adalah tradisi di dunia programming - "Hello World" biasanya jadi program pertama di **semua bahasa pemrograman**. Saat dijalankan, muncul **jendela popup** bertuliskan "Hello World".

### Poin Penting:
- `alert()` adalah **fungsi** JavaScript buat menampilkan popup
- `"Hello World"` adalah **string** (teks) di dalam tanda petik
- Tidak boleh ada spasi antara `alert` dan `(`
- Setelah tulis kode, tekan **Enter** untuk menjalankan
- Kode langsung dievaluasi dan dijalankan saat Enter

### Kode:
```javascript
alert("Hello World");
```

### Apa yang terjadi:
```
Kamu tulis:  alert("Hello World");
Kamu tekan:  Enter
Hasilnya:    Popup muncul bertuliskan "Hello World" → klik OK
```

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **alert()** | Perintah buat nampilkan popup ke pengguna | Kayak pengeras suara di toko - "Selamat datang!" terus muncul tulisan |
| **Function / Fungsi** | Perintah siap pakai yang udah dibikin JavaScript | Kayak resep masakan yang udah ditulis - tinggal ikutin langkahnya |
| **String** | Teks yang diapit tanda petik dua ("...") atau satu ('...') | Kayak kalimat dalam buku - harus diapit tanda petik supaya komputer tahu itu teks |
| **Parenthesis / Kurung ()** | Tanda kurung buka dan tutup | Kayak amplop - isinya ada di dalam kurung |
| **"Hello World"** | Teks tradisional pertama di semua bahasa pemrograman | Kayak ucapan "Halo" pertama kali ke bayi yang baru lahir |

---

## Bagian 3: Variabel - Menyimpan Data

### Apa yang dikatakan:
Instruktur menunjukkan cara bikin **variabel** menggunakan `let`. Variabel itu kayak kotak penyimpanan - kamu kasih nama kotaknya (`JS`), terus isi kotaknya dengan data (`"amazing"`).

### Poin Penting:
- `let` = kata kunci buat bikin variabel baru
- Variabel bisa diisi data dan **diubah** nanti
- Nama variabel bebas, tapi harus masuk akal
- Setelah dibuat, variabel bisa dipakai berulang kali

### Kode:
```javascript
let JS = "amazing";
```

### Penjelasan Baris per Baris:
```
let      → kata kunci: "hei komputer, bikinin aku kotak baru!"
JS       → nama kotaknya: "kotak ini namanya JS"
=        → perintah: "isi kotaknya dengan..."
"amazing"→ isi kotak: teks "amazing"
;        → tanda titik: "selesai perintah ini"
```

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **Variable / Variabel** | Kotak berlabel buat nyimpen data | Kayak kotak sepatu yang diberi label "JS" terus diisi tulisan "amazing" |
| **let** | Kata kunci buat bikin variabel baru | Kayak bilang "Bikinin aku kotak baru dong!" |
| **= (assignment)** | Perintah "isi dengan" | Kayak nulis label di kotak - "isi: amazing" |
| **Value / Nilai** | Data yang disimpan di variabel | Isi dari kotak - bisa teks, angka, dll |

---

## Bagian 4: Kondisi if - Pengambilan Keputusan

### Apa yang dikatakan:
Instruktur menunjukkan **if statement** - cara JavaScript mengambil keputusan. Kalau kondisi **benar** (true), kode dijalankan. Kalau **salah** (false), kode **tidak** dijalankan (skip).

### Poin Penting:
- `if` = "kalau" - bikin keputusan berdasarkan kondisi
- `==` = operator pembanding, cek apakah nilainya **sama**
- Kalau kondisi **TRUE** → kode dijalankan
- Kalau kondisi **FALSE** → kode **TIDAK** dijalankan

### Kode:
```javascript
let JS = "amazing";

if (JS == "amazing") {
  alert("JavaScript is fun");
}
// Hasil: Popup muncul! Karena JS memang "amazing" (TRUE)
```

### Penjelasan Logika:
```
if       → "hei komputer, cek dong..."
(JS == "amazing") → "apakah isi kotak JS itu sama dengan 'amazing'?"
         → Ya, sama! (TRUE)
alert()  → "Kalau bener, tampilkan popup 'JavaScript is fun'"
         → Popup muncul!
```

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **if** | Perintah "kalau" - bikin keputusan | Kayak rambu lalu lintas - kalau hijau, jalan. Kalau merah, berhenti |
| **== (comparison)** | Tanya "apakah sama?" ke komputer | Kayak tanya "apakah isi gelas ini air?" - komputer cek dan jawab ya/tdk |
| **Condition / Kondisi** | Pertanyaan yang dijawab TRUE atau FALSE | Kayak pertanyaan ujian - jawabannya cuma BENAR atau SALAH |
| **TRUE** | Benar, ya, kondisi terpenuhi | Lampu hijau - silakan jalan |
| **FALSE** | Salah, tidak, kondisi tidak terpenuhi | Lampu merah - berhenti, jangan jalan |

---

## Bagian 5: Mengubah Variabel & Hasilnya Berubah

### Apa yang dikatakan:
Instruktur mengubah isi variabel `JS` dari `"amazing"` jadi `"boring"`. Terus dijalankan lagi kode `if` yang sama. Kali ini **tidak terjadi apa-apa** karena `JS` sekarang `"boring"`, bukan `"amazing"` - jadi kondisinya **FALSE**.

Ini menunjukkan bahwa variabel bisa **diubah** dan hasil kode bisa **berbeda** tergantung isi variabel.

### Poin Penting:
- Variabel **bisa diubah** isinya kapan saja
- Kode yang sama bisa menghasilkan **hasil yang berbeda** kalau datanya beda
- Kalau `JS == "amazing"` → TRUE → popup muncul
- Kalau `JS == "boring"` → FALSE → popup TIDAK muncul

### Kode:
```javascript
let JS = "amazing";

if (JS == "amazing") {
  alert("JavaScript is fun");
}
// Hasil: Popup muncul! ✅

JS = "boring";

if (JS == "amazing") {
  alert("JavaScript is fun");
}
// Hasil: Tidak terjadi apa-apa! ❌
// Karena "boring" != "amazing" → FALSE
```

### Diagram Logika:
```
┌─────────────────────────────────┐
│  JS = "amazing"                 │
│  Cek: JS == "amazing"?          │
│  Jawab: YA! (TRUE)              │
│  → alert("JavaScript is fun")   │
│  → Popup muncul! ✅             │
├─────────────────────────────────┤
│  JS = "boring"  (diubah!)       │
│  Cek: JS == "amazing"?          │
│  Jawab: TIDAK! (FALSE)          │
│  → Skip, tidak ada popup        │
│  → Diam saja! ❌                │
└─────────────────────────────────┘
```

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **Reassign** | Mengubah isi variabel yang udah ada | Kayak ganti isi kotak - tadinya "amazing", sekarang diganti "boring" |
| **Execution** | Komputer menjalankan kode | Kayak aktor yang mainin skrip - kalau skrip bilang "lompat", dia lompat |

---

## Bagian 6: Tombol Panah Atas - Riwayat Command

### Apa yang dikatakan:
Di Console, kamu bisa tekan **tombol panah atas (↑)** di keyboard buat melihat dan mengulangi command yang sudah ditulis sebelumnya. Ini cara praktis buat mengulangi kode tanpa perlu nulis ulang.

### Poin Penting:
- Tekan **↑ (panah atas)** = lihat command sebelumnya
- Bisa ditekan berkali-kali untuk lihat command lebih lama
- Praktis banget buat mengulangi kode tanpa copy-paste

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **Command History** | Riwayat perintah yang sudah ditulis | Kayak histori chat WhatsApp - tinggal scroll ke atas buat lihat chat lama |

---

## Bagian 7: Operasi Matematika (Math)

### Apa yang dikatakan:
Console bisa dipakai sebagai **kalkulator**! Tinggal tulis operasi matematika, tekan Enter, dan hasilnya langsung muncul.

### Poin Penting:
- Console = kalkulator JavaScript
- Operasi yang bisa: `+` (tambah), `-` (kurang), `*` (kali), `/` (bagi)
- Hasil langsung muncul setelah Enter
- Ini berguna banget nanti saat coding

### Kode:
```javascript
40 + 8 + 23 - 10
// Hasil: 61
```

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **Operator** | Simbol untuk operasi matematika | Kayak simbol +, -, ×, ÷ di kalkulator biasa |
| **Arithmetic** | Operasi matematika (tambah, kurang, kali, bagi) | Kayak pelajaran matematika di SD |
| **Expression** | Kombinasi angka dan operator yang menghasilkan nilai | Kayak soal matematika "40 + 8 - 10" = ada jawabannya |

---

## RINGKASAN - Cheat Sheet Kode JavaScript Pertama

```
KONSEP YANG DIPELAJARI HARI INI:

1. Console     → Tempat nulis & test kode JS di Chrome (F12)
2. alert()     → Fungsi buat nampilkan popup
3. "string"    → Teks di dalam tanda petik
4. let namaVar = nilai → Bikin kotak penyimpanan (variabel)
5. if (kondisi) → Pengambilan keputusan: kalau TRUE → jalan, FALSE → skip
6. ==          → Cek apakah sama (comparison)
7. + - * /     → Operasi matematika (kalkulator)
8. ↑ panah atas → Lihat command sebelumnya
```

---

## Contoh Kode Lengkap dari Video (Bisa Dicoba di Console)

```javascript
// === KODE PERTAMA: Hello World ===
alert("Hello World");
// Hasil: Popup "Hello World" muncul


// === KODE KEDUA: Variabel + Kondisi ===
let JS = "amazing";

if (JS == "amazing") {
  alert("JavaScript is fun");
}
// Hasil: Popup "JavaScript is fun" muncul ✅


// === KODE KETIGA: Ubah Variabel, Hasil Berubah ===
let JS = "boring";

if (JS == "amazing") {
  alert("JavaScript is fun");
}
// Hasil: Tidak terjadi apa-apa ❌
// Karena "boring" TIDAK SAMA DENGAN "amazing"


// === KODE KEEMPAT: Kalkulator ===
40 + 8 + 23 - 10;
// Hasil: 61
```

---

## Referensi dari Dokumentasi Resmi (context7)

### Tentang alert() - dari javascript.info:
> `alert()` menampilkan kotak pesan dengan teks yang kamu tentukan dan tombol OK. Browser mengeksekusi kode JavaScript saat menemukan tag `<script>`, dan `alert()` bisa dipanggil langsung.

```javascript
alert('Hello, world!');
```

### Tentang Variabel - dari javascript.info:
> JavaScript mendukung beberapa cara deklarasi variabel: `let`, `const`, dan `var` (legacy). Variabel `let` dan `const` bersifat block-scoped. `const` mencegah reassignment. JavaScript punya 8 tipe data dasar termasuk primitives (string, number, bigint, boolean, undefined, symbol, null) dan objects.

```javascript
let message = "Hello";
const PI = 3.14159;
let age = 25;
```

### Tentang if Statement - dari javascript.info:
> Statement `if` mengevaluasi kondisi dalam kurung. Jika kondisi `true`, blok kode dijalankan. `else` menyediakan alternatif blok kode saat kondisi `false`. `else if` bisa merangkai beberapa kondisi.

```javascript
if (year == 2015) {
  alert('You are right!');
} else {
  alert('How can you be so wrong?');
}
```

### Tentang Comparison Operators - dari javascript.info:
> Operator pembanding mengembalikan nilai boolean: `true` atau `false`. Termasuk `==` (sama dengan), `===` (strictly sama dengan), `!=` (tidak sama), `>` (lebih dari), `<` (kurang dari), dll.

```javascript
// == cek nilainya sama
// === cek nilai DAN tipenya sama (lebih ketat)
```

### Tentang Developer Console - dari javascript.info:
> Di Chrome, Developer Tools bisa diakses dengan F12 atau Cmd+Opt+J. Tab Console adalah tempat pesan error muncul (warna merah). Di bawah output error, ada command line buat jalanin kode JavaScript. Untuk kode multi-baris, gunakan Shift+Enter.

---

## Checklist Belajar (Tandai Yang Sudah Paham)

```
[ ] Bisa buka Console di Chrome (3 cara)
[ ] Paham apa itu Console dan fungsinya
[ ] Bisa tulis alert("Hello World") dan jalankan
[ ] Paham apa itu function (fungsi)
[ ] Paham apa itu string ("teks dalam tanda petik")
[ ] Bisa bikin variabel pakai let
[ ] Paham cara mengubah isi variabel
[ ] Bisa pakai if untuk pengambilan keputusan
[ ] Paham bedanya TRUE dan FALSE
[ ] Paham apa itu == (operator pembanding)
[ ] Bisa pakai Console sebagai kalkulator
[ ] Tahu cara lihat command sebelumnya (↑)
[ ] SIAP LANJUT KE MATERI BERIKUTNYA! 🎯
```
