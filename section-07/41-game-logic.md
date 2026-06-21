# Game Logic — Random Number, Score, dan Win/Lose

> Transkrip ini bangun **logic game** beneran: bikin angka rahasia acak, bandingkan dengan tebakan user, kurangi score tiap salah, dan tambah skenario kalah. Konsep penting: **`Math.random()` + `Math.trunc()`** untuk angka acak, **state variable** (data di kode, bukan cuma di DOM), **`let` vs `const`**, dan **nested if** (if di dalam if). Dipecah jadi **6 bagian kronologis**.

---

## BAGIAN 1: Generate Angka Rahasia — `Math.random()` + `Math.trunc()`

### Apa yang terjadi?
Instruktur bikin angka rahasia antara 1 dan 20. Pakai **`Math.random()`** yang kasih desimal 0-1, dikalikan 20 -> desimal 0-20, dipotong desimalnya pakai **`Math.trunc()`** -> integer 0-19, lalu ditambah 1 -> integer 1-20. Angka ini disimpan ke variabel `secretNumber`, ditampilkan sementara di elemen `.number` untuk debugging.

### Istilah Teknis:
- **`Math`** = Object bawaan JavaScript untuk operasi matematika. Analoginya **kalkulator serbaguna**: tinggal pilih fungsi.
- **`Math.random()`** = Method yang kasih **desimal acak 0-1** (0 inklusif, 1 eksklusif). Bayangkan **rolet terus muter**: hasil selalu beda.
- **`Math.trunc()`** = Method yang **potong bagian desimal** (tidak pembulatan). `Math.trunc(3.9)` = `3`. Analoginya **gunting yang potong** desimal, bukan bulatkan.
- **Inclusive vs exclusive** = Inclusive = termasuk batas. Exclusive = tidak termasuk. `Math.random()` = 0 inclusive, 1 exclusive (tidak pernah dapat persis 1).

### Rumus Umum Integer Acak (min-max):

```javascript
// Versi instruktur (Math.trunc):
Math.trunc(Math.random() * 20) + 1;  // 1-20

// Versi standar javascript.info (Math.floor, lebih akurat):
Math.floor(Math.random() * (max - min + 1)) + min;
// Untuk 1-20: Math.floor(Math.random() * 20) + 1
```

### Kode di Project:

```javascript
let secretNumber = Math.trunc(Math.random() * 20) + 1;
document.querySelector('.number').textContent = secretNumber;
// Tampilkan sementara untuk debugging (nanti disembunyikan di game final)
```

### Poin Penting:
- `Math.random()` kasih desimal 0-1.
- `* 20` -> desimal 0-20.
- `Math.trunc()` -> integer 0-19 (potong desimal, bukan bulat).
- `+ 1` -> integer 1-20 (20 termasuk).
- Disimpan ke `secretNumber`, ditampilkan sementara di `.number`.

![Diagram 1: Generate Angka Rahasia](images/41-angka-acak.jpg)

---

## BAGIAN 2: Bandingkan dengan Tebakan — Skenario Benar

### Apa yang terjadi?
Setelah cek "tidak ada input" (video sebelumnya), sekarang cek **tebakan benar**. Pakai `else if (guess === secretNumber)`. Kalau sama: ubah teks jadi "Correct Number!". Ini skenario kedua dari 4 skenario total.

### Istilah Teknis:
- **Strict equality `===`** = Operator perbandingan **sama persis** (nilai DAN tipe data). Analoginya **ID card identik**: foto, nama, NIK semua cocok.
- **Loose equality `==`** = Operator perbandingan yang konversi tipe dulu. **Hindari**, pakai `===` saja.
- **VS Code multi-cursor** = Klik variable + Ctrl+D (atau Cmd+D) untuk select semua instance variabel, rename serentak. Analoginya **stempel ganti nama**: cap semua sekaligus.

### Skenario Total (4):

1. **Tidak ada input** -> "No number!"
2. **Tebakan benar** (`guess === secretNumber`) -> "Correct Number!"
3. **Tebakan terlalu tinggi** (`guess > secretNumber`) -> "Too high!"
4. **Tebakan terlalu rendah** (`guess < secretNumber`) -> "Too low!"

### Kode:

```javascript
if (!guess) {
  document.querySelector('.message').textContent = 'No number! 🚫';
} else if (guess === secretNumber) {
  document.querySelector('.message').textContent = 'Correct Number! 🎉';
}
```

### Poin Penting:
- Pakai `===` (strict equality), bukan `==`.
- 4 skenario: no input, correct, too high, too low.
- VS Code: Ctrl+D untuk rename variabel serentak (multi-cursor).
- Pakai `else if` untuk rantai skenario yang saling eksklusif.

![Diagram 2: Skenario Benar](images/41-skenario-benar.jpg)

---

## BAGIAN 3: Skenario Terlalu Tinggi dan Terlalu Rendah

### Apa yang terjadi?
Lanjut 2 skenario terakhir: `else if (guess > secretNumber)` -> "Too high!", dan `else if (guess < secretNumber)` -> "Too low!". Setelah ini, **semua 4 skenario tercakup**, game logic dasar jalan.

### Istilah Teknis:
- **Greater than `>`** = Operator lebih dari. `5 > 3` = `true`.
- **Less than `<`** = Operator kurang dari. `3 < 5` = `true`.
- **Emojis** = Tambah emoji di pesan untuk UX lebih hidup (instruktur pakai 📈 too high, 📉 too low). **Opsional**, bukan wajib.

### Kode:

```javascript
if (!guess) {
  // skenario 1
} else if (guess === secretNumber) {
  // skenario 2
} else if (guess > secretNumber) {
  document.querySelector('.message').textContent = 'Too high! 📈';
} else if (guess < secretNumber) {
  document.querySelector('.message').textContent = 'Too low! 📉';
}
```

### Poin Penting:
- 4 skenario tercakup: no input, correct, too high, too low.
- Pakai `>` dan `<` untuk perbandingan angka.
- Tambah emoji opsional untuk UX.
- Struktur: `if / else if / else if / else if` (4 cabang).

![Diagram 3: Terlalu Tinggi/Rendah](images/41-terlalu-tinggi.jpg)

---

## BAGIAN 4: Score dan State Variable — `let` vs `const`

### Apa yang terjadi?
Setiap tebakan salah -> score turun 1. Dua cara implementasi:
- **Cara 1 (kurang baik)**: baca score dari DOM, kurangi, tulis balik.
- **Cara 2 (lebih baik, yang dipilih)**: bikin **state variable** `score` di kode, kurangi variabelnya, tampilkan ke DOM.

Instruktur jelaskan: selalu simpan data penting aplikasi di **state variable**, bukan cuma di DOM. Soalnya kalau cuma di DOM, kode kita tidak tahu score kapan saja. Pakai `let` (bukan `const`) karena nilainya berubah.

### Istilah Teknis:
- **State variable** = Variabel yang menyimpan **data aplikasi** (state). Contoh: `secretNumber`, `score`. Analoginya **buku catatan pribadi**: data penting dicatat di buku, bukan cuma di papan pengumuman.
- **Application state** = Totalitas data yang relevan untuk aplikasi. Untuk game ini: angka rahasia + score + (nanti) highscore.
- **`let`** = Deklarasi variabel yang **bisa diubah** nilainya. Bayangkan **papan tulis**: bisa hapus dan tulis ulang.
- **`const`** = Deklarasi variabel yang **tidak bisa diubah** (immutable). Analoginya **ukiran batu**: sekali pahat, tidak bisa ubah.
- **`score--`** = Shorthand untuk `score = score - 1`. Bayangkan **tombol undo counter**: tekan sekali, kurangi satu.
- **DOM as source of truth (anti-pattern)** = Memakai DOM sebagai penyimpan data utama. **Hindari** ini, pakai state variable.

### Kode:

```javascript
// State variable (di luar event handler, agar persistent)
let score = 20;
let secretNumber = Math.trunc(Math.random() * 20) + 1;

// Di dalam event handler, skenario wrong guess:
score--;  // atau score = score - 1;
document.querySelector('.score').textContent = score;
```

### Poin Penting:
- Pakai **state variable**, bukan baca-tulis DOM terus.
- `score` pakai `let` (berubah), `secretNumber` juga `let` (nanti di-reset).
- `score--` = shorthand kurang 1.
- State = totalitas data aplikasi (secretNumber + score + highscore).
- **Never** jadikan DOM sebagai sumber data utama.

![Diagram 4: State Variable](images/41-state-variable.jpg)

---

## BAGIAN 5: Skenario Kalah — Nested If (If di Dalam If)

### Apa yang terjadi?
Bug ditemukan: user bisa klik terus walaupun score 0, bahkan sampai minus. Solusi: tambah **nested if** di dalam skenario wrong guess. Kalau `score > 1`, main seperti biasa (kurangi score). Tapi kalau `score <= 1` (akan jadi 0), tampilkan "You lost the game!" dan set score ke 0.

### Istilah Teknis:
- **Nested if** = If di dalam if. Analoginya **lapisan pertahanan**: gerbang pertama, lalu gerbang kedua di dalamnya.
- **Bug** = Kesalahan logika di kode yang bikin aplikasi jalan tidak sesuai harapan. Analoginya **kebocoran pipa**: tidak direncanakan, perlu diperbaiki.
- **Off-by-one error** = Bug klasik di mana kondisi salah 1. Awalnya `score > 0`, harusnya `score > 1` (soalnya score dikurang **setelah** cek, jadi kalau `score = 1` lalu dikurang = 0, harusnya kalah).
- **Code duplication** = Kode yang diulang-ulang (instruktur sadar, akan diperbaiki nanti). Analoginya **fotokopi instruksinya**: bikin banyak, boros tempat.

### Logika:

```javascript
// Skenario wrong guess (salah satu):
else if (guess > secretNumber) {
  if (score > 1) {
    // masih ada nyawa
    document.querySelector('.message').textContent = 'Too high! 📈';
    score--;
    document.querySelector('.score').textContent = score;
  } else {
    // score sudah mau 0 = kalah
    document.querySelector('.message').textContent = 'You lost the game! 💥';
    document.querySelector('.score').textContent = 0;
  }
}
```

### Poin Penting:
- Tanpa cek, score bisa minus (bug).
- Pakai **nested if** di dalam skenario wrong guess.
- `score > 1` = masih aman, kurangi score.
- Else (score <= 1) = kalah, tampilkan "You lost the game!".
- Set score ke 0 eksplisit.
- **Off-by-one**: `> 0` salah, harus `> 1`.
- Ada code duplication, akan diperbaiki nanti.

![Diagram 5: Skenario Kalah](images/41-skenario-kalah.jpg)

---

## BAGIAN 6: Yang Masih Kurang — Highscore dan Again

### Apa yang terjadi?
Game logic dasar sudah jalan: angka rahasia, tebak, score, win/lose. Tapi masih **2 fitur kurang**:
1. **Highscore** - rekor skor terbaik yang disimpan.
2. **Again! button** - reset game (kecuali highscore).

Instruktur bilang sebelum implement itu, next video bahas **CSS manipulation lewat JavaScript** (ubah style halaman dari kode, contoh: layar hijau saat menang).

### Yang Belum Dipelajari (Preview):

- **Highscore logic** - bandingkan score saat ini dengan highscore, simpan yang lebih tinggi.
- **Again button handler** - addEventListener di tombol `.again`, reset score + secretNumber.
- **CSS manipulation** - ubah `style.backgroundColor`, `style.width`, dll dari JavaScript.

### Poin Penting:
- Game logic dasar selesai.
- 2 fitur kurang: highscore dan again.
- Next video: CSS manipulation lewat JS.
- Setelah itu: highscore dan again.
- Code duplication masih ada, akan di-refactor di akhir project.

![Diagram 6: Yang Masih Kurang](images/41-yang-kurang.jpg)

---

## RANGKUMAN AKHIR

### Yang Sudah Diimplementasi:

| Fitur | Cara |
|-------|------|
| Angka rahasia | `Math.trunc(Math.random() * 20) + 1` |
| 4 skenario tebakan | `if/else if` chain |
| Score berkurang | State variable `let score = 20`, `score--` |
| Skenario kalah | Nested if, cek `score > 1` |
| Tampilkan score | `.textContent = score` |

### Konsep Kunci:

| Konsep | Analogi |
|--------|---------|
| `Math.random()` | Rolet terus muter |
| `Math.trunc()` | Gunting potong desimal |
| State variable | Buku catatan pribadi |
| `let` vs `const` | Papan tulis vs ukiran batu |
| Nested if | Lapisan pertahanan |
| Off-by-one bug | Kebocoran pipa 1 tetes |

### Yang Akan Datang:

> 1. **CSS manipulation** - ubah warna, ukuran dari JS.
> 2. **Highscore** - simpan skor terbaik.
> 3. **Again button** - reset game.
> 4. **Refactor** - hilangkan code duplication.

### Analogi Penutup:

Bayangkan game = **permainan ular tangga**.
- **Angka rahasia** = posisi harta (acak, disembunyikan).
- **Tebakan** = posisi yang kamu pilih di papan.
- **Score** = sisa nyawa (mulai 20, turun saat salah).
- **State variable** = catatan pribadi pemain di saku, bukan cuma di papan.
- **Nested if** = aturan main bertingkat: "boleh lewat kalau masih ada nyawa, kalau habis = keluar".
- **Off-by-one** = lupa ngitung langkah terakhir.

> **Pesan inti**: Game logic = susunan skenario + state variable. Setiap aksi user = 1 skenario, setiap data penting = 1 state variable. Tanpa keduanya, game cuma pajangan.

![Diagram 7: Rangkuman](images/41-rangkuman.jpg)
