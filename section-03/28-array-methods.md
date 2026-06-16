# Array Methods (Operasi Dasar pada Array)

> Transkrip ini memperkenalkan **array methods** — function bawaan JavaScript yang bisa dipanggil langsung pada array. Kita belajar 6 method dasar: `push`, `unshift` (tambah elemen), `pop`, `shift` (hapus elemen), `indexOf` (cari posisi), dan `includes` (cek keberadaan). Method ini adalah fondasi untuk mengelola array di JavaScript.

---

## BAGIAN 1: Apa Itu Array Methods?

### Apa yang terjadi?
Instruktur menjelaskan konsep **methods**. Method adalah function bawaan JavaScript yang **menempel** pada array. Kita memanggilnya dengan menulis `namaArray.namaMethod()`. Tanda titik (`.`) berarti method "menempel" pada array tersebut.

### Istilah Teknis:
- **Method** = Function yang menempel pada object/data structure. Bayangkan method seperti **tombol di mesin** — mesinnya array, tombolnya method. Tekan tombol `push()`, mesin tambah elemen.
- **Built-in function** = Function yang sudah disediakan JavaScript, tidak perlu kita buat sendiri. Bayangkan seperti **fitur bawaan HP** — kamera, alarm, kalkulator sudah ada, tinggal pakai.
- **Dot notation** = Cara memanggil method: `namaArray.namaMethod()`. Titik berarti "milik". `friends.push()` = "push milik friends".

### Kode:

```javascript
const friends = ['Michael', 'Steven', 'Peter'];

friends.push('Jay');
// ^^^^^^^         ^^^^
// array           method = function
// "push menempel pada friends"
```

### Poin Penting:
- Method = function bawaan JavaScript yang dipanggil pada array
- Sintaks: `namaArray.namaMethod()` — titik berarti method menempel pada array
- Method adalah **function** — bisa terima argument dan bisa return nilai
- JavaScript punya **banyak sekali** array methods (ada section khusus untuk ini nanti)
- 6 method dasar yang akan kita pelajari: `push`, `unshift`, `pop`, `shift`, `indexOf`, `includes`

> **Analogi Sederhana**: Bayangkan array itu **mesin pengolah** (seperti mesin kopi). Method itu **tombol-tombol** di mesin. Tombol `push()` = tambah bubuk kopi. Tombol `pop()` = buang kopi terakhir. Tombol `includes()` = cek apakah ada gula. Kamu tinggal **tekan tombol**, mesin yang kerjakan!

![Gambar: Apa Itu Array Methods](./images/28-apa-itu-methods.jpg)

---

## BAGIAN 2: push() dan unshift() — Menambah Elemen

### Apa yang terjadi?
Dua method pertama untuk **menambah** elemen. `push()` menambah di **akhir** array, `unshift()` menambah di **awal** array. Keduanya butuh argument (elemen yang ditambahkan) dan keduanya mengembalikan **panjang array baru**.

### Istilah Teknis:
- **push()** = Method yang menambah elemen di **akhir** array. Bayangkan seperti **orang baru datang dan ikut antrian dari belakang**. Argument = nama orang yang mau ikut.
- **unshift()** = Method yang menambah elemen di **awal** array. Bayangkan seperti **orang nyerobot antrian dari depan**. Argument = nama orang yang nyerobot.
- **Return value** = Nilai yang dikembalikan method. `push` dan `unshift` mengembalikan **panjang array baru** (jumlah elemen setelah penambahan).

### Kode:

```javascript
const friends = ['Michael', 'Steven', 'Peter'];

// push - tambah di AKHIR
friends.push('Jay');
console.log(friends);  // ['Michael', 'Steven', 'Peter', 'Jay']

// push bisa return panjang array baru
const newLength = friends.push('Bob');
console.log(newLength);  // 5

// unshift - tambah di AWAL
friends.unshift('John');
console.log(friends);  // ['John', 'Michael', 'Steven', 'Peter', 'Jay', 'Bob']
```

### Poin Penting:
- `push(elemen)` = tambah elemen di **belakang** array
- `unshift(elemen)` = tambah elemen di **depan** array
- Keduanya **butuh argument** (elemen yang akan ditambahkan)
- Keduanya **mutasi** array asli (mengubahnya langsung)
- Keduanya **return panjang array baru** — jarang dipakai, tapi bisa disimpan di variabel kalau perlu

> **Analogi Sederhana**: Bayangkan **antrian kasir**. `push` = orang baru datang dan **masuk antrian dari belakang** (sabar antri). `unshift` = orang **nyerobot antrian ke paling depan** (nakal!). Keduanya bikin antrian **lebih panjang**. Panjang antrian baru = return value dari push/unshift.

![Gambar: push dan unshift](./images/28-push-unshift.jpg)

---

## BAGIAN 3: pop() dan shift() — Menghapus Elemen

### Apa yang terjadi?
Dua method untuk **menghapus** elemen. `pop()` menghapus elemen **terakhir**, `shift()` menghapus elemen **pertama**. Keduanya **tidak butuh argument** dan mengembalikan **elemen yang dihapus**. Hati-hati: `shift` hapus, `unshift` tambah — jangan tertukar!

### Istilah Teknis:
- **pop()** = Method yang hapus elemen **terakhir**. Bayangkan seperti **orang terakhir di antrian pulang**. Tidak butuh argument karena jelas yang terakhir yang pergi.
- **shift()** = Method yang hapus elemen **pertama**. Bayangkan seperti **orang terdepan selesai dilayani dan pergi**. Tidak butuh argument.
- **Return removed element** = `pop` dan `shift` mengembalikan **elemen yang dihapus**, bukan panjang array. Bayangkan seperti kasir kasih tahu "Si Peter sudah pergi".

### Kode:

```javascript
const friends = ['John', 'Michael', 'Steven', 'Peter', 'Jay'];

// pop - hapus elemen TERAKHIR
friends.pop();  // hapus 'Jay', tidak butuh argument!
console.log(friends);  // ['John', 'Michael', 'Steven', 'Peter']

// pop bisa return elemen yang dihapus
const popped = friends.pop();  // hapus 'Peter'
console.log(popped);    // 'Peter'
console.log(friends);   // ['John', 'Michael', 'Steven']

// shift - hapus elemen PERTAMA
friends.shift();  // hapus 'John'
console.log(friends);  // ['Michael', 'Steven']
```

### Poin Penting:
- `pop()` = hapus elemen **terakhir** — tidak butuh argument
- `shift()` = hapus elemen **pertama** — tidak butuh argument
- Keduanya **return elemen yang dihapus** (bukan panjang array!)
- **JANGAN TERTUKAR**: `shift` = hapus, `unshift` = tambah
- Instruktur sendiri sempat salah: pakai `unshift` untuk hapus — ternyata yang benar `shift`!

> **Analogi Sederhana**: Bayangkan **antrian kasir** lagi. `pop()` = **orang paling belakang** kapok dan pulang. `shift()` = **orang paling depan** selesai bayar dan pergi. Kasir kasih tahu kamu siapa yang pergi = return value. Bedakan: `pop`/`push` kerja di **belakang**, `shift`/`unshift` kerja di **depan**.

![Gambar: pop dan shift](./images/28-pop-shift.jpg)

---

## BAGIAN 4: indexOf() — Mencari Posisi Elemen

### Apa yang terjadi?
Method `indexOf()` mencari **di posisi mana** (index) suatu elemen berada di array. Kalau ditemukan, return nomor index. Kalau **tidak ditemukan**, return **-1**.

### Istilah Teknis:
- **indexOf()** = Method yang mencari posisi elemen di array. Bayangkan seperti **tanya kasir**: "Steven ada di laci nomor berapa?" Kasir jawab nomor lacinya, atau -1 kalau tidak ada.
- **Return -1** = Penanda bahwa elemen **tidak ditemukan**. Hati-hati: -1 BUKAN index terakhir! -1 berarti "tidak ada sama sekali".

### Kode:

```javascript
const friends = ['Michael', 'Steven', 'Peter'];
//                  [0]       [1]       [2]

console.log(friends.indexOf('Steven'));  // Output: 1
// Steven ada di index 1 (posisi kedua)

console.log(friends.indexOf('Bob'));     // Output: -1
// Bob tidak ada di array -> return -1
```

### Poin Penting:
- `indexOf(elemen)` = cari di index mana elemen berada
- Kalau ditemukan: return **nomor index** (0, 1, 2, dst.)
- Kalau tidak ditemukan: return **-1**
- **-1 = tidak ada** — bukan index terakhir!
- Method ini butuh **argument** = nama elemen yang dicari

> **Analogi Sederhana**: Bayangkan kamu ke **perpustakaan** dan tanya librarian: "Buku Steven ada di rak nomor berapa?" Kalau ada, librarian jawab: "Rak nomor 1." Kalau tidak ada, librarian bilang: "-1, tidak ada buku itu." `-1` adalah cara programming bilang "TIDAK DITEMUKAN".

![Gambar: indexOf](./images/28-indexof.jpg)

---

## BAGIAN 5: includes() — Cek Apakah Elemen Ada (ES6)

### Apa yang terjadi?
Method `includes()` adalah cara **modern (ES6)** untuk cek apakah elemen ada di array. Alih-alih return nomor index, `includes` return **true** kalau ada dan **false** kalau tidak ada. Ini **lebih berguna** dari `indexOf`! Tapi hati-hati: `includes` pakai **strict equality** — angka `23` tidak sama dengan string `'23'`.

### Istilah Teknis:
- **includes()** = Method ES6 yang cek keberadaan elemen. Return `true` atau `false`. Bayangkan seperti **tanya yes/no**: "Steven ada?" -> "Ya!" atau "Bob ada?" -> "Tidak."
- **Boolean** = Nilai `true` atau `false`. Bayangkan **lampu**: cuma bisa nyala (true) atau mati (false).
- **Strict equality** = Perbandingan yang **tidak melakukan type coercion**. `23` (number) tidak sama dengan `'23'` (string) karena tipe datanya berbeda. `===` operator. Bayangkan **pintu keamanan**: cek tidak cuma wajah, tapi juga ID card. Tipe harus cocok persis!

### Kode:

```javascript
const friends = ['Michael', 'Steven', 'Peter'];

console.log(friends.includes('Steven'));  // true
console.log(friends.includes('Bob'));     // false

// HATI-HATI: strict equality!
friends.push(23);                  // tambah angka 23 (number)
console.log(friends.includes(23));    // true - tipe cocok!
console.log(friends.includes('23'));  // false - string != number!
```

### Poin Penting:
- `includes(elemen)` = cek apakah elemen **ada** di array
- Return **boolean**: `true` (ada) atau `false` (tidak ada)
- **Lebih modern dan berguna** dari `indexOf` — tidak perlu cek -1
- Pakai **strict equality** (tidak ada type coercion)
- `23` (number) **tidak sama** dengan `'23'` (string) di `includes`!
- Ini method **ES6** — lebih baru dari `indexOf`

> **Analogi Sederhana**: Bayangkan **satpam mall**. `indexOf` = kamu tanya "Steven di lantai berapa?" Satpam jawab nomor lantai atau -1. `includes` = kamu tanya "Steven ada di mall?" Satpam cuma jawab **YA** atau **TIDAK**. Lebih simpel! Tapi satpam `includes` itu **sangat teliti** — dia cek KTP. Kalau KTP tulisannya "23" (teks) tapi kamu bilang 23 (angka), dia bilang **TIDAK COCOK**. Tipe data harus sama persis!

![Gambar: includes](./images/28-includes.jpg)

---

## BAGIAN 6: includes() untuk If-Else (Conditionals)

### Apa yang terjadi?
Kegunaan **terbesar** `includes` adalah untuk **kondisi if-else**. Karena `includes` return boolean (`true`/`false`), kita bisa langsung pakai di dalam `if()`. Ini cara yang **natural dan readable** untuk cek keberadaan elemen.

### Istilah Teknis:
- **Conditional** = Kode yang menjalankan aksi berdasarkan kondisi `true`/`false`. Bayangkan **rambu perempatan**: kalau lampu hijau (true), jalan. Kalau merah (false), berhenti.
- **Boolean in if** = `if(true)` = kode di `{}` jalan. `if(false)` = kode di `{}` tidak jalan. `includes` langsung menghasilkan boolean untuk if!

### Kode:

```javascript
const friends = ['Michael', 'Steven', 'Peter'];

// includes return true/false -> langsung dipakai di if!
if (friends.includes('Steven')) {
  console.log('Anda punya teman bernama Steven');
}
// Output: "Anda punya teman bernama Steven"
// karena friends.includes('Steven') = true

if (friends.includes('Peter')) {
  console.log('Anda punya teman bernama Peter');
}
// Output: "Anda punya teman bernama Peter"

if (friends.includes('Bob')) {
  console.log('Anda punya teman bernama Bob');
}
// TIDAK ada output! Karena friends.includes('Bob') = false
```

### Poin Penting:
- `includes` return **boolean** -> langsung cocok untuk `if`
- `if (friends.includes('Steven'))` = kalau Steven ada di array, jalankan kode
- **Cara paling natural** untuk cek keberadaan elemen
- Lebih **readable** dari `if (friends.indexOf('Steven') !== -1)`
- Ini adalah **use case terbesar** dari method `includes`

> **Analogi Sederhana**: Bayangkan **ponsel kamu cek kontak**. `includes('Steven')` = cek "Steven ada di kontak?" Kalau **ada** (true), tampilkan "Anda punya teman Steven." Kalau **tidak ada** (false), tidak tampilkan apa-apa. Sama seperti `if` bekerja — kondisi true = jalan, false = diam!

![Gambar: includes untuk If-Else](./images/28-includes-if-else.jpg)

---

## BAGIAN 7: Ringkasan 6 Method + Return Values

### Apa yang terjadi?
Instruktur merangkum semua 6 method dasar yang dipelajari. Setiap method punya **return value** yang berbeda — penting untuk tahu apa yang dikembalikan setiap method.

### Tabel Ringkasan:

| Method | Fungsi | Butuh Argument? | Return Value |
|---|---|---|---|
| `push(elemen)` | Tambah di **belakang** | Ya | Panjang array baru |
| `unshift(elemen)` | Tambah di **depan** | Ya | Panjang array baru |
| `pop()` | Hapus di **belakang** | Tidak | Elemen yang dihapus |
| `shift()` | Hapus di **depan** | Tidak | Elemen yang dihapus |
| `indexOf(elemen)` | Cari **posisi** elemen | Ya | Index atau -1 |
| `includes(elemen)` | Cek **ada atau tidak** | Ya | `true` atau `false` |

### Poin Penting:
- **Pasangan**: `push` <-> `pop` (kerja di akhir), `unshift` <-> `shift` (kerja di awal)
- **Tambah** = `push` / `unshift` = butuh argument, return panjang array
- **Hapus** = `pop` / `shift` = tanpa argument, return elemen yang dihapus
- **Cari** = `indexOf` / `includes` = butuh argument
- `includes` pakai **strict equality**, `indexOf` tidak
- `includes` lebih **modern** dan lebih sering dipakai dari `indexOf`
- Method ini **mutasi** array asli (kecuali `indexOf` dan `includes` yang hanya membaca)

> **Analogi Sederhana**: Hafalkan pasangan ini:
> - `push`/**`pop`** = kerja di **BELAKANG** antrian (push = tambah, pop = hapus)
> - `unshift`/**`shift`** = kerja di **DEPAN** antrian (unshift = tambah, shift = hapus)
> - `indexOf`/**`includes`** = **CARI** orang di antrian
>
> Trik hafal: **un**shift = **un**tuk **menamBAH**. shift = **mengeceR** (hapus). Kalau ada "un" = tambah!

![Gambar: Ringkasan 6 Method](./images/28-ringkasan-6-method.jpg)

---

## BAGIAN 8: Peta Visual — Push/Pop/Shift/Unshift dalam Aksi

### Apa yang terjadi?
Mari kita lihat **visual** bagaimana 4 method (push, pop, shift, unshift) bekerja pada array yang sama, langkah demi langkah.

### Step-by-Step Visual:

```
AWAL:    [Michael]  [Steven]  [Peter]
              ^                    ^
            DEPAN              BELAKANG

1. unshift('John')  ->  [John] [Michael] [Steven] [Peter]
                          ^
                        baru di DEPAN

2. shift()          ->  [Michael] [Steven] [Peter]
                          ^                ^
                        John dihapus     masih di belakang

3. push('Jay')      ->  [Michael] [Steven] [Peter] [Jay]
                                                     ^
                                                  baru di BELAKANG

4. pop()            ->  [Michael] [Steven] [Peter]
                                                     ^
                                                  Jay dihapus
```

### Kode Lengkap:

```javascript
let friends = ['Michael', 'Steven', 'Peter'];
//              [0]         [1]        [2]

friends.unshift('John');     // tambah John di awal
console.log(friends);        // ['John', 'Michael', 'Steven', 'Peter']

friends.shift();             // hapus John dari awal
console.log(friends);        // ['Michael', 'Steven', 'Peter']

friends.push('Jay');         // tambah Jay di akhir
console.log(friends);        // ['Michael', 'Steven', 'Peter', 'Jay']

friends.pop();               // hapus Jay dari akhir
console.log(friends);        // ['Michael', 'Steven', 'Peter']
// Kembali ke awal!
```

### Poin Penting:
- `unshift` dan `shift` kerja di **DEPAN** (awal array)
- `push` dan `pop` kerja di **BELAKANG** (akhir array)
- Method tambah (`push`, `unshift`) butuh argument
- Method hapus (`pop`, `shift`) tidak butuh argument
- `unshift` lalu `shift` = kembali ke kondisi semula (netral)
- `push` lalu `pop` = kembali ke kondisi semula (netral)

> **Analogi Sederhana**: Bayangkan **antrian di bank**:
> - `unshift('John')` = John **nyerobot** ke depan antrian
> - `shift()` = orang **terdepan selesai** dan pergi
> - `push('Jay')` = Jay **datang** dan ikut antrian dari belakang
> - `pop()` = orang **terbelakang** kapok dan pulang
>
> Setiap operasi mengubah susunan antrian. `unshift` + `shift` = saling membatalkan (John masuk lalu keluar). Sama dengan `push` + `pop`!

![Gambar: Peta Visual 4 Method](./images/28-peta-visual-method.jpg)

---

## RINGKASAN LENGKAP

### Yang Sudah Kita Pelajari:

1. **Method** = function bawaan yang menempel pada array, dipanggil dengan `namaArray.method()`
2. **push(elemen)** = tambah elemen di **akhir** array, return panjang baru
3. **unshift(elemen)** = tambah elemen di **awal** array, return panjang baru
4. **pop()** = hapus elemen **terakhir**, return elemen yang dihapus, tanpa argument
5. **shift()** = hapus elemen **pertama**, return elemen yang dihapus, tanpa argument
6. **indexOf(elemen)** = cari posisi elemen, return index atau -1 kalau tidak ada
7. **includes(elemen)** = cek ada/tidak, return true/false, pakai strict equality
8. **includes + if** = use case terbesar untuk kondisi if-else
9. Method **mutasi** array asli (push, pop, shift, unshift)
10. **Jangan tertukar**: shift = hapus, unshift = tambah

### Tips Menghafal:

| Operasi | Depan (Awal) | Belakang (Akhir) |
|---|---|---|
| **Tambah** | `unshift(elemen)` | `push(elemen)` |
| **Hapus** | `shift()` | `pop()` |

- `un`-shift = ada "un" = **tambah** (un = uno = satu lagi)
- shift = **hapus** (geser keluar)
- push = **dorong masuk** dari belakang
- pop = **pelet** / peletup / keluar dari belakang

### Analogi Final:

Array itu **antrian orang**. Method itu **instruksi** untuk mengatur antrian:
- `push` = "Masuk antrian dari belakang!"
- `pop` = "Kamu di belakang, pulang!"
- `unshift` = "Kamu, nyerobot ke depan!"
- `shift` = "Kamu di depan, keluar!"
- `indexOf` = "Steven di posisi nomor berapa?"
- `includes` = "Steven ada di antrian? Ya atau tidak?"

---

> **Selanjutnya:** Coding challenge berikutnya menunggu! Kamu akan mempraktikkan array methods untuk menyelesaikan soal. Masih banyak method lain yang akan dipelajari di section khusus array di masa depan.
