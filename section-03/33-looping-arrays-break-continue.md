# Looping Arrays, Break, dan Continue

> Transkrip ini menjelaskan salah satu kegunaan **terpenting** for loop: **looping melalui array**. Kita belajar cara akses setiap elemen array dengan counter sebagai index, membuat array baru dari loop, contoh praktis hitung umur, dan dua statement penting: **`continue`** (lewati iterasi) dan **`break`** (hentikan loop total).

---

## BAGIAN 1: Loop Melalui Array — Konsep Dasar

### Apa yang terjadi?
Instruktur menunjukkan aplikasi **paling umum** for loop: mengakses setiap elemen array satu per satu. Counter `i` dipakai sebagai **index** array. Karena array zero-based, counter mulai dari **0**, bukan 1.

### Istilah Teknis:
- **Looping through array** = Mengakses setiap elemen array menggunakan loop. Bayangkan **membuka laci lemari satu per satu** dari atas ke bawah. Counter `i` = nomor laci yang sedang dibuka.
- **Counter variable `i`** = Nama variabel counter yang **paling tradisional** di programming. `i` singkatan dari "index". Bisa juga `j`, `k`, dll., tapi `i` adalah standar.
- **Zero-based** = Index array dimulai dari **0**. Karena itu counter juga mulai dari 0.

### Kode:

```javascript
const jonasArray = [
  'Jonas',            // index 0
  'Schmedtmann',      // index 1
  2037 - 1991,        // index 2 (46)
  'teacher',          // index 3
  ['Michael', 'Peter', 'Steven']  // index 4
];

// Loop melalui array - cetak setiap elemen
for (let i = 0; i < jonasArray.length; i++) {
  console.log(jonasArray[i]);
}
// Output: Jonas, Schmedtmann, 46, teacher, [Michael, Peter, Steven]
```

### Poin Penting:
- Counter biasanya dinamai **`i`** (tradisi programming)
- Counter mulai dari **0** karena array zero-based
- `jonasArray[i]` = akses elemen di index `i`
- Setiap iterasi, `i` naik 1, jadi akses elemen berikutnya
- `i = 0` -> `jonasArray[0]` = Jonas
- `i = 1` -> `jonasArray[1]` = Schmedtmann
- ...dan seterusnya

> **Analogi Sederhana**: Bayangkan array itu **rak laci**. Laci pertama (index 0), laci kedua (index 1), dst. Loop itu seperti **membuka laci satu per satu dari atas**. Counter `i` = nomor laci yang sedang kamu buka. Buka laci 0 -> lihat isinya. Buka laci 1 -> lihat isinya. Begitu seterusnya sampai laci terakhir!

![Gambar: Loop Melalui Array](./images/33-loop-through-array.jpg)

---

## BAGIAN 2: Kenapa Mulai dari 0 + Pakai `.length`

### Apa yang terjadi?
Instruktur menjelaskan dua hal penting: kenapa counter mulai dari **0**, dan kenapa harus pakai **`.length`** alih-alih hardcode angka. Kalau hardcode `5`, lalu array ditambah elemen baru, loop tidak akan membaca elemen tambahan. Pakai `.length` membuat loop **otomatis menyesuaikan**.

### Masalah Hardcode:

```javascript
const jonasArray = ['Jonas', 'Schmedtmann', 46, 'teacher', friends, true];
//                                                                      ^^^^ BARU!

// SALAH: hardcode angka 5
for (let i = 0; i < 5; i++) {   // elemen index 5 (true) TIDAK dibaca!
  console.log(jonasArray[i]);
}
```

### Solusi dengan `.length`:

```javascript
// BENAR: pakai array.length
for (let i = 0; i < jonasArray.length; i++) {   // length = 6 -> i < 6
  console.log(jonasArray[i]);
}
// Semua elemen terbaca, termasuk yang baru ditambahkan!
// Tidak perlu ubah kode loop jika array berubah.
```

### Poin Penting:
- **Counter mulai dari 0**: karena array index dimulai dari 0
- **Hardcode `i < 5`** = buruk! Kalau array berubah, loop tidak ikut berubah
- **Pakai `i < array.length`** = terbaik! Loop otomatis sesuaikan dengan panjang array
- `array.length` = jumlah elemen (bukan index terakhir!)
- Array 6 elemen -> length = 6 -> index terakhir = 5 -> `i < 6` = benar
- **Pola wajib hafal**: `for (let i = 0; i < array.length; i++)`

> **Analogi Sederhana**: Bayangkan kamu **menghitung jumlah laci di lemari** untuk tahu kapan berhenti. Kalau kamu **hardcode** "berhenti di laci 5", lalu seseorang **menambah laci baru**, kamu tidak akan tahu! Tapi kalau kamu **cek sendiri** jumlah laci setiap kali (`.length`), kamu selalu tahu kapan berhenti, berapapun jumlah lacinya!

![Gambar: Mulai dari 0 + Pakai .length](./images/33-mulai-nol-length.jpg)

---

## BAGIAN 3: Membuat Array Baru dari Loop

### Apa yang terjadi?
Selain membaca array, loop juga bisa **membuat array baru**. Caranya: buat array kosong di luar loop, lalu isi di dalam loop. Ada **dua cara**: pakai index langsung (`types[i] = ...`) atau pakai `.push()` (lebih clean).

### Istilah Teknis:
- **Empty array** = Array tanpa elemen: `[]`. Bayangkan **kotak kosong** — siap diisi.
- **Filling array** = Mengisi array kosong elemen demi elemen di dalam loop. Bayangkan **memasukkan buah ke keranjang satu per satu**.

### Kode — Dua Cara:

```javascript
const jonasArray = ['Jonas', 'Schmedtmann', 46, 'teacher', friends];
const types = [];  // buat array KOSONG

// CARA 1: pakai index langsung
for (let i = 0; i < jonasArray.length; i++) {
  types[i] = typeof jonasArray[i];
}
// types = ['string', 'string', 'number', 'string', 'object']

// CARA 2: pakai push (LEBIH CLEAN)
const types2 = [];
for (let i = 0; i < jonasArray.length; i++) {
  types2.push(typeof jonasArray[i]);
}
// types2 = ['string', 'string', 'number', 'string', 'object']
```

### Cara Kerja (Cara 2 - push):

```
i=0: types2.push(typeof 'Jonas')     -> push('string')   types2 = ['string']
i=1: types2.push(typeof 'Schmedtmann') -> push('string')   types2 = ['string', 'string']
i=2: types2.push(typeof 46)          -> push('number')   types2 = ['string', 'string', 'number']
i=3: types2.push(typeof 'teacher')   -> push('string')   types2 = ['string', 'string', 'number', 'string']
i=4: types2.push(typeof friends)     -> push('object')   types2 = ['string', 'string', 'number', 'string', 'object']
```

### Poin Penting:
- Buat array kosong **di luar loop**: `const arr = []`
- **Cara 1**: `types[i] = nilai` — isi posisi index `i` langsung
- **Cara 2**: `types.push(nilai)` — tambahkan di akhir array
- `push` **lebih clean** dan lebih sering dipakai
- Jangan pakai `unshift` — menambah di awal itu lambat dan urutan jadi salah
- `typeof` berfungsi di dalam loop untuk cek tipe data setiap elemen

> **Analogi Sederhana**: Bayangkan kamu **mengecek setiap barang di kamar** (loop array) dan menulis **jenis barangnya** di daftar baru (array kosong). Buka laci 1 -> "ini buku" -> tulis "buku" di daftar. Buka laci 2 -> "ini baju" -> tulis "baju". Daftar baru = array baru berisi jenis-jenis barang!

![Gambar: Bikin Array Baru dari Loop](./images/33-bikin-array-baru.jpg)

---

## BAGIAN 4: Contoh Praktis — Hitung Umur dari Array

### Apa yang terjadi?
Instruktur menunjukkan contoh **real-world**: loop melalui array tahun lahir, hitung umur untuk setiap tahun, dan simpan hasilnya di array baru. Ini adalah aplikasi **sangat umum** di programming — memproses data array satu per satu.

### Kode:

```javascript
const years = [1991, 2007, 1969, 2020];
const ages = [];  // array kosong untuk simpan hasil

for (let i = 0; i < years.length; i++) {
  ages.push(2037 - years[i]);
}

console.log(ages);  // Output: [46, 30, 68, 17]
```

### Step by Step:

```
i=0: 2037 - years[0] = 2037 - 1991 = 46  -> ages.push(46) -> ages = [46]
i=1: 2037 - years[1] = 2037 - 2007 = 30  -> ages.push(30) -> ages = [46, 30]
i=2: 2037 - years[2] = 2037 - 1969 = 68  -> ages.push(68) -> ages = [46, 30, 68]
i=3: 2037 - years[3] = 2037 - 2020 = 17  -> ages.push(17) -> ages = [46, 30, 68, 17]
```

### Kenapa Butuh Loop?

```javascript
// TIDAK BISA: operasi langsung dengan array
const ages = 2037 - years;  // NaN! Tidak bisa kurangi angka dengan array!

// HARUS: hitung satu per satu pakai loop
const ages = [];
for (let i = 0; i < years.length; i++) {
  ages.push(2037 - years[i]);  // akses elemen individual, baru bisa dihitung
}
```

### Poin Penting:
- Loop melalui array -> proses setiap elemen -> simpan ke array baru
- Tidak bisa operasi aritmatik langsung dengan array (`2037 - years` = `NaN`)
- Harus akses **elemen individual** dengan index: `years[i]`
- `push` hasil ke array baru di setiap iterasi
- Pola ini **sangat umum** di programming — data processing

> **Analogi Sederhana**: Bayangkan kamu **kasir toko**. Ada deretan harga barang (array). Kamu tidak bisa langsung "diskon semua sekalian" — kamu harus **scan satu per satu**, hitung diskonnya, lalu masukkan harga baru ke struk (array baru). Loop = proses scan satu per satu. `2037 - years[i]` = hitung umur untuk tahun lahir saat ini. `push` = masukkan hasil ke struk!

![Gambar: Contoh Praktis Hitung Umur](./images/33-contoh-hitung-umur.jpg)

---

## BAGIAN 5: `continue` Statement — Lewati Iterasi

### Apa yang terjadi?
Instruktur memperkenalkan **`continue`** — statement untuk **keluar dari iterasi saat ini** dan langsung lanjut ke iterasi **berikutnya**. Loop tidak berhenti total, hanya melewati satu iterasi yang tidak memenuhi syarat.

### Istilah Teknis:
- **`continue`** = Statement yang keluar dari iterasi **saat ini** dan lanjut ke iterasi **berikutnya**. Bayangkan **tombol NEXT di playlist** — lewati lagu ini, lanjut ke lagu berikutnya. Playlist tetap jalan.
- **Skip** = Melompati. Bayangkan **skip iklan YouTube** — lewati iklan, lanjut video.

### Kode:

```javascript
const jonasArray = ['Jonas', 'Schmedtmann', 46, 'teacher', friends];

// Hanya cetak elemen yang berupa STRING
for (let i = 0; i < jonasArray.length; i++) {
  if (typeof jonasArray[i] !== 'string') continue;
  // Kalau BUKAN string -> continue = LEWATI iterasi ini!

  console.log(jonasArray[i], 'STRING');
}
```

### Cara Kerja:

```
i=0: typeof 'Jonas' = 'string'      -> bukan !== 'string' -> CETAK! "Jonas STRING"
i=1: typeof 'Schmedtmann' = 'string' -> CETAK! "Schmedtmann STRING"
i=2: typeof 46 = 'number'           -> 'number' !== 'string' = true -> CONTINUE!
     ^^^ iterasi ini dilewati! console.log tidak dijalankan.
i=3: typeof 'teacher' = 'string'     -> CETAK! "teacher STRING"
i=4: typeof friends = 'object'      -> 'object' !== 'string' = true -> CONTINUE!
     ^^^ iterasi ini dilewati!

Output: Jonas STRING, Schmedtmann STRING, teacher STRING
```

### Poin Penting:
- `continue` = keluar dari iterasi **saat ini**, lanjut ke iterasi **berikutnya**
- Loop **tidak berhenti** — tetap lanjut ke iterasi selanjutnya
- Kode **setelah** `continue` di iterasi tersebut **tidak dijalankan**
- Berguna untuk **skip** elemen yang tidak memenuhi kriteria
- Contoh: hanya proses string, lewati number/object/boolean

> **Analogi Sederhana**: Bayangkan **playlist musik**. `continue` itu seperti tombol **NEXT** — lewati lagu yang tidak kamu suka, lanjut ke lagu berikutnya. Playlist **tidak berhenti total** — kamu cuma skip satu lagu. Kalau lagu berikutnya kamu suka -> putar. Kalau tidak -> skip lagi (continue lagi)!

![Gambar: continue Statement](./images/33-continue.jpg)

---

## BAGIAN 6: `break` Statement — Hentikan Loop Total

### Apa yang terjadi?
Berbeda dengan `continue`, **`break`** menghentikan loop **sepenuhnya**. Tidak lanjut ke iterasi berikutnya sama sekali. Loop keluar total dan kode setelah loop dijalankan.

### Istilah Teknis:
- **`break`** = Statement yang **menghentikan loop sepenuhnya**. Bayangkan **tombol STOP di musik player** — bukan skip (next), tapi berhenti total. Playlist selesai, tidak ada lagu berikutnya.
- **Terminate** = Mengakhiri sesuatu secara paksa. `break` = terminate loop.

### Kode:

```javascript
const jonasArray = ['Jonas', 'Schmedtmann', 46, 'teacher', friends];

// Berhenti cetak setelah ketemu NUMBER pertama
for (let i = 0; i < jonasArray.length; i++) {
  if (typeof jonasArray[i] === 'number') break;
  // Kalau NUMBER -> break! HENTIKAN loop total!

  console.log(jonasArray[i]);
}
```

### Cara Kerja:

```
i=0: typeof 'Jonas' = 'string'       -> bukan number -> CETAK! "Jonas"
i=1: typeof 'Schmedtmann' = 'string'  -> bukan number -> CETAK! "Schmedtmann"
i=2: typeof 46 = 'number'            -> 'number' === 'number' = true -> BREAK!
     ^^^ LOOP BERHENTI TOTAL!
i=3: TIDAK DIJALANKAN
i=4: TIDAK DIJALANKAN

Output: Jonas, Schmedtmann
```

### Perbandingan `continue` vs `break`:

| Aspek | `continue` | `break` |
|---|---|---|
| **Efek** | Lewati iterasi ini | Hentikan loop total |
| **Iterasi berikutnya** | Tetap jalan | Tidak jalan |
| **Loop berhenti?** | TIDAK | YA |
| **Analogi** | Tombol NEXT (skip lagu) | Tombol STOP (matikan player) |
| **Kapan dipakai** | Skip elemen tidak qualified | Berhenti saat kondisi terpenuhi |

### Poin Penting:
- `break` = **hentikan loop total**, keluar dari loop sepenuhnya
- Tidak ada iterasi berikutnya setelah `break`
- Kode setelah `break` di iterasi tersebut **tidak dijalankan**
- Berguna saat kita ingin **berhenti mencari** setelah kondisi terpenuhi
- **`continue`** = lewati satu iterasi (NEXT). **`break`** = hentikan loop (STOP)

> **Analogi Sederhana**: Bayangkan kamu **mencari kunci di rumah**. `continue` = kamu buka kamar A, tidak ada -> lewati, lanjut cari di kamar B. `break` = kamu buka kamar A, **KETEMU!** -> berhenti mencari, tidak perlu buka kamar lain. `continue` = "tidak di sini, lanjut cari." `break` = "KETEMU! Berhenti!"

![Gambar: break Statement](./images/33-break.jpg)

---

## RINGKASAN LENGKAP

### Yang Sudah Kita Pelajari:

1. **Loop melalui array**: counter `i` sebagai index, mulai dari 0
2. **Pola wajib**: `for (let i = 0; i < array.length; i++)`
3. **`.length`**: pakai untuk batas loop, jangan hardcode angka
4. **Akses elemen**: `array[i]` di dalam loop
5. **Buat array baru**: buat `[]` kosong di luar loop, isi dengan index atau `push`
6. **Contoh praktis**: hitung umur dari array tahun lahir, simpan ke array baru
7. **`continue`**: lewati iterasi saat ini, lanjut ke berikutnya
8. **`break`**: hentikan loop sepenuhnya

### Tabel Ringkasan:

| Konsep | Penjelasan | Sintaks |
|---|---|---|
| **Loop array** | Akses setiap elemen | `for (let i = 0; i < arr.length; i++)` |
| **Akses elemen** | Ambil elemen saat ini | `arr[i]` |
| **Array kosong** | Buat array siap isi | `const newArr = []` |
| **Isi pakai index** | Isi posisi tertentu | `newArr[i] = nilai` |
| **Isi pakai push** | Tambah di akhir | `newArr.push(nilai)` |
| **continue** | Lewati iterasi | `if (kondisi) continue;` |
| **break** | Hentikan loop | `if (kondisi) break;` |

### Pola Loop Array (WAJIB HAFAL):

```javascript
for (let i = 0; i < array.length; i++) {
  // array[i] = elemen saat ini
  // Lakukan apa pun dengan elemen ini
}
```

### Tips Praktis:

- Selalu pakai `i < array.length`, jangan hardcode angka
- `push` lebih clean dari index assignment untuk mengisi array baru
- `continue` = "skip yang ini, lanjut berikutnya"
- `break` = "berhenti total, keluar dari loop"
- `typeof` di dalam loop untuk cek tipe data setiap elemen

### Analogi Final:

- **Loop array** = buka **laci lemari satu per satu** dari atas
- **Array baru** = **keranjang kosong** yang diisi barang satu per satu
- **`continue`** = tombol **NEXT** di playlist (lewati, lanjut)
- **`break`** = tombol **STOP** di musik player (berhenti total)

---

> **Takeaway Terpenting**: Pahami pola `for (let i = 0; i < array.length; i++)` — ini adalah **snippet kode paling penting** dari lecture ini. Hampir semua pemrosesan data array di programming menggunakan pola ini. Hafalkan dan pahami setiap bagiannya!
