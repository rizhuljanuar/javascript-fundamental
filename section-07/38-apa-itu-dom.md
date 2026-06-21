# Apa Itu DOM? — Document Object Model

> Transkrip ini menjawab pertanyaan besar dari video sebelumnya: **apa itu DOM sebenarnya?**. DOM = **Document Object Model**, representasi terstruktur halaman HTML sebagai pohon object yang bisa dimanipulasi JavaScript. Topik penting: **struktur pohon DOM**, **istilah keluarga** (parent/child/sibling), **document sebagai entry point**, dan klarifikasi besar: **DOM BUKAN bagian bahasa JavaScript**, melainkan bagian dari **Web APIs** yang disediakan browser. Dipecah jadi **6 bagian kronologis**.

---

## BAGIAN 1: Definisi DOM — Jembatan HTML dan JavaScript

### Apa yang terjadi?
DOM = **Document Object Model**. DOM adalah representasi terstruktur dokumen HTML yang **memungkinkan JavaScript mengakses dan mengubah** elemen HTML, atribut, teks, dan style CSS. Singkatnya: DOM adalah **titik koneksi** antara HTML dan JavaScript.

### Istilah Teknis:
- **DOM (Document Object Model)** = Struktur data yang merepresentasikan halaman HTML. Analoginya **peta digital rumah**: tiap ruangan (elemen) punya posisi, isi, dan bisa diubah dari komputer.
- **HTML attributes** = Atribut elemen HTML, contoh `class`, `id`, `src`. Analoginya **label di pintu**: "ini kamar tidur", "ini dapur".
- **Manipulate** = Mengubah sesuatu. Bayangkan **edit foto di Photoshop**: ganti warna, ubah ukuran, hapus objek.

### Poin Penting:
- DOM = jembatan antara HTML dan JavaScript.
- Lewat DOM, JS bisa: **ubah teks**, **ubah atribut HTML**, **ubah style CSS**.
- DOM dibuat **otomatis** browser saat halaman HTML dimuat.

![Diagram 1: Definisi DOM](images/38-definisi-dom.jpg)

---

## BAGIAN 2: DOM Tree — Struktur Pohon Keluarga

### Apa yang terjadi?
DOM disimpan dalam bentuk **tree structure** (struktur pohon). Mirip **pohon keluarga**. Tiap elemen HTML = satu **node** (titik) di pohon. Istilah yang dipakai: **parent** (induk), **child** (anak), **sibling** (saudara). Tiap node bisa diakses lewat JavaScript.

### Istilah Teknis:
- **Tree structure** = Susunan bertingkat seperti pohon. Analoginya **bagan keluarga**: kakek-nenek di atas, anak-cucu di bawah.
- **Node** = Satu titik di pohon DOM (elemen, teks, atau komentar). Bayangkan **satu kotak di bagan keluarga**.
- **Parent element** = Elemen induk yang berisi elemen lain. Contoh: `<html>` parent dari `<head>` dan `<body>`.
- **Child element** = Elemen anak di dalam parent. `<head>` dan `<body>` adalah child dari `<html>`.
- **Sibling elements** = Elemen saudara yang punya parent sama. `<head>` dan `<body>` = siblings.

### Poin Penting:
- DOM = pohon, **bukan** daftar datar.
- Tiap elemen HTML = 1 node di pohon.
- Pakai istilah keluarga: **parent, child, sibling**.
- Tiap node bisa **diakses dan dimanipulasi** lewat JavaScript.

![Diagram 2: DOM Tree](images/38-dom-tree.jpg)

---

## BAGIAN 3: Document Object — Entry Point ke DOM

### Apa yang terjadi?
Pohon DOM selalu **dimulai dari object `document`** di pucuk atas. `document` adalah **special object** yang otomatis tersedia di JavaScript dan menjadi **entry point** ke DOM. Itu sebabnya di video sebelumnya kita pakai `document.querySelector()` - method itu ada di object document.

### Istilah Teknis:
- **document** = Object puncak DOM. Mewakili **seluruh halaman HTML**. Bayangkan **pintu gerbang utama**: untuk masuk ke komplek DOM, kamu harus lewat sini.
- **Entry point** = Titik masuk. Analoginya **resepsionis kantor**: semua tamu harus lewat resepsionis dulu.
- **Root element** = Elemen akar, biasanya `<html>`. Child pertama dari `document`.

### Pohon DOM (Bagian Atas):

```
document                  <- entry point, puncak pohon
  └── <html>              <- root element, child pertama document
        ├── <head>        <- sibling
        └── <body>        <- sibling
              ├── <section>
              └── <section>
                    └── <p>
                          └── <a>   <- makin ke dalam makin dalam nesting
```

### Poin Penting:
- Pohon DOM selalu mulai dari **`document`** di atas.
- `document` = **entry point**, semua manipulasi DOM dimulai dari sini.
- Child pertama document biasanya **`<html>`**.
- `<html>` punya 2 child: **`<head>`** dan **`<body>`** (siblings).
- Makin dalam nesting HTML, makin banyak child di pohon.

![Diagram 3: Document Entry Point](images/38-document-entry.jpg)

---

## BAGIAN 4: Node Bukan Hanya Elemen — Teks, Komentar, dan Lainnya

### Apa yang terjadi?
Pohon DOM tidak hanya berisi **elemen node**. DOM juga punya node untuk **teks**, **komentar HTML**, dan hal lain. Aturannya: **apa pun yang ada di HTML, harus ada di DOM**. Itu sebabnya DOM disebut representasi **lengkap** dokumen HTML.

### Istilah Teknis:
- **Element node** = Node yang mewakili elemen HTML (seperti `<p>`, `<div>`).
- **Text node** = Node yang mewakili teks di dalam elemen. Analoginya **isi pulpen**: tulisan sebenarnya, bukan pulpen-nya.
- **Comment node** = Node yang mewakili komentar HTML (`<!-- ... -->`). Bayangkan **sticky note** yang tidak terlihat di halaman, tapi ada di struktur.

### Poin Penting:
- DOM = representasi **lengkap**, bukan hanya elemen.
- Ada node untuk **elemen**, **teks**, **komentar**, dan lainnya.
- Aturan: **apa pun di HTML = harus ada di DOM**.
- Inilah yang bikin DOM bisa dimanipulasi **secara kompleks**.

![Diagram 4: Berbagai Jenis Node](images/38-jenis-node.jpg)

---

## BAGIAN 5: Klarifikasi Penting — DOM BUKAN Bagian JavaScript

### Apa yang terjadi?
Banyak pemula mengira DOM dan method seperti `document.querySelector` itu **bagian bahasa JavaScript**. **SALAH.** JavaScript sendiri hanya **dialek dari spesifikasi ECMAScript**, dan DOM **tidak ada di dalam spesifikasi itu**. JavaScript bahasa dan DOM = dua hal berbeda. Sebelumnya kita cuma pakai JS sebagai bahasa. Mulai section ini, kita pakai JS **di browser** untuk manipulasi halaman web.

### Istilah Teknis:
- **JavaScript language** = Bahasa pemrograman murni, definisi resminya di **ECMAScript specification**. Bayangkan **kosakata dan tata bahasa**: aturan dasar bicara.
- **ECMAScript specification** = Dokumen standar yang mendefinisikan apa itu JavaScript. Analoginya **kamus resmi bahasa**.
- **Dialect** = Dialek/varian. JavaScript = dialek dari ECMAScript, sama seperti **V8, Node.js, browser JS**.

### Poin Penting:
- DOM **BUKAN** bagian bahasa JavaScript.
- JavaScript = dialek dari **ECMAScript spec**.
- DOM tidak ada di dalam spesifikasi ECMAScript.
- Sebelumnya: kita pakai JS sebagai bahasa saja.
- Sekarang: kita pakai JS **di browser** untuk manipulasi halaman web.

![Diagram 5: DOM Bukan JavaScript](images/38-bukan-js.jpg)

---

## BAGIAN 6: DOM Ada di Web APIs — Library Bawaan Browser

### Apa yang terjadi?
Kalau DOM bukan bagian JavaScript, dari mana datangnya? Jawabannya: **Web APIs**. Web APIs = **library yang ditulis JavaScript**, **disediakan browser**, **otomatis tersedia** tanpa perlu import. DOM dan method DOM ada di sini. Ada **spesifikasi DOM resmi** yang diimplementasi semua browser, makanya manipulasi DOM **jalan sama** di semua browser. Selain DOM, Web APIs juga punya banyak lain: **timers**, **fetch API**, dll.

### Istilah Teknis:
- **Web APIs** = Kumpulan library bawaan browser. Analoginya **fasilitas hotel**: kolam renang, gym, spa - sudah tersedia, kamu tinggal pakai, tidak perlu bawa sendiri.
- **API (Application Programming Interface)** = Antarmuka yang memungkinkan program "bicara" dengan program lain. Bayangkan **menu restoran**: kamu pesan lewat menu, tidak perlu tahu cara masaknya.
- **Library** = Kumpulan kode siap pakai. Analoginya **kotak perkakas**: ada palu, obeng, meteran, tinggal ambil.
- **DOM specification** = Standar resmi DOM. Karena semua browser ikut standar ini, DOM jalan **sama** di Chrome, Firefox, Safari, dll.
- **Fetch API** = Web API untuk mengambil data dari internet (akan dipelajari nanti).
- **Timers** = Web API untuk jadwal eksekusi kode (contoh: `setTimeout`).

### Poin Penting:
- DOM dan method DOM = bagian **Web APIs**, bukan JavaScript.
- Web APIs = library bawaan browser, **otomatis tersedia**, tidak perlu import.
- Ada **spesifikasi DOM resmi** -> jalan sama di semua browser.
- Web APIs punya banyak lagi: **timers**, **fetch API**, dan lainnya.
- Selanjutnya: **praktek DOM manipulation** di project.

![Diagram 6: Web APIs](images/38-web-apis.jpg)

---

## RANGKUMAN AKHIR

### 6 Fakta Kunci tentang DOM:

1. **DOM = Document Object Model** - representasi terstruktur HTML.
2. **DOM = pohon keluarga** - tiap elemen = node, ada parent/child/sibling.
3. **`document` = entry point** - puncak pohon, object pertama di JavaScript.
4. **DOM lengkap** - berisi elemen, teks, komentar, semua yang ada di HTML.
5. **DOM BUKAN JavaScript** - DOM tidak ada di ECMAScript spec.
6. **DOM ada di Web APIs** - library bawaan browser, otomatis tersedia.

### Analogi Penutup:

Bayangkan halaman web itu sebuah **kota kecil**.
- **HTML** = denah kota di atas kertas.
- **Browser** = arsitek yang bangun kota sesuai denah.
- **DOM** = kota yang sudah jadi, bisa kamu jelajahi dan ubah.
- **`document`** = balai kota, titik masuk untuk semua urusan.
- **JavaScript** = kamu, warga yang bisa berinteraksi dengan kota.
- **Web APIs** = fasilitas umum (jalan, listrik, air) yang sudah disediakan, tinggal pakai.

> **Pesan inti**: DOM bukan "sihir JavaScript". DOM adalah fasilitas browser yang **dipinjam** JavaScript untuk mengubah halaman web.

![Diagram 7: Rangkuman DOM](images/38-rangkuman.jpg)
