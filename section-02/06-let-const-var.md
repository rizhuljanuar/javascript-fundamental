# Tiga Cara Deklarasi Variabel: let, const, dan var

> Transkrip ini menjelaskan **3 cara mendeklarasikan variabel** di JavaScript: **let**, **const**, dan **var**. Bayangkan kamu sedang belajar memilih jenis "kotak penyimpanan" yang tepat — tiap kotak punya aturan berbeda tentang boleh atau tidaknya isinya diganti.

---

## BAGIAN 1: Pengenalan — Ada 3 Cara Bikin Variabel

### Apa yang terjadi?
Instruktur membuka topik baru: selama ini kita cuma pakai `let` untuk bikin variabel. Ternyata ada 2 cara lagi: `const` dan `var`.

### Istilah Teknis:
- **Deklarasi variabel** = Proses "membuat" variabel baru. Bayangkan seperti **membeli kotak baru** dan memberinya nama.
- **Keyword** = Kata kunci khusus JavaScript (`let`, `const`, `var`) yang dipakai untuk bikin variabel. Bayangkan seperti **stiker label** di kotak yang menentukan aturan kotak tersebut.
- **ES6** = Versi besar update JavaScript tahun 2015. `let` dan `const` baru muncul di sini. Bayangkan seperti **iPhone generasi baru** yang punya fitur-fitur yang lebih baik.
- **var** = Cara lama bikin variabel (sebelum ES6). Bayangkan seperti **handphone jadul** — memang masih bisa dipakai, tapi kurang fitur keamanan.

### Visual:
```
CARA DEKLARASI VARIABEL di JavaScript
├── let   → Modern (ES6) → Bisa diubah
├── const → Modern (ES6) → TIDAK bisa diubah
└── var   → Lama         → Bisa diubah, tapi JANGAN dipakai!
```

> **Analogi**: Bayangkan kamu mau menyimpan barang. Kamu bisa pilih 3 jenis kotak: (1) kotak biasa yang bisa dibuka-tutup, (2) kotak yang dikunci permanen, (3) kotak tua yang rusak. Kitai akan belajar mana yang terbaik!

![Gambar: Tiga Cara Deklarasi Variabel](./images/06-tiga-cara-deklarasi.jpg)

---

## BAGIAN 2: let — Variabel yang Bisa Diubah (Mutable)

### Apa yang terjadi?
Instruktur menjelaskan bahwa `let` dipakai untuk variabel yang **nilainya bisa berubah** selama program berjalan. Contohnya: umur seseorang. Awalnya 30, lalu berubah jadi 31 saat ulang tahun.

### Istilah Teknis:
- **Reassign** = Mengisi ulang variabel dengan nilai baru. Bayangkan seperti **menghapus tulisan di papan tulis** dan menulis yang baru.
- **Mutate** = Mengubah isi variabel. Istilah lain dari reassign. Bayangkan seperti **mengganti isi gelas** — tadinya air putih, diganti jadi air teh.
- **Deklarasi variabel kosong** = Membuat variabel tanpa mengisi nilainya dulu. Bayangkan seperti **menyiapkan kotak kosong**, nanti baru diisi saat sudah tahu isinya.

### Contoh Kode:

```javascript
// let = variabel yang BISA diubah

let age = 30;        // Awalnya umur 30
age = 31;            // Berubah jadi 31 (reassign/mutate)

// Bisa juga deklarasi kosong dulu
let year;            // Kotak kosong, belum diisi
year = 1991;         // Diisi nanti
```

### Poin Penting:
- `let` itu untuk variabel yang **BISA berubah** selama program jalan
- Kamu bisa deklarasi dulu tanpa nilai (kosong), lalu isi nanti
- Istilah "reassign" dan "mutate" artinya sama: **mengubah isi variabel**
- Pakai `let` hanya kalau kamu **yakin** nilainya perlu berubah

> **Analogi Sederhana**: `let` itu seperti **papan tulis**. Kamu tulis "30", lalu hapus dan ganti jadi "31". Bebas diubah-ubah sesuai kebutuhan!

![Gambar: let - Variabel Mutable](./images/06-let-mutable.jpg)

---

## BAGIAN 3: const — Variabel yang Tidak Bisa Diubah (Immutable)

### Apa yang terjadi?
Instruktur menunjukkan `const` — cara bikin variabel yang **nilainya TIDAK BISA diubah** sama sekali. Contoh sempurna: tahun lahir. Seseorang yang lahir tahun 1991, tahun lahirnya tidak akan pernah berubah.

Saat instruktur mencoba mengubah `const birthYear = 1991` menjadi `1990`, JavaScript menampilkan **error** (TypeError). Dan kalau kita coba bikin `const` tanpa nilai awal, juga error.

### Istilah Teknis:
- **const** = Keyword untuk bikin variabel yang tidak bisa di-reassign. Bayangkan seperti **batu prasasti** — sekali diukir, tidak bisa diubah lagi.
- **Immutable** = Tidak bisa diubah. Lawan dari "mutable". Bayangkan seperti **lukisan di dinding** — sudah jadi, tidak bisa dicat ulang.
- **TypeError** = Jenis error di JavaScript yang terjadi saat kamu melakukan sesuatu yang tidak diperbolehkan (seperti mengubah const). Bayangkan seperti **alarm** yang berbunyi saat kamu mencoba melanggar aturan.
- **Missing initializer** = Error yang muncul kalau `const` dibuat tanpa nilai awal. Bayangkan seperti **harus mengisi formulir lengkap** — tidak boleh ada yang dikosongkan.

### Contoh Kode:

```javascript
// const = variabel yang TIDAK BISA diubah

const birthYear = 1991;     // Tahun lahir = 1991, tidak bisa berubah
// birthYear = 1990;        // ERROR! TypeError: Assignment to constant variable

// const TIDAK BOLEH kosong
// const year;              // ERROR! Missing initializer in const declaration
```

### Poin Penting:
- `const` bikin variabel yang **TIDAK BISA di-reassign** sama sekali
- `const` **HARUS punya nilai awal** saat dibuat — tidak boleh kosong
- Istilah "immutable" = tidak bisa diubah
- Contoh sempurna: tahun lahir (1991) tidak akan pernah berubah
- Lawan dengan `let` (mutable = bisa diubah) seperti umur (30 jadi 31)

> **Analogi Sederhana**: `const` itu seperti **tato permanen**. Sekalan diukir "1991" di kulitmu, tidak bisa dihapus atau diganti! Kalau kamu paksa ubah, komputer akan menolak dan kasih error.

![Gambar: const - Variabel Immutable](./images/06-const-immutable.jpg)

---

## BAGIAN 4: Best Practice — const Secara Default!

### Apa yang terjadi?
Instruktur memberikan saran penting: **selalu gunakan `const` secara default**, dan hanya gunakan `let` kalau kamu benar-benar yakin variabelnya perlu berubah.

### Istilah Teknis:
- **Best Practice** = Cara terbaik/cara yang disarankan. Bayangkan seperti **tips dari chef bintang 3** — ikuti tipsnya, hasil masakanmu jadi lebih bagus.
- **Clean code** = Kode yang bersih dan rapi. Bayangkan seperti **kamar tidur rapi** — mudah dilihat, mudah dicari, tidak berantakan.
- **Bug** = Kesalahan/error di kode program. Bayangkan seperti **kecoak di dapur** — bikin masalah dan susah dilacak asalnya.

### Poin Penting:
- **Pakai `const` sebagai DEFAULT** (utamakan selalu)
- Pakai `let` hanya kalau **yakin** nilainya perlu berubah
- Alasannya: semakin sedikit variabel yang berubah = semakin sedikit potensi bug
- Mengubah variabel = memperbesar risiko error/bug
- Jadi: lebih baik "kunci" variabel dengan `const` daripada dibuat bisa berubah dengan `let`

> **Analogi Sederhana**: Bayangkan kamu punya banyak uang di dompet. Kalau uangnya dikunci di brankas (const), aman dan tidak hilang. Kalau uangnya ditaruh di meja terbuka (let), bisa saja berubah atau hilang tanpa disadari. Lebih aman dikunci, kan?

---

## BAGIAN 5: var — Cara Lama yang Harus Dihindari

### Apa yang terjadi?
Instruktur memperkenalkan `var` — cara lama bikin variabel sebelum ES6. Di luar tampak mirip `let` (bisa di-reassign), tapi **di bawah permukaan mereka SANGAT berbeda**.

### Istilah Teknis:
- **var** = Cara lama mendeklarasikan variabel sebelum ES6. Bayangkan seperti **telepon rumah jadul** — memang bisa dipakai, tapi jauh lebih primitif dibanding smartphone.
- **Block-scoped** (`let` dan `const`) = Variabel hanya hidup di dalam blok kode `{ }` tempat ia dibuat. Bayangkan seperti **ruangan khusus** — barang di dalam hanya ada di ruangan itu.
- **Function-scoped** (`var`) = Variabel hidup di seluruh fungsi tempat ia dibuat, bisa "bocor" ke luar blok. Bayangkan seperti **air yang merembes** — bisa keluar dari wadahnya dan mengotori tempat lain.
- **Legacy** = Warisan dari masa lalu. Kode lama yang masih ada tapi sudah tidak disarankan. Bayangkan seperti **buku resep nenek** — masih bisa dipakai, tapi ada cara modern yang lebih baik.

### Contoh Kode:

```javascript
// var = cara LAMA, JANGAN DIPAKAI!

var job = "programmer";    // Bisa di-reassign seperti let
job = "teacher";           // Tidak error, tapi...

// DI PERMUKAAN: tampak sama seperti let
// DI DALAM: SANGAT BERBEDA!
// var = function-scoped (bisa bocor ke luar blok)
// let = block-scoped (aman, terbatas di bloknya)
```

### Poin Penting:
- `var` adalah cara **LAMA** sebelum ES6 (sebelum 2015)
- Di luar tampak mirip `let`, tapi **di bawah permukaan SANGAT berbeda**
- `var` itu **function-scoped** vs `let` yang **block-scoped**
- Detail perbedaan scope akan dibahas di Section 7
- **JANGAN PERNAH pakai `var`!** Pahami cara kerjanya untuk baca kode lama saja

> **Analogi Sederhana**: `var` itu seperti **mobil tanpa rem tangan**. Memang bisa jalan dan kemungkinan besar aman, tapi ada skenario berbahaya dimana mobil bisa meluncur sendiri. `let` dan `const` itu mobil modern yang sudah punya rem tangan — jauh lebih aman!

![Gambar: var - Cara Lama](./images/06-var-legacy.jpg)

---

## BAGIAN 6: Variabel Tanpa Keyword — IDE BURUK!

### Apa yang terjadi?
Instruktur menunjukkan bahwa sebenarnya kita bisa bikin variabel tanpa keyword sama sekali. Tapi ini **ide yang sangat buruk** karena variabelnya malah jadi "property di global object", bukan variabel di scope yang benar.

### Istilah Teknis:
- **Undeclared variable** = Variabel yang dibuat tanpa `let`, `const`, atau `var`. Bayangkan seperti **numpang tanpa izin** di rumah orang — memang bisa, tapi bisa bikin masalah.
- **Global object** = Object utama di JavaScript (di browser namanya `window`). Variabel tanpa keyword jadi "milik" object ini. Bayangkan seperti **halaman depan kompleks** — semua orang bisa akses, bisa bentrok.
- **Scope** = Area dimana variabel hidup dan bisa diakses. Bayangkan seperti **zona atau wilayah** — variabel yang dibuat di zona A, tidak selalu bisa dilihat dari zona B.

### Contoh Kode:

```javascript
// TANPA keyword = SANGAT BURUK!

lastName = "Schmedtmann";     // Tidak pakai let/const/var
console.log(lastName);        // Memang bisa jalan...

// TAPI: ini bukan bikin variabel yang benar!
// Ini bikin property di global object
// Bisa bikin bug yang SUSAH dicari!

// SELALU deklarasi variabel dengan benar:
let lastName = "Schmedtmann";       // Benar!
const firstName = "Jonas";          // Benar!
```

### Poin Penting:
- Bisa bikin variabel tanpa keyword, tapi **JANGAN PERNAH** lakukan ini
- Ini tidak bikin variabel di scope yang benar
- Malah bikin property di **global object** (belum kita pelajari detailnya)
- Selalu gunakan `let`, `const`, atau (kalau terpaksa baca kode lama) `var`
- Intinya: **selalu deklarasi variabel dengan benar!**

> **Analogi Sederhana**: Bikin variabel tanpa keyword itu seperti **menaruh barang di tengah jalan raya**. Memang bisa dilihat semua orang, tapi sangat berbahaya! Bisa ditabrak, dicuri, atau bikin kecelakaan. Jauh lebih aman taruh di kotak yang benar (let/const).

![Gambar: Variabel Tanpa Keyword](./images/06-undeclared-variable.jpg)

---

## BAGIAN 7: Ringkasan dan Kesimpulan

### Gambaran Besar Seluruh Topik:

| Keyword | Bisa Diubah? | Bisa Kosong? | Tahun | Status |
|---------|-------------|--------------|-------|--------|
| `let`   | YA          | YA           | ES6 (2015) | AMAN dipakai |
| `const` | TIDAK       | TIDAK        | ES6 (2015) | AMAN dipakai |
| `var`   | YA          | YA           | Sejak awal | JANGAN dipakai! |
| (tanpa keyword) | - | - | - | JANGAN dilakukan! |

### Cara Memilih (Decision Guide):

```
Perlu bikin variabel baru?
│
├── Nilainya perlu berubah nanti?
│   ├── YA  → Gunakan let
│   └── TIDAK → Gunakan const
│
└── JANGAN PERNAH:
    ├── Jangan pakai var
    └── Jangan bikin variabel tanpa keyword
```

### Aturan Emas:
> **const secara DEFAULT, let hanya kalau yakin perlu berubah. JANGAN PERNAH pakai var atau variabel tanpa keyword!**

### Istilah-Istilah yang Dipelajari:

| Istilah | Arti | Analogi |
|---------|------|---------|
| **Deklarasi** | Membuat variabel baru | Membeli kotak baru |
| **Reassign** | Mengisi ulang variabel | Hapus tulisan di papan tulis, tulis baru |
| **Mutate** | Mengubah isi variabel | Ganti isi gelas |
| **Mutable** | Bisa diubah | Papan tulis |
| **Immutable** | Tidak bisa diubah | Batu prasasti |
| **ES6** | Update besar JavaScript 2015 | iPhone generasi baru |
| **Scope** | Area hidup variabel | Zona/wilayah |
| **Block-scoped** | Terbatas di blok `{ }` | Ruangan khusus |
| **Function-scoped** | Terbatas di fungsi | Air yang bisa merembes |
| **Bug** | Kesalahan di kode | Kecoak di dapur |
| **TypeError** | Error karena operasi tidak valid | Alarm yang berbunyi |
| **Global object** | Object utama JavaScript | Halaman depan kompleks |
| **Legacy** | Warisan dari masa lalu | Buku resep nenek |

![Gambar: Ringkasan Variabel](./images/06-ringkasan-variabel.jpg)

---

## Referensi Tambahan (dari MDN Web Docs)

Menurut dokumentasi resmi MDN:

1. **`let` mendeklarasikan variabel block-scoped** yang bisa di-reassign. Variabel `let` berada di **Temporal Dead Zone (TDZ)** dari awal blok sampai deklarasi dieksekusi — artinya tidak bisa diakses sebelum deklarasi.

```javascript
console.log(foo); // ReferenceError! Belum bisa diakses
let foo = 2;      // Baru bisa diakses setelah baris ini
```

2. **`const` mendeklarasikan variabel block-scoped** yang tidak bisa di-reassign. Tapi perhatikan: kalau `const` berisi **object**, **property di dalam object masih bisa diubah**!

```javascript
const MY_OBJECT = { key: "value" };
// MY_OBJECT = {};              // ERROR! Tidak bisa reassign
MY_OBJECT.key = "otherValue";   // TAPI INI BOLEH! Property bisa diubah
```

3. **`var` mendeklarasikan variabel function-scoped** yang di-hoisting (diangkat ke atas). Ini bisa bikin bug yang tidak terduga.

```javascript
// var: variabel SAMA di dalam blok
var x = 1;
{
  var x = 2; // Ini variabel x yang SAMA! (bukan variabel baru)
}
console.log(x); // 2 (terpengaruh!)

// let: variabel BERBEDA di dalam blok
let y = 1;
{
  let y = 2; // Ini variabel y yang BERBEDA
}
console.log(y); // 1 (tidak terpengaruh!)
```

> Catatan: Detail tentang scope, hoisting, dan TDZ akan dibahas lebih mendalam di Section 7. Yang penting sekarang: **pahami dasarnya dan biasakan pakai `const` sebagai default!**

---

*Bagian ini merupakan penjelasan dari Section 1 tentang Variable Declarations (let, const, var). Topik selanjutnya: **Operators di JavaScript**.*
