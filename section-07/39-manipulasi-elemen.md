# Manipulasi Elemen DOM — Set textContent dan value

> Transkrip ini lanjutan praktik: setelah **membaca** elemen, sekarang kita **mengubah** (set). Dua properti penting: **`.textContent`** untuk elemen biasa (seperti `<p>`, `<div>`, `<span>`), dan **`.value`** khusus untuk `<input>`. Belajar juga cara kerja urutan baca-tulis-baca, dan apa itu "argumen" di method. Dipecah jadi **5 bagian kronologis**.

---

## BAGIAN 1: Set textContent — Mengubah Teks Elemen

### Apa yang terjadi?
Sebelumnya kita **membaca** `.textContent` (dapat "Start guessing..."). Sekarang kita **mengubahnya** jadi "Correct Number!". Caranya: pakai operator `=` (penugasan). Setelah di-save, teks di halaman langsung berubah secara real-time. Ini **manipulasi DOM pertama yang nyata**.

### Istilah Teknis:
- **Get (membaca)** = Membaca nilai properti. Analoginya **lihat isi pulpen**: baca tulisan yang sudah ada.
- **Set (mengatur/mengubah)** = Mengubah nilai properti. Bayangkan **tulis ulang isi pulpen**: ganti tulisan lama dengan baru.
- **Assignment operator `=`** = Tanda sama dengan untuk **mengisi** nilai baru. Bukan "sama dengan" matematika. Analoginya **tanda tangan di kontrak**: nilai lua diganti dengan nilai kanan.
- **DOM manipulation** = Proses mengubah elemen DOM. Inilah inti section ini.

### Kode:

```javascript
// BACA (get) - hasil: "Start guessing..."
console.log(document.querySelector('.message').textContent);

// UBAH (set) - teks berubah jadi "Correct Number!"
document.querySelector('.message').textContent = 'Correct Number! 🎉';

// BACA LAGI (get) - hasil sekarang: "Correct Number! 🎉"
console.log(document.querySelector('.message').textContent);
```

### Poin Penting:
- `.textContent` bisa **dibaca** dan **ditulis**.
- Pakai `=` untuk **set** nilai baru (bukan deklarasi var).
- Setelah `=`, teks di halaman **langsung berubah** saat save.
- Urutan kode penting: baca dulu = dapat nilai lama, ubah, baca lagi = dapat nilai baru.

![Diagram 1: Set textContent](images/39-set-textcontent.jpg)

---

## BAGIAN 2: Manipulasi Multi-Elemen — `.number` dan `.score`

### Apa yang terjadi?
Instruktur praktek di elemen lain. Buka HTML, cari **class names**:
- Angka rahasia = `<div class="number">` -> selector `.number`.
- Skor = `<span class="score">` -> selector `.score`.

Lalu set: `.number` jadi 13, `.score` jadi 10. Sekali save, **dua elemen langsung berubah bersamaan**.

### Istilah Teknis:
- **`<div>`** = Elemen kotak serbaguna HTML. Analoginya **kotak karton**: bisa isi apa saja, serbaguna.
- **`<span>`** = Elemen kecil untuk menandai teks dalam baris. Bayangkan **stabilo**: tandai sebagian teks tanpa pindah baris.
- **Class name** = Nama class di HTML yang jadi target selector. Analoginya **nama ruangan**: tahu nama, bisa cari lokasinya.

### Kode:

```javascript
// Ubah angka rahasia (awalnya ?) jadi 13
document.querySelector('.number').textContent = 13;

// Ubah skor (awalnya 20) jadi 10
document.querySelector('.score').textContent = 10;
```

### Poin Penting:
- Buka HTML untuk **cari class name** tiap elemen yang mau dimanipulasi.
- `<div class="number">` -> selector `.number`.
- `<span class="score">` -> selector `.score`.
- Bisa manipulasi **banyak elemen sekaligus**, tinggal tulis beberapa baris kode.

![Diagram 2: Manipulasi Multi-Elemen](images/39-multi-elemen.jpg)

---

## BAGIAN 3: Error Pertama — "expects at least one argument"

### Apa yang terjadi?
Saat ketik `querySelector`, instruktur lupa isi string di dalam tanda kurung. Browser kasih error: **"Not enough arguments / expects at least one argument"**. Error ini muncul karena saat save JS, method `querySelector` **butuh 1 argumen** (selector string) untuk jalan. Tanpa argumen, method bingung: "cari apa?"

### Istilah Teknis:
- **Argument (argumen)** = Nilai yang dikirim ke method saat dipanggil. Analoginya **alamat di paket**: kurir butuh alamat tujuan, tanpa alamat paket tidak terkirim.
- **Parameter** = Placeholder di definisi method untuk menerima argumen. Beda hal: parameter = "slot kosong", argumen = "isi yang dimasukkan".
- **Method** = Fungsi yang melekat di object. `querySelector` = method di object `document`.
- **String** = Teks dalam tanda kutip. `'.message'` = string.

### Kode Error:

```javascript
// ERROR: tidak ada argumen di dalam ()
document.querySelector();
//                    ^^ method butuh selector string

// BETUL: isi dengan argumen string
document.querySelector('.message');
//                     ^^^^^^^^^^ argumen = selector
```

### Poin Penting:
- `querySelector` **WAJIB** diisi argumen (selector string).
- Lupa isi = error "expects at least one argument".
- Argumen = nilai yang dikirim ke method di dalam `()`.
- Selector harus berupa **string** (dibungkus tanda kutip).

![Diagram 3: Error Argumen](images/39-error-argumen.jpg)

---

## BAGIAN 4: Property `.value` — Khusus untuk Input Field

### Apa yang terjadi!
Setelah elemen biasa (`<p>`, `<div>`, `<span>`), sekarang giliran **input field** (`<input class="guess">`). Bedanya: input tidak pakai `.textContent`, tapi pakai **`.value`**. Soalnya input itu **tempat menampung data yang user ketik**, bukan tempat teks tampil. Kita bisa baca dan tulis `.value` sama seperti textContent.

### Istilah Teknis:
- **Input field** = Kolom tempat user ketik data. Bayangkan **kolom isian formulir**: kotak kosong yang nunggu diisi.
- **`.value`** = Property khusus input field, isinya data yang diketik user. Analoginya **isi kantong**: apa yang ada di dalam kantong, bukan kantongnya.
- **`.textContent`** = Property teks elemen biasa. **TIDAK cocok** untuk input field.
- **Difference penting**: elemen biasa pakai `textContent`, input field pakai `value`.

### Kode:

```javascript
// BACA value input (awalnya kosong)
console.log(document.querySelector('.guess').value);  // ""

// TULIS value input = 23
document.querySelector('.guess').value = 23;

// BACA LAGI = 23 (langsung muncul di kolom input)
console.log(document.querySelector('.guess').value);  // 23
```

### Poin Penting:
- Input field pakai **`.value`**, BUKAN `.textContent`.
- `.value` bisa **dibaca** dan **ditulis**.
- Set `.value = 23` -> angka 23 **muncul di kolom input** seolah user ngetik sendiri.
- Bisa dihapus user seperti input biasa.

![Diagram 4: Property value](images/39-property-value.jpg)

---

## BAGIAN 5: Urutan Kode Penting — Baca, Tulis, Baca Lagi

### Apa yang terjadi?
Instruktur tunjukkan urutan eksekusi kode itu **linear dari atas ke bawah**. Mula-mula baca `.value` = kosong (masih "" karena belum diset). Lalu tulis `.value = 23`. Kalau baca lagi setelahnya, hasilnya 23. Tapi kalau baca duluan sebelum tulis, masih kosong. Itu sebabnya **urutan baris kode menentukan hasil**.

### Istilah Teknis:
- **Eksekusi linear** = Kode jalan dari **atas ke bawah**, satu per satu. Analoginya **antrian kasir**: yang datang lebih dulu dilayani lebih dulu.
- **Statement** = Satu baris perintah lengkap (akhirnya `;`). Contoh: `x = 23;` = satu statement.
- **Move line (Alt + Down)** = Shortcut VS Code untuk pindah baris kode ke bawah/atas. Analoginya **potong-tempel cepat** tanpa hapus.

### Demo Urutan:

```javascript
// Baris 1: baca dulu -> masih kosong
console.log(document.querySelector('.guess').value);  // ""

// Baris 2: tulis
document.querySelector('.guess').value = 23;

// Baris 3: baca lagi -> sekarang 23
console.log(document.querySelector('.guess').value);  // 23
```

### Poin Penting:
- Kode jalan **atas ke bawah**, satu per satu.
- Baca SEBELUM tulis = dapat nilai **lama**.
- Baca SETELAH tulis = dapat nilai **baru**.
- Pakai **Alt + Down** (atau Alt + Up) di VS Code untuk pindah baris cepat.
- **Next video**: cara tangani klik tombol (event handling) untuk baca input saat user klik "Check!".

![Diagram 5: Urutan Kode](images/39-urutan-kode.jpg)

---

## RANGKUMAN AKHIR

### 3 Properti Manipulasi yang Dipelajari:

| Properti | Untuk Elemen | Baca | Tulis |
|----------|--------------|------|-------|
| `.textContent` | `<p>`, `<div>`, `<span>` | `console.log(el.textContent)` | `el.textContent = 'teks'` |
| `.value` | `<input>`, `<textarea>` | `console.log(input.value)` | `input.value = 23` |

### Pola Manipulasi (3 Langkah):

1. **Pilih elemen**: `document.querySelector('.class')`
2. **Akses properti**: `.textContent` atau `.value`
3. **Baca atau tulis**: pakai `console.log()` (baca) atau `=` (tulis)

### Analogi Penutup:

Bayangkan kamu **pemilik rumah** (JavaScript) yang ingin ubah isi rumah (halaman web).
- **querySelector** = cari ruangan berdasarkan peta rumah.
- **textContent** = tulisan di dinding ruangan, bisa kamu baca dan ganti.
- **value** = isi kotak surat di ruangan itu, khusus untuk formulir.
- **Tanda `=`** = alat tulis kamu, untuk ganti isi.
- **Urutan kode** = urutan kamu jalan dari satu ruangan ke ruangan lain.

> **Pesan inti**: Dengan `querySelector` + `.textContent` / `.value` + `=`, kamu sudah bisa **mengubah hampir semua** tampilan halaman web secara dinamis lewat JavaScript.

![Diagram 6: Rangkuman](images/39-rangkuman.jpg)
