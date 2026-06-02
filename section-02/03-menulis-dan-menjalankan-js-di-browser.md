# Menulis dan Menjalankan JavaScript di Browser

> Transkrip ini menjelaskan cara menulis kode JavaScript di file, menghubungkannya ke HTML, dan menjalankannya di browser. Bayangkan kamu sedang belajar cara menulis surat (JavaScript), memasukkannya ke dalam amplop (HTML), lalu mengirimnya agar bisa dibaca (Browser).

---

## BAGIAN 1: Download Starter Code dari GitHub

### Apa yang terjadi?
Instruktur meminta kita untuk mendownload "starter code" dari sebuah website bernama **GitHub**.

### Istilah Teknis yang Disebut:
- **GitHub** = Website tempat para programmer menyimpan dan berbagi kode mereka. Bayangkan seperti **Google Drive atau Dropbox**, tapi khusus untuk kode program.
- **Repository (Repo)** = Folder proyek di GitHub. Bayangkan seperti **satu folder khusus** di Google Drive yang berisi semua file untuk satu proyek.
- **Starter Code** = Kode awal yang sudah disiapkan. Bayangkan seperti **buku tulis yang sudah ada judulnya** — kamu tinggal mengisi isinya.

### Poin Penting:
1. Buka link repository di GitHub
2. Klik tombol hijau lalu pilih "Download ZIP"
3. Jika layar kecil (HP), scroll ke bawah ke bagian FAQ dan klik link download disana
4. Baca FAQ dulu sebelum lanjut kursus!
5. Setelah download, extract/ekstrak file ZIP-nya

### Struktur Folder yang Didapat:
```
starter-code/
├── section-01/
│   ├── final/      ← kode versi jadi (untuk dibandingkan kalau error)
│   └── starter/    ← kode awal (INI yang kamu pakai!)
├── section-02/
│   ├── final/
│   └── starter/
└── ... (setiap section punya folder masing-masing)
```

> **Analogi**: `final/` itu seperti **kunci jawaban** ujian. Kalau kamu bingung atau kode kamu error, buka folder `final/` untuk membandingkan jawabannya. `starter/` itu seperti **lembar soal** yang harus kamu kerjakan.

---

## BAGIAN 2: Buka Project di VS Code

### Apa yang terjadi?
Instruktur membuka folder `starter` menggunakan VS Code.

### Istilah Teknis yang Disebut:
- **VS Code** = Aplikasi untuk menulis kode. Bayangkan seperti **Microsoft Word**, tapi khusus untuk menulis kode program, bukan dokumen biasa.
- **index.html** = File utama sebuah halaman web. Bayangkan seperti **halaman depan** sebuah buku.

### Poin Penting:
1. Buka VS Code
2. Klik "Open Folder"
3. Pilih folder `starter` (JANGAN folder final!)
4. Di dalamnya ada file `index.html`

> **Kenapa perlu HTML?** JavaScript itu seperti **otak** dari sebuah website. Tapi otak butuh **tubuh** untuk hidup. HTML itulah "tubuh"-nya. Jadi JavaScript harus menempel ke HTML agar bisa bekerja.

![Gambar: Hubungan HTML dan JavaScript](./images/03-html-js-hubungan.jpg)

---

## BAGIAN 3: Menulis JavaScript di Dalam HTML (Inline Script)

### Apa yang terjadi?
Instruktur menulis tag `<script>` di dalam file HTML, lalu menulis kode JavaScript di dalamnya.

### Istilah Teknis yang Disebut:
- **Tag `<script>`** = Tempat khusus di HTML untuk menulis JavaScript. Bayangkan seperti **kotak khusus** di dalam surat yang diperuntukkan khusus untuk pesan rahasia.
- **Inline Script** = Kode JavaScript yang ditulis langsung di dalam HTML. Bayangkan kamu menulis catatan langsung di badan surat, bukan di kertas terpisah.
- **Semicolon (`;`)** = Tanda titik di akhir kalimat kode. Bayangkan seperti **tanda titik (.)** di akhir kalimat saat kamu menulis. Memberitahu JavaScript: "Kalimat ini sudah selesai!"
- **`alert()`** = Fungsi untuk menampilkan popup di browser. Bayangkan seperti **megaphone** — kamu berteriak sesuatu dan semua orang mendengarnya melalui popup.

### Kode yang Ditulis:
```html
<script>
  let js = 'amazing';
  
  if (js === 'amazing') {
    alert('JavaScript is fun');
  }
</script>
```

### Penjelasan Kode (Singkat):
- `let js = 'amazing'` → Buat variabel bernama `js` yang berisi kata `'amazing'`
- `if (js === 'amazing')` → Kalau `js` sama dengan `'amazing'`, maka...
- `alert('JavaScript is fun')` → Tampilkan popup bertuliskan "JavaScript is fun"

> Bayangkan: "Kalau js itu amazing (karena memang amazing), maka teriak 'JavaScript is fun!'"

![Gambar: Inline Script di HTML](./images/03-inline-script.jpg)

---

## BAGIAN 4: Menjalankan Kode di Browser

### Apa yang terjadi?
Instruktur membuka file `index.html` di browser (Google Chrome) dan kode JavaScript langsung berjalan.

### Poin Penting:
1. Buka file `index.html` dengan browser (klik kanan → Open with → Chrome)
2. Popup alert muncul otomatis → Artinya JavaScript sudah berjalan!
3. Klik OK untuk menutup popup
4. Halaman web menampilkan isi HTML (teks "JavaScript Fundamentals Part 1")
5. Reload halaman → Popup muncul lagi (karena JavaScript dijalankan ulang)

> **Analogi**: Membuka HTML di browser itu seperti **menyalakan TV**. Kalau ada JavaScript di dalamnya, otomatis "acara TV" (kode JS) akan diputar juga.

---

## BAGIAN 5: Kenapa Hasil Operasi Matematika Tidak Muncul di Console?

### Apa yang terjadi?
Instruktur menulis operasi matematika `40 + 8 + 23 - 10` di dalam script, tapi hasilnya TIDAK muncul di console.

### Istilah Teknis yang Disebut:
- **Console** = Tempat khusus di browser untuk melihat output dan error kode. Bayangkan seperti **panel kontrol tersembunyi** di balik TV. Tekan F12 atau klik kanan → Inspect untuk membukanya.
- **Inspector / Developer Tools** = Alat bantu developer di browser. Bayangkan seperti **koper alat bermain** programmer.

### Kenapa Tidak Muncul?
Sebelumnya kita menulis langsung di Console, jadi hasilnya langsung terlihat. Tapi sekarang kita menulis di **file script** — Console tidak otomatis menampilkan hasil dari file.

> **Analogi**: Kalau kamu bicara langsung di telepon (console), lawan bicara langsung dengar. Tapi kalau kamu rekam pesan suara (file script), pesan itu tidak otomatis diputar ke speaker — kamu harus **menekan tombol play** dulu.

---

## BAGIAN 6: `console.log()` — Jembatan ke Console

### Apa yang terjadi?
Instruktur menggunakan `console.log()` untuk menampilkan hasil di console.

### Istilah Teknis yang Disebut:
- **`console.log()`** = Fungsi untuk mencetak/menampilkan sesuatu ke console. Bayangkan seperti **loudspeaker** — kamu menyuruh JavaScript berteriak hasilnya ke console agar kamu bisa melihat.

### Kode yang Ditulis:
```javascript
console.log(40 + 8 + 23 - 10);
```

### Hasil:
Di console akan muncul: `61` (karena 40 + 8 + 23 - 10 = 61)
Dan console juga menunjukkan bahwa hasil ini berasal dari `index.html` baris ke-31.

### Perbandingan: Console Langsung vs File Script

| Console Langsung (sebelumnya) | File Script (sekarang) |
|---|---|
| Tulis kode langsung di console | Tulis kode di file `.js` atau `<script>` |
| Hasil otomatis muncul | Perlu `console.log()` untuk melihat hasil |
| Tidak perlu tag `<script>` | Perlu tag `<script>` atau file external |
| Cocok untuk testing cepat | Cocok untuk proyek nyata |

> **Analogi**: `console.log()` itu seperti **jembatan** antara file kode kamu (yang ada di VS Code) dengan console browser (yang ada di Chrome). Tanpa jembatan ini, hasil kode kamu "terjebak" di file dan tidak kelihatan.

![Gambar: console.log sebagai jembatan](./images/03-console-log-jembatan.jpg)

---

## BAGIAN 7: Memindahkan JavaScript ke File Terpisah (External Script)

### Apa yang terjadi?
Instruktur memindahkan semua kode JavaScript dari dalam HTML ke file terpisah bernama `script.js`.

### Istilah Teknis yang Disebut:
- **Inline Script** = JavaScript yang ditulis langsung di dalam HTML (seperti di Bagian 3). Kelebihan: tidak perlu file tambahan. Kekurangan: kodenya bercampur aduk dengan HTML.
- **External Script** = JavaScript yang ditulis di file terpisah `.js`. Bayangkan seperti **memisahkan surat (HTML) dengan lampiran (JavaScript)** — lebih rapi dan terorganisir.
- **Separation of Concerns** = Prinsip memisahkan tugas-tugas berbeda ke tempat berbeda. Bayangkan seperti **rumah yang punya kamar terpisah** — dapur untuk masak, kamar tidur untuk tidur. HTML untuk tampilan, JavaScript untuk logika.
- **`src` attribute** = Atribut di tag `<script>` yang menunjukkan lokasi file JavaScript. Bayangkan seperti **alamat rumah** — HTML harus tahu di mana file JavaScript-nya tinggal.

### Langkah-langkah:
1. Buat file baru bernama `script.js`
2. Potong (cut) semua kode JavaScript dari dalam tag `<script>` di HTML
3. Tempel (paste) ke `script.js`
4. Hapus kode JavaScript dari HTML (termasuk tag `<script>` yang lama)
5. Tambahkan tag baru di akhir `<body>` di HTML:

```html
<script src="script.js"></script>
```

### Kenapa Harus di Akhir `<body>`?
Agar HTML selesai dimuat dulu sebelum JavaScript berjalan. Bayangkan kamu harus **menyiapkan panggung dulu** sebelum pertunjukan dimulai.

![Gambar: External Script vs Inline Script](./images/03-external-script.jpg)

---

## BAGIAN 8: Linking — Menghubungkan JS ke HTML

### Apa yang terjadi?
Instruktur menjelaskan cara menghubungkan file `script.js` ke `index.html`.

### Kode di HTML:
```html
<script src="script.js"></script>
```

### Poin Penting:
1. File `script.js` harus berada di **folder yang sama** dengan `index.html`
2. Nama file harus **ditulis tepat** — `script.js` bukan `Script.js` atau `script.JS`
3. Pastikan tidak ada error di kode JavaScript
4. Setelah disave, reload browser → Popup dan console.log harus muncul lagi

### Troubleshooting (Kalau Tidak Jalan):
| Masalah | Solusi |
|---|---|
| Popup tidak muncul | Cek apakah `src="script.js"` sudah benar |
| Error di console | Cek apakah nama file sama persis |
| Tidak ada output | Pastikan file `.js` di folder yang sama dengan `.html` |
| Kode error | Bandingkan dengan folder `final/` |

![Gambar: Struktur File yang Benar](./images/03-struktur-file.jpg)

---

## RINGKASAN AKHIR

### Alur Kerja Menulis JavaScript:
```
1. Tulis kode di file script.js (di VS Code)
2. Hubungkan script.js ke index.html dengan <script src="script.js"></script>
3. Buka index.html di browser
4. JavaScript otomatis berjalan!
5. Gunakan console.log() untuk melihat hasil di console browser
```

### Konsep-Konsep Kunci:
1. **GitHub** = Tempat menyimpan dan mendownload kode
2. **VS Code** = Aplikasi untuk menulis kode
3. **Tag `<script>`** = Tempat menulis/link JavaScript di HTML
4. **Inline Script** = JS di dalam HTML (kurang rapi)
5. **External Script** = JS di file terpisah (lebih rapi, best practice!)
6. **`console.log()`** = Cara mencetak hasil ke console browser
7. **`src` attribute** = Cara HTML menemukan file JavaScript
8. **Separation of Concerns** = Pisahkan tampilan (HTML) dari logika (JS)

### Visual: Seluruh Alur Kerja

```
+-------------------+      +-------------------+      +-------------------+
|   VS Code         |      |   File System     |      |   Browser         |
|                   |      |                   |      |                   |
|  script.js ----|  |      |  /starter/        |  |   |  Chrome:         |
|                |--+------|  ├── index.html   |--+---|  └─ index.html   |
|  index.html ---|  |      |  └── script.js    |      |                   |
|                   |      |                   |      |  Console:        |
|  Tulis kode di    |      |  File disimpan di |      |  → Hasil log     |
|  sini             |      |  sini             |      |  → Error info    |
+-------------------+      +-------------------+      +-------------------+
       ↑                          ↑                          ↑
   Kamu ngetik              File tersimpan             Kode berjalan
   di sini                  di sini                    di sini
```
