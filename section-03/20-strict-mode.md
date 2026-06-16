# Strict Mode di JavaScript

> Transkrip ini menjelaskan **Strict Mode** — mode khusus di JavaScript yang bikin kita nulis kode lebih **aman** dan terhindar dari **bug accidental** (kesalahan nggak sengaja). Strict mode bekerja dengan 2 cara: **melarang** hal berbahaya dan **menampilkan error** yang biasanya senyap (silent fail). Sejak ES5 (2009), strict mode bisa diaktifkan dengan `"use strict";` di baris pertama script.

---

## BAGIAN 1: Apa Itu Strict Mode dan Cara Aktifkan?

### Apa yang terjadi?
Instruktur memulai section baru dan mengenalkan **strict mode** — mode yang wajib diaktifkan di awal setiap script untuk menulis kode yang lebih aman.

### Istilah Teknis:
- **Strict Mode** = Mode khusus JavaScript yang membuat aturan lebih **ketat**. Bayangkan **satpam ketat** di gedung — dia larang hal-hal berbahaya dan langsung teriak kalau ada masalah, bukan diam saja.
- **`"use strict";`** = Perintah untuk mengaktifkan strict mode. Taruh di **baris pertama** script. Bayangkan **tanda "Masuk Wajib Pakai Helm"** — kalau mau masuk area ini, kamu wajib patuhin aturannya.

### Cara Aktifkan:

```javascript
"use strict";   // <-- BARIS PERTAMA! Taruh di sini!

// Semua kode di bawah ini sekarang dalam strict mode
// Lebih aman, lebih ketat, lebih baik!
```

### Aturan Penempatan:
- **WAJIB** di baris pertama script (sebelum kode apapun)
- **Comment diperbolehkan** di atasnya (karena JavaScript abaikan comment)
- **Kode TIDAK boleh** di atasnya — kalau ada, strict mode **tidak aktif**
- Bisa diaktifkan per function, tapi **sebaiknya** di seluruh script

### Poin Penting:
- Strict mode bikin kode lebih **secure** (aman)
- Aktifkan dengan `"use strict";` di **baris pertama**
- Setiap script di kursus ini ke depan akan pakai strict mode
- **Kamu juga harus** selalu pakai strict mode di script kamu!

> **Analogi Sederhana**: Bayangkan kamu mau masuk gedung kantor. Biasanya, satpam nggak ada — orang bisa masuk seenaknya, bawa barang apapun, nggak ada yang ngecek. Itu JavaScript **tanpa strict mode**. Nah, strict mode itu seperti **pasang satpam ketat** di depan gedung: semua orang harus punya ID, nggak boleh bawa barang berbahaya, dan kalau ada masalah langsung dikasih tau. Lebih repot sedikit, tapi **jauh lebih aman**!

![Gambar: Apa Itu Strict Mode](./images/20-apa-itu-strict-mode.jpg)

---

## BAGIAN 2: Demo Bug — Typo Nama Variabel

### Apa yang terjadi?
Instruktur mendemonstrasikan **bug nyata** yang bisa terjadi tanpa strict mode. Dia sengaja bikin **typo** di nama variabel (lupa huruf "s") dan menunjukkan bagaimana strict mode membantu menemukan error ini.

### Istilah Teknis:
- **Silent Fail** = JavaScript **gagal diam-diam** tanpa kasih tau kamu. Bayangkan kamu kirim surat, tapi alamatnya salah — suratnya nggak sampe, tapi pengirim **nggak pernah dikasih tau** kalau surat gagal. Itu silent fail!
- **Typo Bug** = Bug yang terjadi karena salah ketik nama variabel. Sangat umum terjadi, terutama di nama variabel yang panjang.

### Kode dengan Bug:

```javascript
"use strict";   // strict mode AKTIF

const hasDriversLicense = false;   // nama BENAR (ada 's')
const passTest = true;

if (passTest) {
  hasDriverLicense = true;   // ❌ TYPO! Kurang huruf 's'!
  // Tanpa strict mode: bikin variabel BARU (bukan yang asli)
  // Dengan strict mode: ERROR terlihat!
}

if (hasDriversLicense) {   // nama BENAR (ada 's')
  console.log("I can drive");
}
```

### Tanpa Strict Mode — Bug Senyap:

```
Output: (kosong, tidak ada output sama sekali!)
Tidak ada error message.
```

**Kenapa?** Karena:
1. `hasDriverLicense` (tanpa 's') dianggap **variabel baru** oleh JavaScript
2. Variabel asli `hasDriversLicense` (dengan 's') tetap `false`
3. Jadi `if (hasDriversLicense)` = `false` → `console.log` tidak jalan
4. **Tidak ada error message** — JavaScript gagal diam-diam!

### Dengan Strict Mode — Error Terlihat:

```
Output: ReferenceError: hasDriverLicense is not defined
```

**Kenapa bagus?** Karena:
1. Strict mode **langsung kasih tau** ada variabel yang tidak didefinisikan
2. Kita bisa lihat: "Oh! hasDriverLicense tidak ada — kurang huruf 's'!"
3. Bug bisa langsung diperbaiki, bukan nyari berjam-jam!

### Poin Penting:
- **Typo** di nama variabel itu bug yang **sangat umum**
- Tanpa strict mode: JavaScript **gagal diam-diam** (silent fail)
- Dengan strict mode: **error message muncul**, bug langsung ketahuan
- Ini contoh nyata kenapa strict mode itu **sangat berguna**

> **Analogi Sederhana**: Bayangkan kamu mau transfer uang ke rekening "Budi Santoso". Tapi kamu salah ketik jadi "Budi Santo" (kurang "so"). Tanpa strict mode (tanpa verifikasi), bank transfer ke orang salah — uang hilang, nggak ada yang kasih tau. Dengan strict mode (ada verifikasi), bank bilang: "Nama rekening 'Budi Santo' tidak ditemukan!" — kamu langsung sadar salah ketik dan bisa perbaiki!

![Gambar: Contoh Bug Typo](./images/20-contoh-bug-typo.jpg)

---

## BAGIAN 3: Dua Manfaat Utama Strict Mode

### Apa yang terjadi?
Instruktur merangkum bahwa strict mode bekerja dengan **2 cara utama**: melarang hal berbahaya, dan menampilkan error yang biasanya senyap.

### Istilah Teknis:
- **Forbid (Larang)** = Strict mode **melarang** hal-hal yang berbahaya atau rentan bug. Seperti rambu "DILARANG MASUK" — kamu nggak boleh lewat, titik.
- **Visible Errors** = Strict mode bikin error yang biasanya **tersembunyi** jadi **terlihat**. Seperti alarm kebakaran — kalau ada masalah, bunyi keras, bukan diam saja.

### Manfaat 1: Forbid (Melarang Hal Berbahaya)

Strict mode **melarang** kita melakukan hal-hal seperti:
- Membuat variabel tanpa `let`, `const`, atau `var`
- Menggunakan kata yang di-reserve (seperti `interface`, `private`)
- Menghapus properti yang tidak boleh dihapus
- Duplikasi nama parameter di function
- Dan masih banyak lagi...

### Manfaat 2: Show Errors (Tampilkan Error Senyap)

| Situasi | Tanpa Strict Mode | Dengan Strict Mode |
|---------|-------------------|---------------------|
| Typo nama variabel | Gagal diam-diam | **ERROR muncul!** |
| Assign ke variabel belum dideklarasi | Bikin variabel global | **ERROR muncul!** |
| Tulis ke properti read-only | Gagal diam-diam | **ERROR muncul!** |

### Poin Penting:
- Strict mode bekerja dengan **2 cara**: forbid + show errors
- **Forbid** = cegah kamu nulis kode berbahaya
- **Show errors** = kasih tau kalau ada masalah (bukan diam saja)
- Kombinasi keduanya bikin kode **jauh lebih aman** dari bug

> **Analogi Sederhana**: Bayangkan kamu kerja di dapur restoran. **Forbid** = aturan "Dilarang pakai tangan koseng makanan" — ada tanda larangannya, nggak boleh dilanggar. **Show errors** = ada timer alarm yang bunyi kalau makanan gosong — biasanya makanan bisa gosong tanpa kamu sadar, tapi alarm langsung kasih tau!

![Gambar: Dua Manfaat Strict Mode](./images/20-dua-manfaat-strict-mode.jpg)

---

## BAGIAN 4: Reserved Words — Kata yang Dilarang

### Apa yang terjadi?
Instruktur menjelaskan fitur lain strict mode: **reserved words** — kata-kata yang **dilarang** dipakai sebagai nama variabel karena disimpan untuk fitur JavaScript di masa depan.

### Istilah Teknis:
- **Reserved Words** = Kata yang **dipesan** oleh JavaScript dan tidak boleh dipakai sebagai nama variabel. Bayangkan **kursi yang dipesan** di bioskop — kamu nggak boleh duduk di sana karena sudah dipesan untuk orang lain.

### Contoh Reserved Words di Strict Mode:

```javascript
"use strict";

const interface = 10;    // ❌ ERROR! Unexpected strict mode reserved word
const private = 5;       // ❌ ERROR! Unexpected strict mode reserved word
const implements = 7;    // ❌ ERROR! Unexpected strict mode reserved word
const package = 3;       // ❌ ERROR! Unexpected strict mode reserved word
```

### Kenapa Dilarang?

- **`private`** → Akan dipakai untuk **private fields** di class (fitur ES2022!)
- **`interface`** → Disiapkan untuk fitur **interface** yang mungkin datang
- **`implements`** → Cadangan untuk fitur OOP di masa depan
- **`package`** → Cadangan untuk sistem modul

### Ini Sama Seperti Aturan yang Sudah Ada:

```javascript
// Kata-kata ini SUDAH dilarang sejak lama (bukan cuma strict mode):
const if = 5;        // ❌ ERROR! if sudah dipakai untuk if-statement
const for = 5;       // ❌ ERROR! for sudah dipakai untuk for-loop
const function = 5;  // ❌ ERROR! function sudah dipakai untuk deklarasi function
```

### Poin Penting:
- Strict mode menambahkan **daftar kata yang dilarang** untuk nama variabel
- Kata-kata ini disimpan untuk **fitur JavaScript masa depan**
- Ini logika yang sama seperti `if`, `for`, `function` yang sudah dilarang
- Dilarang **sekarang** supaya tidak konflik **nanti** saat fitur baru ditambahkan

> **Analogi Sederhana**: Bayangkan kamu mau daftarkan nama toko. Kamu mau namain "Bank Indonesia" — ditolak! Karena nama itu sudah **dipakai** (reserved) untuk bank asli. Sama seperti `private` di JavaScript — namanya sudah **dipesan** untuk fitur baru, jadi kamu nggak boleh pakai untuk variabelmu.

![Gambar: Reserved Words](./images/20-reserved-words.jpg)

---

## BAGIAN 5: Hal-Hal Lain yang Diubah Strict Mode

### Apa yang terjadi?
Instruktur menyebutkan bahwa strict mode juga mengubah banyak hal lain yang belum kita pelajari (functions, objects, dll). Dia akan menjelaskannya saat materinya tiba.

### Hal-Hal yang Juga Dipengaruhi Strict Mode:

| Topik | Perubahan Strict Mode | Dibahas Kapan? |
|-------|----------------------|----------------|
| **Functions** | Aturan lebih ketat tentang `this`, parameter, dll | Saat materi functions |
| **Objects** | Properti read-only benar-benar read-only | Saat materi objects |
| **Primitives** | Nggak boleh set properti di primitive values | Saat materi primitives |
| **Duplikasi parameter** | Nggak boleh param ganda di function | Saat materi functions |
| **Delete** | Nggak boleh hapus properti yang tidak bisa dihapus | Saat materi objects |

### Poin Penting:
- Strict mode mengubah **banyak aspek** JavaScript, bukan cuma variabel
- Perubahan ini akan dibahas **saat materinya tiba**
- Setiap penjelasan ke depan **mengasumsikan strict mode aktif**
- **Selalu** pakai `"use strict";` di awal setiap script

> **Analogi Sederhana**: Bayangkan ada peraturan baru sekolah: "Semua siswa wajib pakai seragam." Peraturan ini ngaruh ke banyak hal — sepatu, baju, dasi, topi — tapi kamu nggak perlu hafal semuanya sekaligus. Nanti kalau ada kegiatan yang butuh sepatu, baru dibahas aturan sepatunya. Sama seperti strict mode — banyak yang diatur, tapi dibahas bertahap sesuai materinya.

---

## BAGIAN 6: Ringkasan — Cheat Sheet Strict Mode

### Cheat Sheet:

```
Cara aktifkan:  "use strict";    // BARIS PERTAMA script!

Manfaat:
  1. Forbid (larang) hal berbahaya
  2. Show errors (tampilkan error senyap)
  3. Reserve words untuk fitur masa depan
  4. Bantu hindari bug accidental

Aturan:
  - use strict harus BARIS PERTAMA
  - Comment boleh di atasnya, kode tidak
  - Aktifkan untuk seluruh script (bukan per function)

Reserved words:
  - interface, private, implements, package
  - Sama seperti if, for, function yang sudah dilarang
```

### Poin-Poin Penting dari Seluruh Transkrip:

1. **Strict mode** = mode yang bikin kode lebih **aman** dan **secure**
2. Aktifkan dengan **`"use strict";`** di **baris pertama** setiap script
3. Manfaat 1: **Forbid** — larang hal berbahaya (variabel tanpa deklarasi, dll)
4. Manfaat 2: **Show errors** — tampilkan error yang biasanya **senyap**
5. **Typo bug** bisa dicegah — strict mode langsung kasih tau kalau variabel salah
6. **Reserved words** (`interface`, `private`, dll) dilarang untuk nama variabel
7. Strict mode juga mengubah **functions, objects, primitives** (dibahas nanti)
8. **Selalu pakai** strict mode di setiap script — ini kebiasaan yang **wajib**!

> **Analogi Terakhir**: Strict mode itu seperti **sabuk pengaman** di mobil. Memang bisa nyetir tanpa sabuk pengaman (tanpa strict mode), tapi jauh lebih aman kalau pakai. Sabuk pengaman nggak menghalangi kamu nyetir — dia cuma **melindungi** kalau ada kecelakaan (bug). Jadi **selalu pakakan sabuk pengaman** (strict mode) sebelum mulai nyetir (coding)!

![Gambar: Analogi Satpam](./images/20-analogi-satpam.jpg)

![Gambar: Ringkasan Strict Mode](./images/20-ringkasan-strict-mode.jpg)
