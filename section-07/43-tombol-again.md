# Tombol Again — Reset Game + Sembunyikan Angka Rahasia

> Transkrip ini tutup project Guess My Number dengan **dua hal**: (1) fix bug di mana angka rahasia tampil sejak awal - harus disembunyikan sampai user menang; (2) implement tombol **Again** untuk reset game tanpa reload browser. Konsep penting: **reassign variabel `let`** (bukan deklarasi ulang), **anonymous function** sebagai handler, dan strategi **reset semua state variable + UI**. Dipecah jadi **5 bagian kronologis**.

---

## BAGIAN 1: Fix Bug - Sembunyikan Angka Rahasia

### Apa yang terjadi?
Bug: angka rahasia tampil sejak halaman dimuat. Seharusnya **hanya tampil saat user menang**. Solusi: pindah baris `document.querySelector('.number').textContent = secretNumber;` dari luar event handler ke **dalam skenario "player wins"** (saat `guess === secretNumber`).

### Istilah Teknis:
- **Bug** = Kesalahan logika di kode yang bikin aplikasi jalan tidak sesuai harapan. Analoginya **kebocoran pipa**: tidak direncanakan, perlu diperbaiki.
- **Hide** = Sembunyikan. Dalam konteks ini, jangan tampilkan dulu sampai kondisi tertentu.
- **Cut-paste (move)** = Pindahkan baris kode dari satu tempat ke tempat lain (Ctrl+X -> Ctrl+V). Analoginya **pindahkan furniture** dari satu ruangan ke ruangan lain.

### Kode Sebelum vs Sesudah:

```javascript
// SEBELUM (bug): angka langsung tampil saat halaman dimuat
let secretNumber = Math.trunc(Math.random() * 20) + 1;
document.querySelector('.number').textContent = secretNumber;  // <-- BUG

// SESUDAH (fix): angka tampil hanya saat user menang
let secretNumber = Math.trunc(Math.random() * 20) + 1;

document.querySelector('.check').addEventListener('click', function () {
  // ... game logic ...
  } else if (guess === secretNumber) {
    document.querySelector('.number').textContent = secretNumber;  // dipindah ke sini
    document.querySelector('.message').textContent = 'Correct Number!';
  }
});
```

### Poin Penting:
- Bug: angka rahasia tampil sejak awal (harusnya tersembunyi).
- Fix: pindah `textContent = secretNumber` ke skenario "player wins".
- Di awal, tampilan = question mark `?`.
- Game jadi proper: user harus beneran nebak.

![Diagram 1: Fix Bug Angka Rahasia](images/43-fix-bug.jpg)

---

## BAGIAN 2: Challenge - Implement Tombol Again (4 Langkah)

### Apa yang terjadi?
Instruktur kasih **challenge** ke siswa: implement sendiri tombol Again. Untuk memudahkan, dia kasih **4 langkah** sebagai resep. Kalau mau coba sendiri, pause video sebelum lihat langkah.

### 4 Langkah Challenge:

1. **Pilih elemen `.again` dan pasang click handler** - sama seperti tombol `.check` sebelumnya.
2. **Restore initial values state variable** - `score` dan `secretNumber` dikembalikan ke nilai awal.
3. **Restore initial conditions UI** - message, number, score, dan input field dikembalikan ke kondisi awal.
4. **Restore background dan width** - background balik gelap, width number balik ke 15rem.

### Istilah Teknis:
- **Challenge** = Tantangan praktek untuk siswa. Analoginya **soal ujian**: kamu coba sendiri dulu sebelum lihat jawaban.
- **Step-by-step recipe** = Resep langkah demi langkah. Bayangkan **resep masakan**: ikuti urutan, hasilnya bisa diprediksi.
- **Restore initial values** = Kembalikan ke nilai awal. Analoginya **reset timer ke 00:00**.

### Poin Penting:
- Challenge: implement tombol Again sendiri.
- 4 langkah: handler, state, UI, style.
- **Pause video** kalau mau coba tanpa resep.
- Best practice: **ketik sendiri**, jangan copy-paste.

![Diagram 2: Challenge Again](images/43-challenge-again.jpg)

---

## BAGIAN 3: Pasang Event Handler di Tombol Again

### Apa yang terjadi?
Langkah 1 challenge: pilih `.again` dan pasang `addEventListener('click', ...)`. Fungsi handler yang dikirim **tidak punya nama** - disebut **anonymous function**. Berbeda dengan function declaration biasa yang kita kasih nama, fungsi ini langsung didefinisikan di tempat dan tidak bisa dipanggil dari luar.

### Istilah Teknis:
- **Anonymous function** = Fungsi tanpa nama. Biasanya dipakai sebagai argumen ke fungsi lain (seperti addEventListener). Analoginya **figuran tanpa nama di film**: mereka berperan, tapi tidak punya karakter bernama.
- **Named function** = Fungsi dengan nama, contoh `function sayThanks() {...}`. Bisa dipanggil dari mana saja.
- **Function expression** = Cara bikin fungsi sebagai nilai, biasanya disimpan ke variabel: `const f = function() {...};`.
- **Auto-complete** = Fitur editor yang sugesti kode (VS Code Intellisense). Bayangkan **asisten yang isi otomatis** saat kamu ngetik.

### Kode:

```javascript
document.querySelector('.again').addEventListener('click', function () {
  //                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  //                                anonymous function (tanpa nama)
  console.log('Again diklik!');
});
```

### Perbandingan Anonymous vs Named:

```javascript
// NAMED - disimpan ke variabel, punya "nama" (variabel)
const handlerNamed = function () {
  console.log('halo');
};
// Bisa dipanggil: handlerNamed();

// ANONYMOUS - langsung dikirim, tidak disimpan
addEventListener('click', function () {
  console.log('halo');
});
// Tidak bisa dipanggil dari luar, tidak ada referensi
```

### Poin Penting:
- Pasang handler di `.again` sama seperti `.check`.
- Handler di sini = **anonymous function** (tanpa nama).
- Anonymous cocok untuk handler sekali pakai.
- Pakai auto-complete VS Code untuk cepat.

![Diagram 3: Handler Again](images/43-handler-again.jpg)

---

## BAGIAN 4: Reset State Variables - Reassign, Bukan Deklarasi Ulang

### Apa yang terjadi?
Langkah 2 challenge: restore state variables (`score` dan `secretNumber`) ke nilai awal. **Penting**: ini **reassign** (ubah nilai variabel yang sudah ada), **bukan** deklarasi ulang. Jadi tanpa `let` di depan, langsung `score = 20;`. Karena reassign, variabel harus pakai `let` (bukan `const`).

### Istilah Teknis:
- **Reassign** = Ubah nilai variabel yang sudah dideklarasikan, tanpa `let`/`const`. Contoh: `score = 20;` (bukan `let score = 20;`). Analoginya **update isi papan tulis**: papan masih sama, isinya diganti.
- **Deklarasi ulang (redeclare)** = Bikin variabel baru dengan nama yang sudah ada (pakai `let` lagi). **Hindari** - akan error atau bikin bingung.
- **`let` (mutable)** = Bisa di-reassign. Bayangkan **papan tulis**: bisa hapus dan tulis ulang.
- **`const` (immutable)** = Tidak bisa di-reassign. **Sekali tulis, tidak bisa ubah.**
- **State variable** = Variabel penyimpan data aplikasi (score, secretNumber).

### Kode:

```javascript
// Deklarasi awal (di luar handler, saat halaman dimuat)
let score = 20;
let secretNumber = Math.trunc(Math.random() * 20) + 1;

// Di dalam handler tombol Again:
document.querySelector('.again').addEventListener('click', function () {
  // REASSIGN (tanpa let):
  score = 20;                                          // kembali ke awal
  secretNumber = Math.trunc(Math.random() * 20) + 1;  // angka rahasia baru
  // ^^^ tidak ada 'let' di depan, karena reassign variabel yang sudah ada
});
```

### Aturan Reassign:

```javascript
// SALAH - deklarasi ulang dengan let (bikin variabel baru)
let score = 20;          // di dalam handler, salah
// Ini bikin variabel LOKAL baru, tidak ubah variabel global

// BETUL - reassign tanpa let
score = 20;              // ubah variabel yang sudah ada
```

### Poin Penting:
- Reset state = **reassign**, bukan deklarasi ulang.
- Tanpa `let` di depan: `score = 20`, `secretNumber = ...`.
- Variabel harus `let` (bisa diubah), bukan `const`.
- `secretNumber` perlu di-generate ulang (angka baru).
- `score` kembali ke 20.

![Diagram 4: Reset State](images/43-reset-state.jpg)

---

## BAGIAN 5: Reset UI dan Style - Kembalikan Semua ke Awal

### Apa yang terjadi?
Langkah 3 dan 4 challenge: restore UI dan style. Yang di-reset:
- **Message** -> "Start guessing..."
- **Number** -> "?"
- **Score** -> tampilkan nilai `score` (variabel)
- **Guess input** -> string kosong `''`
- **Background body** -> dark gray `"#222"`
- **Width number** -> `"15rem"`

### Istilah Teknis:
- **Empty string `''`** = String tanpa karakter, panjang 0. Analoginya **amplop kosong**: ada amplopnya, tapi tidak ada isinya.
- **Initial condition** = Kondisi awal saat halaman pertama dimuat. Bayangkan **kondisi pabrik**: setting default sebelum dipakai.
- **DRY principle (Don't Repeat Yourself)** - Principle yang akan dipakai nanti untuk refactor code duplication. Di video ini masih ada duplikasi, akan diperbaiki akhir project.
- **Auto-reload live-server** - Setiap save file, browser otomatis reload untuk lihat hasil.

### Kode Reset UI dan Style:

```javascript
document.querySelector('.again').addEventListener('click', function () {
  // RESET STATE
  score = 20;
  secretNumber = Math.trunc(Math.random() * 20) + 1;

  // RESET UI
  document.querySelector('.message').textContent = 'Start guessing...';
  document.querySelector('.number').textContent = '?';
  document.querySelector('.score').textContent = score;     // pakai variabel, bukan 20
  document.querySelector('.guess').value = '';              // empty string

  // RESET STYLE (balik ke awal)
  document.querySelector('body').style.backgroundColor = '#222';
  document.querySelector('.number').style.width = '15rem';
});
```

### Tip Penting: Pakai Variabel, Bukan Hardcode

```javascript
// KURANG BAIK - hardcode nilai 20
document.querySelector('.score').textContent = 20;

// LEBIH BAIK - referensi variabel score
document.querySelector('.score').textContent = score;
// Variabel score sudah = 20, jadi hasil sama
// Tapi kalau nilai awal berubah, cuma update 1 tempat
```

### Poin Penting:
- Reset message -> "Start guessing..."
- Reset number -> "?"
- Reset score display -> pakai variabel `score`
- Reset input -> empty string `''`
- Reset background -> `"#222"` (dark gray)
- Reset width -> `"15rem"`
- **Tip**: pakai variabel, bukan hardcode (lebih maintainable).
- Setelah ini, user bisa main lagi tanpa reload browser.

![Diagram 5: Reset UI Style](images/43-reset-ui.jpg)

---

## RANGKUMAN AKHIR

### Yang Dipelajari di Video Ini:

| Konsep | Implementasi |
|--------|--------------|
| Fix bug | Pindah `textContent = secretNumber` ke skenario menang |
| Challenge 4 langkah | Handler, state, UI, style |
| Anonymous function | Handler tanpa nama di addEventListener |
| Reassign `let` | `score = 20`, tanpa `let` di depan |
| Reset UI | Pakai `.textContent`, `.value`, `.style` |
| Empty string `''` | Reset input field |

### Alur Reset Game (5 Langkah):

1. **Pasang handler** di `.again` dengan `addEventListener('click', ...)`.
2. **Reassign state**: `score = 20`, `secretNumber = Math.trunc(...)+1`.
3. **Reset UI**: message, number, score, input field.
4. **Reset style**: background, width.
5. **Test** - klik Again saat main atau setelah menang/kalah.

### Konsep Kunci:

| Konsep | Analogi |
|--------|---------|
| Bug | Kebocoran pipa, tidak direncanakan |
| Reassign | Update isi papan tulis |
| Anonymous function | Figuran tanpa nama di film |
| Empty string `''` | Amplop kosong |
| State variable | Buku catatan pribadi |
| Initial condition | Kondisi pabrik |

### Analogi Penutup:

Bayangkan game = **permainan catur**.
- **Bug angka rahasia** = raja musuh terlihat sejak awal (harusnya tersembunyi).
- **Tombol Again** = tombol "new game" di chess.com.
- **Reassign state** = kembalikan semua bidak ke posisi awal (papan masih sama, isinya di-reset).
- **Anonymous function** = wasit pengawas yang tidak punya nama, tugasnya jelas.
- **Reset UI** = bersihkan papan, tampilkan "giliran putih", score 0-0.
- **Empty string** = kotak input teks dikosongkan, siap untuk langkah baru.
- **Initial condition** = posisi standar bidak catur di awal permainan.

> **Pesan inti**: Reset game = reassign state variable + restore UI + restore style. Tanpa reload browser, user bisa main terus, dan state (seperti highscore nanti) tetap terjaga.

![Diagram 6: Rangkuman](images/43-rangkuman.jpg)
