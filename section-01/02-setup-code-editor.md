# Setup Code Editor (VS Code) - Panduan Lengkap untuk Pemula

> Transkrip ini tentang cara menginstall dan mengatur VS Code, code editor yang akan dipakai sepanjang kursus. Di bawah ini kita pecah jadi 8 bagian secara kronologis, dijelaskan pakai bahasa gampang banget.

---

## Gambaran Besar (Visual)

### Diagram Alur Setup VS Code:
![Alur Setup VS Code](./vscode-setup-flow.jpg)

### Anatomi Tampilan VS Code:
![Anatomi VS Code](./vscode-anatomy.jpg)

---

## Bagian 1: Apa Itu Code Editor & Kenapa VS Code?

### Apa yang dikatakan:
Sebelum menulis kode, kita butuh **code editor** - alat utama buat semua developer. Instruktur menyarankan **Visual Studio Code (VS Code)** karena ini code editor paling populer dan paling bagus saat ini, dan yang pasti **gratis**.

Ada alternatif lain kayak **Atom** atau **Brackets**, tapi instruktur sangat menyarankan pakai **VS Code yang sama** supaya mudah mengikuti kursus.

### Poin Penting:
- **Code editor** = alat utama untuk menulis kode
- **VS Code** adalah pilihan terbaik (gratis, populer, mudah dipakai)
- Pakai VS Code yang sama kayak instruktur biar gampang ngikutin
- Bekerja di **semua platform**: Mac, Windows, Linux

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **Code Editor** | Program buat nulis kode | Kayak buku tulis + pulpen buat nulis cerita - cuma ini khusus buat nulis kode komputer |
| **VS Code** | Nama code editor bikinan Microsoft | Kayak Microsoft Word, tapi buat nulis kode bukan surat |
| **Developer** | Orang yang bikin program/aplikasi | Kayak tukang bangunannya dunia digital |
| **Platform** | Jenis sistem operasi komputer | Kayak merk HP - ada Samsung, Apple, Xiaomi - komputer juga ada Mac, Windows, Linux |
| **Atom** | Code editor lain (alternatif) | Kayak merek pulpen lain - fungsinya sama, cuma beda merek |
| **Brackets** | Code editor lain (alternatif) | Merek pulpen lain lagi - yang ini spesial buat web design |

---

## Bagian 2: Download dan Install VS Code

### Apa yang dikatakan:
Download VS Code dari website resminya, pilih installer sesuai komputermu (Mac/Windows/Linux), terus install. Setelah selesai, balik ke video buat setting-setting bersama.

### Poin Penting:
- Download dari **code.visualstudio.com**
- Pilih versi yang sesuai komputermu
- Install seperti biasa (next-next-next aja)
- **Gratis** sepenuhnya!

### Langkah-langkah:
```
1. Buka browser
2. Kunjungi: code.visualstudio.com
3. Klik tombol "Download"
4. Pilih: Windows / Mac / Linux (sesuai komputer kamu)
5. Jalankan installer yang sudah didownload
6. Next → Next → Install → Finish
7. Buka VS Code
```

---

## Bagian 3: Install Tema Warna (Color Theme)

### Apa yang dikatakan:
Setelah buka VS Code, langkah pertama adalah mengatur **tema warna**. Tema = semua warna yang kamu lihat di layar, termasuk warna kode yang kamu tulis. Kamu bisa pakai tema bawaan, atau install tema baru.

Instruktur memakai **Monokai Pro** (tema berbayar tapi bisa dipakai gratis). Kalau mau yang gratis dan mirip, bisa pakai **Monokai Classic** yang sudah tersedia di VS Code.

### Poin Penting:
- **Tema** = pengaturan warna tampilan VS Code + warna kode
- Bisa pakai tema **bawaan** (sudah ada di VS Code)
- Monokai Pro = tema instruktur (bisa gratis, cuma ada pop-up)
- Monokai Classic = alternatif gratis yang mirip
- Tema nggak pengaruhi cara kerja kode, cuma pengaruhi **tampilan** aja

### Cara Ganti Tema:
```
Cara 1: Pakai tema bawaan
1. Klik ikon ⚙️ di kiri bawah
2. Pilih "Color Theme"
3. Coba-coba tema yang ada
4. Pilih yang paling suka

Cara 2: Install tema baru (Monokai Pro)
1. Klik tab "Extensions" (ikon kotak-kotak di kiri)
2. Ketik "Monokai Pro" di search
3. Klik "Install"
4. Klik "Set Color Theme"
5. Pilih Monokai Pro
```

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **Theme / Tema** | Warna-warni tampilan code editor | Kayak wallpaper HP - bikin tampilan jadi cantik, tapi nggak ngaruh ke fungsi |
| **Monokai Pro** | Nama tema warna yang dipakai instruktur | Kayak tema gelap di HP - warna latarnya item, teksnya warna-warni |
| **Extensions** | Tambahan fitur yang bisa di-install ke VS Code | Kayak stiker yang ditempel di buku tulis - bikin buku makin keren dan berguna |
| **Color Theme** | Pengaturan warna untuk kode yang ditulis | Kayak stabilo - kata kunci warna ungu, teks warna hijau, angka warna orange |

---

## Bagian 4: Ganti Ikon File (File Icon Theme)

### Apa yang dikatakan:
Selain tema warna utama, kita juga bisa ganti **ikon file**. Instruktur menyarankan pakai **Seti Icons** supaya tampilan VS Code kamu persis sama kayak di video.

### Poin Penting:
- **File Icon Theme** = gambar kecil yang mewakili tiap jenis file
- Seti Icons = pilihan instruktur
- Ini cuma soal **tampilan**, nggak ngaruh ke kode

### Cara Ganti Ikon:
```
1. Klik ⚙️ di kiri bawah
2. Pilih "File Icon Theme"
3. Pilih "Seti (Visual Studio Code)"
```

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **File Icon** | Gambar kecil di samping nama file | Kayak logo app di HP - Instagram ada logo kamera, Spotify ada logo hijau |
| **Seti Icons** | Satu set ikon file yang khusus | Kayak emoji pack - kumpulan gambar kecil yang seragam gayanya |

---

## Bagian 5: Setting - Auto Save (Simpan Otomatis)

### Apa yang dikatakan:
Setting pertama yang HARUS diubah adalah **Auto Save**. Set ke **"onFocusChange"** artinya setiap kali kamu pindah ke file lain atau klik di luar editor, file otomatis tersimpan. Jadi kamu nggak perlu tekan Ctrl+S terus-menerus.

### Poin Penting:
- **Auto Save = simpan otomatis** - file tersimpan sendiri tanpa kamu klik save
- Set ke **"onFocusChange"** = simpan saat pindah file/tab
- Sangat membantu supaya nggak lupa save
- Kalau setting ini nggak muncul, cari aja di **search bar** Settings

### Cara Setting:
```
1. Buka Settings: Ctrl+, (Windows/Linux) atau Cmd+, (Mac)
2. Cari "auto save" di search bar
3. Ubah "Files: Auto Save" jadi "onFocusChange"
```

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **Auto Save** | Simpan otomatis tanpa perlu tekan save | Kayak autosave di Google Docs - ngetik apa aja langsung tersimpan |
| **Focus Change** | Saat kamu pindah perhatian ke tempat lain | Kayak kamu pindah dari buku matematika ke buku bahasa - saat pindah, otomatis disimpan |
| **Settings** | Pengaturan-pengaturan VS Code | Kayak "Pengaturan" di HP - tempat ubah semua konfigurasi |

---

## Bagian 6: Setting - Format on Save (Rapiin Kode Otomatis)

### Apa yang dikatakan:
Setting kedua yang penting adalah **Format on Save**. Kalau dihidupkan, setiap kali file disimpan, kode akan otomatis **dirapihin** (diformat). Ini akan sangat berguna nanti setelah kita install **formatter** (Prettier) di section berikutnya.

### Poin Penting:
- **Format on Save** = kode otomatis rapi saat disimpan
- Harus dihidupkan **sekarang** walau belum ada efeknya
- Nanti setelah install formatter (Prettier), setting ini baru bekerja
- Jadi **siapkan dulu**, baru nanti dipakai

### Cara Setting:
```
1. Buka Settings: Ctrl+, atau Cmd+,
2. Cari "format on save"
3. Centang/hidupkan "Editor: Format On Save"
```

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **Format on Save** | Merapikan kode otomatis saat file disimpan | Kayak punya asisten yang merapikan meja kerjamu setiap kali kamu selesai pakai |
| **Formatter** | Program yang tugasnya merapikan kode | Kayak asisten yang merapikan naskah - mengatur spasi, indent, baris baru supaya rapi |
| **Prettier** | Nama formatter yang paling populer | Kayak merek "racun" (pembersih) paling terkenal - bikin semuanya bersih dan rapi |

---

## Bagian 7: Setting Lainnya (Opsional)

### Apa yang dikatakan:
Ada beberapa setting lain yang disebutkan tapi nggak terlalu penting sekarang:
- **Font Size** - ukuran huruf di editor (sesuaikan kenyamanan mata)
- **Multi Cursor Modifier** - cara pilih beberapa tempat sekaligus (alt atau ctrl+cmd)
- **Word Wrap** - teks panjang otomatis pindah baris baru

Ini baru akan dipakai nanti, jadi nggak usah khawatir sekarang.

### Poin Penting:
- Setting ini **opsional** dan baru penting nanti
- Font size bisa disesuaikan sesuai kenyamanan
- Multi cursor = edit banyak tempat sekaligus
- Word wrap = teks panjang nggak terpotong

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **Multi Cursor** | Bisa ngetik di beberapa tempat sekaligus | Kayak punya banyak tangan - ngetik di 3 tempat bersamaan |
| **Word Wrap** | Teks panjang otomatis pindah ke baris baru | Kayak di WhatsApp - pesan panjang otomatis turun ke baris berikutnya, nggak geser ke kanan terus |

---

## Bagian 8: Sistem Operasi & Google Chrome

### Apa yang dikatakan:
Instruktur memakai Mac, tapi **semuanya bekerja sama persis** di Windows dan Linux. Jangan salahkan OS kalau ada masalah!

Yang terakhir dan penting: install **Google Chrome** versi terbaru karena ini browser yang akan dipakai untuk **test kode JavaScript**. Chrome punya **Developer Tools** yang sangat bagus untuk debugging.

### Poin Penting:
- VS Code bekerja **sama saja** di Mac, Windows, Linux
- Kalau ada masalah, **bukan** karena beda OS
- **WAJIB** install Google Chrome versi terbaru
- Chrome akan dipakai untuk test/debug kode JavaScript

### Arti Istilah Teknis:
| Istilah | Arti Bayi | Analogi Sehari-hari |
|---------|-----------|---------------------|
| **Browser** | Program untuk membuka website | Kayak TV - alat buat "nonton" internet (Chrome, Firefox, Safari) |
| **Google Chrome** | Browser buatan Google | Kayap TV LED terbaik - paling jernih dan punya fitur paling lengkap |
| **Developer Tools (DevTools)** | Alat khusus buat developer di dalam browser | Kayap sinar-X - bisa lihat "isi dalam" website, cari error, dan test kode |
| **Debugging** | Proses mencari dan memperbaiki error di kode | Kayak jadi detektif - cari dimana salahnya, perbaiki, terus coba lagi |
| **F12** | Tombol shortcut buka Developer Tools | Kayak tombol rahasia - teken F12, langsung muncul alat-alat developer |

### Cara Buka DevTools di Chrome:
```
Windows/Linux: Tekan F12
Mac: Tekan Cmd + Option + J
Atau: Klik kanan → "Inspect"
```

---

## RINGKASAN - Cheat Sheet Setup VS Code

```
 1. DOWNLOAD  → code.visualstudio.com (gratis!)
 2. INSTALL   → Sesuai OS kamu (Mac/Windows/Linux)
 3. TEMA      → Monokai Pro atau Monokai Classic
 4. IKON      → Seti Icons
 5. AUTOSAVE  → Settings → "onFocusChange"
 6. FORMAT    → Settings → "Format on Save" = ON
 7. CHROME    → Install versi terbaru untuk test kode
 8. SIAP!     → Kamu sudah siap ngoding!
```

---

## Contoh Kode di VS Code (Bonus dari Referensi)

Berdasarkan dokumentasi resmi JavaScript (javascript.info) dan VS Code Docs:

### Struktur Kode JavaScript Dasar:
```javascript
const nama = "Budi";      // const = variabel yang nggak bisa diubah
let umur = 25;            // let = variabel yang bisa diubah

console.log(nama);        // nampilkan "Budi" di console
console.log(umur);        // nampilkan "25" di console
```

### Pengaturan VS Code (settings.json):
```json
{
  "files.autoSave": "onFocusChange",
  "editor.formatOnSave": true,
  "workbench.colorTheme": "Monokai Pro",
  "workbench.iconTheme": "vs-seti"
}
```

### Cara Test di Chrome:
1. Buka Chrome
2. Tekan **F12** (buka Developer Tools)
3. Klik tab **Console**
4. Ketik: `console.log("Halo Dunia!");`
5. Tekan Enter → muncul **"Halo Dunia!"**
6. Selamat! Kamu baru aja jalanin kode JavaScript pertama!

---

## Tips dari Referensi Resmi

> **Developer Console** (dari javascript.info): Kode sering banget mengandung error. Browser biasanya nggak nunjukin error ke pengguna, jadi developer butuh **Developer Tools** - alat yang powerful buat lihat error, cek kondisi aplikasi, dan jalanin JavaScript langsung. Chrome dan Firefox punya Developer Tools yang paling bagus.

> **Format on Save** (dari VS Code Docs): Setting `"editor.formatOnSave": true` memastikan gaya kode konsisten di seluruh project. Ini harus dipakai bareng formatter seperti Prettier (`"esbenp.prettier-vscode"`).

> **Developer Tools Chrome**: Buka dengan F12 atau Cmd+Opt+J. Tab Console adalah tempat error muncul (warna merah), dan kamu bisa jalanin kode JavaScript langsung di situ.

---

## Checklist Setup (Tandai Yang Sudah Selesai)

```
[ ] VS Code sudah di-install
[ ] Tema warna sudah dipilih (Monokai Pro / Classic)
[ ] Seti Icons sudah di-install
[ ] Auto Save sudah ON (onFocusChange)
[ ] Format on Save sudah ON
[ ] Google Chrome sudah di-install (versi terbaru)
[ ] Sudah coba buka Developer Tools di Chrome (F12)
[ ] SIAP NGODING! 🎯
```
