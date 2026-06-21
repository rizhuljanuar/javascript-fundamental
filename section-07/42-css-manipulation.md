# CSS Manipulation via JavaScript — Ubah Style dari Kode

> Transkrip ini tambah fitur visual saat menang: **background hijau** dan **angka rahasia jadi lebih lebar**. Konsep kunci: DOM tidak cuma berisi elemen/teks, tapi juga **CSS styles**. Kita bisa ubah style dari JavaScript lewat property **`.style`**. Aturan penting: nama property CSS multi-kata jadi **camelCase** (contoh: `background-color` -> `backgroundColor`), dan **nilai selalu string** (termasuk angka + unit, contoh `'30rem'`). Yang diubah adalah **inline style**, bukan file CSS. Dipecah jadi **5 bagian kronologis**.

---

## BAGIAN 1: Tujuan — Hijau Saat Menang, Angka Lebih Lebar

### Apa yang terjadi?
Saat user meneak benar, dua perubahan visual terjadi:
1. **Background seluruh halaman jadi hijau** - sinyal menang.
2. **Kotak angka rahasia jadi lebih lebar** - highlight angka yang ditebak.

Kedua perubahan ini diatur di **skenario "player wins"** (saat `guess === secretNumber`).

### Istilah Teknis:
- **CSS Styles** = Aturan tampilan elemen (warna, ukuran, posisi). Analoginya **cat dan hiasan rumah**.
- **DOM includes styles** = DOM tidak cuma elemen + teks, tapi juga style. Bayangkan **peta kota lengkap**: tidak cuma bangunan, tapi juga cat dindingnya.
- **Inline style** = Style yang ditulis langsung di atribut HTML `style="..."`. Analoginya **stiker yang ditempel langsung di baju**, bukan di lemari pakaian.

### Poin Penting:
- DOM bisa dimanipulasi style-nya, bukan cuma teks.
- Saat menang: background hijau + angka lebih lebar.
- Perubahan ini terjadi di skenario "player wins".
- Yang diubah: **inline style**, bukan file CSS.

![Diagram 1: Tujuan Visual](images/42-tujuan-visual.jpg)

---

## BAGIAN 2: Pilih Elemen Body — Background Halaman

### Apa yang terjadi?
Untuk ubah background seluruh halaman, kita harus pilih elemen **`<body>`** - bagian visible halaman web. Selector-nya bukan `.body` (titik untuk class), tapi langsung `body` (nama tag elemen). Sebab `<body>` itu **elemen unik**, hanya ada satu per halaman.

### Istilah Teknis:
- **`<body>` element** = Elemen HTML yang berisi seluruh konten visible halaman. Analoginya **lapisan dasar kanvas** sebelum kamu melukis.
- **Element selector (tanpa titik)** = Selector berdasarkan nama tag. `body` = pilih elemen `<body>`, `p` = pilih semua `<p>`. Berbeda dengan class selector yang pakai titik.
- **Unique element** = Elemen yang hanya ada satu per halaman (contoh: `<body>`, `<head>`). Tidak butuh class/id untuk unik.

### Kode:

```javascript
// Pilih elemen <body> (tanpa titik, karena ini element selector)
document.querySelector('body');
//                      ^^^^ element selector
```

### Poin Penting:
- Pilih `<body>` untuk ubah background halaman.
- Selector: `body` (nama tag), **bukan** `.body` (titik = class).
- `<body>` = elemen unik, hanya satu per halaman.
- `<body>` = seluruh konten visible halaman.

![Diagram 2: Pilih Body](images/42-pilih-body.jpg)

---

## BAGIAN 3: Property `.style` — Akses Style Elemen

### Apa yang terjadi?
Setelah elemen dipilih, akses property **`.style`** untuk dapat objek berisi semua style inline elemen itu. Lalu di objek `.style`, kita bisa set property CSS tertentu.

### Istilah Teknis:
- **`.style`** = Property di elemen DOM yang berisi objek style inline. Analoginya **remote control tampilan**: tiap tombol di remote = satu property CSS.
- **Style object** = Objek yang berisi semua property CSS sebagai key camelCase. Contoh: `style.backgroundColor`, `style.width`, `style.fontSize`.
- **CamelCase notation** = Format penulisan multi-kata: kata pertama huruf kecil, kata berikutnya huruf besar di awal. Contoh: `backgroundColor`, `fontSize`, `marginTop`. Analoginya **nama orang Barat**: "johnSmith" bukan "john smith".

### Perbandingan CSS vs JavaScript:

| CSS (file .css) | JavaScript (.style.X) |
|------------------|----------------------|
| `background-color` | `style.backgroundColor` |
| `font-size` | `style.fontSize` |
| `margin-top` | `style.marginTop` |
| `border-left-width` | `style.borderLeftWidth` |

### Aturan CamelCase:
- CSS: pakai **dash** (`-`) sebagai pemisah kata.
- JS: **hapus dash**, huruf pertama kata kedua jadi **kapital**.
- Tujuan: dash tidak valid sebagai nama property di JavaScript.

### Poin Penting:
- Akses `.style` di elemen untuk dapat objek style.
- Property CSS multi-kata jadi **camelCase** di JS.
- `background-color` -> `backgroundColor`.
- `font-size` -> `fontSize`.
- Dash tidak boleh di nama property JavaScript.

![Diagram 3: Property style](images/42-property-style.jpg)

---

## BAGIAN 4: Set Style — Nilai Harus String

### Apa yang terjadi!
Untuk set nilai style, pakai `=` (penugasan). **Nilai WAJIB string**, bahkan untuk angka. Contoh: `'30rem'` bukan `30`. Sebab nilai style = angka + unit (px, rem, %, dll). Kalau hanya angka tanpa unit, browser bingung pakai unit apa.

### Istilah Teknis:
- **String value** = Nilai dibungkus tanda kutip. `'30rem'` = string, `30` = number. Browser butuh string untuk style.
- **CSS unit** = Satuan ukuran: `px` (pixel), `rem` (relative em), `%` (persen), `em`, `vh`, `vw`. Analoginya **satuan ukuran di toko**: "1 kg", "1 liter", bukan cuma "1".
- **REM (root em)** = Unit ukuran relatif terhadap font size root (html). 1rem = font size default browser (biasanya 16px). Bayangkan **meteran yang ikut ukuran referensi utama**.
- **Hexadecimal color** = Format warna basis 16, contoh `#60b347` (hijau). Analoginya **kode cat di katalog**: bukan nama warna, tapi kode unik.
- **RGB** = Red Green Blue, format warna lain. Hex dan RGB bisa dipakai sama.

### Kode:

```javascript
// Background hijau saat menang
document.querySelector('body').style.backgroundColor = '#60b347';
//                                                 ^^^^^^^^^ string hex color

// Lebarkan kotak angka dari 15rem jadi 30rem
document.querySelector('.number').style.width = '30rem';
//                                            ^^^^^^^ string angka + unit
```

### Aturan Penting:

```javascript
// SALAH - angka tanpa string
element.style.width = 30;        // tidak jalan
element.style.width = 30rem;     // syntax error (rem bukan keyword)

// BETUL - string
element.style.width = '30rem';   // betul
element.style.width = '30px';    // betul
element.style.width = '50%';     // betul
```

### Poin Penting:
- Set style pakai `=`, nilai **WAJIB string**.
- String berisi: angka + unit (`'30rem'`, `'100px'`, `'50%'`).
- Atau kode warna (`'#60b347'`, `'red'`, `'rgb(96, 179, 71)'`).
- Tanpa string = tidak jalan atau syntax error.
- Hex color = kode warna basis 16.

![Diagram 4: Set Style](images/42-set-style.jpg)

---

## BAGIAN 5: Yang Terjadi Sebenarnya — Inline Style Bukan File CSS

### Apa yang terjadi?
Styel yang kita set dari JS **tidak mengubah file CSS**. Yang terjadi: browser tambah **inline style** ke atribut `style="..."` di elemen HTML. Artinya, style itu hanya berlaku untuk **elemen itu saat itu**, tidak permanen di file.

### Istilah Teknis:
- **Inline style** = Style yang ditulis langsung di atribut HTML `style="..."`. Contoh: `<body style="background-color: #60b347">`. Bayangkan **stiker tempel di baju**: efek langsung, tapi bukan bagian baju asli.
- **CSS file (.css)** = File terpisah berisi aturan style. Analoginya **lemari pakaian**: tempat simpan baju resmi.
- **Inline vs CSS file** = Inline menimpa (override) CSS file. Analoginya **stiker di baju lebih kelihatan** dari baju asli di lemari.
- **DevTools (Inspect)** = Alat developer di browser (klik kanan -> Inspect) untuk lihat struktur HTML dan style elemen. Analoginya **X-ray untuk halaman web**.
- **Trash can icon** = Tombol di terminal VS Code untuk kill live-server. Tutup panel saja tidak kill proses.

### Demo dengan DevTools:

```
<!-- Sebelum di-manipulate JS -->
<body>

<!-- Setelah JS setel style -->
<body style="background-color: #60b347;">
  ...
  <div class="number" style="width: 30rem;">17</div>
</body>
```

### Aturan Hierarki Style (prioritas tinggi ke rendah):
1. **Inline style** (atribut `style="..."`) - prioritas tertinggi.
2. **Internal CSS** (di `<style>` di HTML).
3. **External CSS** (file `.css` terpisah).

### Poin Penting:
- JS set style = **inline style**, bukan ubah file CSS.
- Inline style ditulis di atribut `style="..."` HTML.
- Inline style **override** (menimpa) CSS file.
- File CSS tidak berubah.
- Cek di DevTools (Inspect) untuk lihat inline style.
- Kill live-server pakai **trash can** atau **Ctrl+C**, bukan tutup panel.

![Diagram 5: Inline Style](images/42-inline-style.jpg)

---

## RANGKUMAN AKHIR

### Pola Manipulasi Style (4 Langkah):

1. **Pilih elemen** - `document.querySelector('body')` atau `document.querySelector('.number')`.
2. **Akses `.style`** - dapat objek style.
3. **Akses property camelCase** - `.style.backgroundColor` (dari `background-color`).
4. **Set nilai string** - `= '#60b347'` atau `= '30rem'`.

### Tabel Konversi CSS -> JavaScript:

| CSS Property | JavaScript Style |
|--------------|------------------|
| `background-color` | `style.backgroundColor` |
| `color` | `style.color` |
| `font-size` | `style.fontSize` |
| `margin-top` | `style.marginTop` |
| `width` | `style.width` |
| `border-left-width` | `style.borderLeftWidth` |

### Aturan Wajib Diingat:

> 1. **Property multi-kata = camelCase** di JavaScript (`backgroundColor`, bukan `background-color`).
> 2. **Nilai style WAJIB string**, bahkan untuk angka (`'30rem'`, bukan `30`).
> 3. **Yang diubah = inline style**, bukan file CSS.
> 4. **Cek hasil di DevTools** (Inspect) untuk lihat atribut `style="..."` yang muncul.
> 5. **Kill live-server** dengan trash can icon atau Ctrl+C, bukan tutup panel.

### Analogi Penutup:

Bayangkan halaman web = **panggung teater**.
- **CSS file** = naskah kostum di lemari (pakaian resmi pemain).
- **JavaScript** = sang sutradara di belakang panggung.
- **`.style`** = tas aksesori sutradara (bisa tempel aksesori tambahan).
- **Inline style** = aksesori yang ditempel langsung di pemain saat show (efek langsung, bukan bagian kostum resmi).
- **camelCase** = cara sutradara menyebut nama aksesori ("topiHitam" bukan "topi hitam").
- **String value** = cara sutradara kasih instruksi ("pakai topi hitam besar", bukan cuma "besar").
- **DevTools** = monitor backstage untuk lihat penampilan pemain real-time.

> **Pesan inti**: Dengan `.style.propertyCamelCase = 'string'`, kamu bisa ubah tampilan halaman web secara dinamis dari JavaScript. Tapi ingat: ini **inline style**, efeknya langsung tapi tidak permanen di file CSS.

![Diagram 6: Rangkuman](images/42-rangkuman.jpg)
