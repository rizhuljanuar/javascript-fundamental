# Event Listener & Event Handler — Reaksi Terhadap Klik

> Transkrip ini adalah **titik balik besar**: untuk pertama kalinya, kode kita **bereaksi** terhadap apa yang user lakukan di halaman web (klik tombol). Konsep kunci: **event** (kejadian), **event listener** (pendengar kejadian), **event handler** (fungsi reaksi). Plus praktek: simpan input ke variabel, konversi string ke number, dan cek skenario "tidak ada input". Dipecah jadi **6 bagian kronologis**.

---

## BAGIAN 1: Apa Itu Event dan Event Listener?

### Apa yang terjadi?
Instruktur perkenalkan konsep dasar. **Event** = sesuatu yang terjadi di halaman (klik mouse, gerak mouse, tekan tombol keyboard). **Event listener** = alat yang "mendengarkan" event tertentu, lalu **menunggu** sampai event itu terjadi. Begitu event terjadi, listener akan **bereaksi** dengan menjalankan kode yang sudah kita siapkan.

### Istilah Teknis:
- **Event** = Kejadian di halaman web. Analoginya **alarm pintu**: berbunyi saat ada yang datang.
- **Event listener** = Alat pendengar yang nunggu event. Bayangkan **satpam mall**: berdiri di pintu, nunggu tamu datang.
- **React** = Bereaksi, melakukan sesuatu sebagai respons. Analoginya **refleks**: tangan kepanasan -> tarik cepat.

### Contoh Event:
- **click** = klik mouse.
- **mousemove** = gerak mouse.
- **keydown** = tekan keyboard.
- (dan ratusan lainnya)

### Poin Penting:
- Event = kejadian di halaman (klik, ketik, gerak mouse).
- Event listener = alat yang nunggu event.
- Begitu event terjadi -> listener **bereaksi** dengan kode siap pakai.
- Ini bikin aplikasi **interaktif**, bukan statis lagi.

![Diagram 1: Event dan Listener](images/40-event-listener.jpg)

---

## BAGIAN 2: Pilih Elemen Target — Tombol `.check`

### Apa yang terjadi?
Sebelum pasang listener, kita harus pilih **elemen mana** yang mau dipasangi. Di HTML ada **dua tombol**: "Check!" dan "Again!". Keduanya pakai class `button`, tapi yang kita mau hanya tombol Check!. Jadi kita pakai class spesifik `.check` agar tidak salah target.

### Istilah Teknis:
- **Button element** = Elemen HTML `<button>` yang bisa diklik. Analoginya **tombol bel pintu**: tekan untuk lakukan sesuatu.
- **Class spesifik vs generik** = `button` = class generik (semua tombol), `check` = class spesifik (hanya tombol Check). Bayangkan **nama orang vs nama lengkap**: "Budi" bisa banyak, "Budi Santoso" lebih spesifik.

### Kode:

```javascript
// Pilih tombol Check (bukan Again)
document.querySelector('.check');
//                      ^^^^^ class spesifik
```

### Poin Penting:
- Listener dipasang di **elemen tertentu**, bukan global.
- HTML punya 2 tombol: Check! dan Again!.
- Class `button` = generik (semua tombol).
- Class `check` = spesifik (hanya tombol Check).
- Pakai `.check` agar pasang listener di tombol yang benar.

![Diagram 2: Pilih Tombol](images/40-pilih-tombol.jpg)

---

## BAGIAN 3: Pasang Listener — `addEventListener`

### Apa yang terjadi?
Setelah elemen dipilih, kita panggil method **`.addEventListener`** di elemen itu. Method ini butuh **2 argumen**:
1. **Tipe event** (string): `'click'`
2. **Event handler** (fungsi): kode reaksi

`addEventListener` = cara **terbaik dan paling umum** untuk dengarkan event (ada cara lain, tapi ini yang direkomendasikan).

### Istilah Teknis:
- **`.addEventListener`** = Method untuk pasang event listener di elemen. Analoginya **daftar satpam**: kamu daftarkan satpam baru di pintu tertentu.
- **First argument (tipe event)** = String nama event, contoh `'click'`. Bayangkan **jenis bel**: "bel depan" vs "bel belakang".
- **Second argument (handler)** = Fungsi yang jalan saat event terjadi.

### Kode:

```javascript
document.querySelector('.check').addEventListener('click', function () {
  console.log('Tombol diklik!');
});
//                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^
//                                   event handler = fungsi reaksi
```

### Poin Penting:
- Method `addEventListener` dipanggil di elemen target.
- **Argumen 1**: tipe event (`'click'`).
- **Argumen 2**: event handler (fungsi).
- `addEventListener` = cara terbaik, paling umum dipakai.

![Diagram 3: addEventListener](images/40-addeventlistener.jpg)

---

## BAGIAN 4: Event Handler — Function sebagai Argumen (Penting!)

### Apa yang terjadi?
Bagian **paling membingungkan** buat pemula: kenapa kita **bisa kirim fungsi sebagai argumen**? Jawabannya: di JavaScript, **fungsi = nilai** (value), sama seperti string atau number. Kalau fungsi = nilai, kita bisa kirim ke fungsi lain sebagai argumen. Inilah konsep **function expression** yang sudah kita pelajari di fundamental.

### Istilah Teknis:
- **Function as value** = Fungsi diperlakukan sebagai nilai. Analoginya **resep di amplop**: resep (fungsi) bisa dimasukkan ke amplop dan dikirim ke orang lain.
- **Function expression** = Cara bikin fungsi sebagai nilai, contoh `const x = function() {...}`. Bayangkan **resep disimpan di laci**: resep itu nilainya, laci adalah variabel.
- **Event handler** = Fungsi yang jalan saat event terjadi. Handler ini **tidak kita panggil sendiri** - JavaScript engine yang panggil saat event terjadi.
- **JavaScript engine** = Mesin di browser yang jalan kode JS (V8 di Chrome). Analoginya **kru panggung**: mereka yang eksekusi sketsa saat sinyal diberikan.

### Yang Penting Dipahami:

```javascript
// CONTOH FUNCTION EXPRESSION (dari fundamental)
const fungsiSaya = function () {
  console.log('halo');
};
// fungsiSaya = nilai fungsi, bisa dipanggil: fungsiSaya()

// DI addEventListener, kita lakukan hal sama,
// tapi fungsi LANGSUNG dikirim tanpa simpan ke variabel:
addEventListener('click', function () {
  console.log('halo');
});
//                      ^^^^^^^^^^^^^^^^^^^
//                      fungsi anonim, langsung dikirim
```

### Poin Penting:
- Fungsi = nilai, bisa dikirim sebagai argumen.
- Event handler = **function expression** yang langsung dikirim ke `addEventListener`.
- **Kita TIDAK memanggil handler sendiri** (tidak pakai `()`).
- Yang memanggil: **JavaScript engine** saat event terjadi.
- Handler disebut juga **callback function** = fungsi yang dipanggil "nanti" oleh pihak lain.

![Diagram 4: Event Handler](images/40-event-handler.jpg)

---

## BAGIAN 5: Praktek — Ambil Input, Konversi ke Number

### Apa yang terjadi?
Sekarang handler diisi kode berguna: ambil value dari input field, simpan ke variabel `guess`. Tapi value dari input **selalu string** (bahkan kalau user ketik angka). Karena kita mau **bandingkan** dengan angka rahasia, kita harus **konversi** dulu ke number pakai `Number()`.

### Istilah Teknis:
- **`const`** = Deklarasi variabel yang nilainya tidak bisa diubah. Analoginya **kontrak tetap**: sekali tulis, tidak bisa diubah lagi.
- **String dari input** = Semua input user di UI masuk sebagai string. Contoh: user ketik `5`, kita dapat `'5'` (teks), bukan `5` (angka).
- **`Number()`** = Function konversi string ke number. `Number('5')` -> `5`. Analoginya **penerjemah**: terjemahkan "lima" (kata) jadi `5` (angka).
- **`typeof`** = Operator untuk cek tipe data. `typeof 5` -> `'number'`, `typeof '5'` -> `'string'`.

### Kode:

```javascript
document.querySelector('.check').addEventListener('click', function () {
  const guess = Number(document.querySelector('.guess').value);
  //              ^^^^^^ konversi string ke number
  console.log(guess, typeof guess);
  // Output kalau input 5: 5 'number' (bukan '5' 'string')
});
```

### Poin Penting:
- Input value **selalu string**, walaupun user ketik angka.
- Pakai `Number()` untuk konversi string -> number.
- `typeof` = cek tipe data (debugging penting).
- Simpan ke `const` kalau nilainya tidak akan diubah.

![Diagram 5: Input dan Konversi](images/40-input-konversi.jpg)

---

## BAGIAN 6: Skenario Pertama — Cek "Tidak Ada Input"

### Apa yang terjadi?
**Aturan emas**: setiap kali ambil input user, **pertama cek apakah ada inputnya**. Kalau user klik tanpa ngisi apa-apa, value input = string kosong, yang dikonversi `Number('')` jadi `0`. Nol adalah **falsy value** (dianggap `false` di kondisi `if`). Untuk bikin blok `if` jalan saat TIDAK ada input, kita pakai **NOT operator** (`!`) untuk membalik false jadi true.

### Istilah Teknis:
- **Falsy value** = Nilai yang dianggap `false` di konteks boolean: `0`, `''`, `null`, `undefined`, `NaN`. Analoginya **tanpa isi**: gelas kosong, tidak ada isinya.
- **Truthy value** = Nilai yang dianggap `true`: angka selain 0, string tidak kosong, object, dll.
- **Boolean coercion** = Konversi otomatis nilai ke boolean di kondisi `if`. Bayangkan **sensor pintu**: yang penting ada/tidak ada orang, bukan siapa orangnya.
- **NOT operator (`!`)** = Operator pembalik boolean. `!false` -> `true`, `!true` -> `false`. Analoginya **negasi**: "tidak" di kalimat.
- **Logic flow** = Alur logika aplikasi. Pertama cek edge case (tidak ada input), baru lanjut ke skenario lain.

### Kode:

```javascript
document.querySelector('.check').addEventListener('click', function () {
  const guess = Number(document.querySelector('.guess').value);
  // guess = 0 kalau input kosong (Number('') = 0)

  if (!guess) {
    //     ^^^^^^ NOT operator: 0 (false) jadi true
    document.querySelector('.message').textContent = 'No number! 🚫';
  }
  // if jalan kalau TIDAK ada input
});
```

### Poin Penting:
- **Pertama selalu cek edge case**: apakah ada input?
- Input kosong -> `Number('')` = `0`.
- Nol = falsy value (dianggap false).
- Pakai `!` (NOT) untuk balik false jadi true.
- Blok `if` jalan kalau TIDAK ada input.
- **Next video**: implement skenario lain (tebakan benar, terlalu rendah/tinggi).

![Diagram 6: Skenario Tidak Ada Input](images/40-tidak-ada-input.jpg)

---

## RANGKUMAN AKHIR

### Alur Event Handling (4 Langkah):

1. **Pilih elemen target** - `document.querySelector('.check')`.
2. **Pasang listener** - `.addEventListener('click', ...)`.
3. **Definisi handler** - fungsi reaksi, dikirim sebagai argumen ke-2.
4. **Engine panggil saat event** - JavaScript engine yang eksekusi handler saat klik terjadi.

### Konsep Kunci:

| Konsep | Analogi |
|--------|---------|
| Event | Alarm pintu berbunyi |
| Event listener | Satpam nunggu di pintu |
| Event handler | Instruksi satpam saat tamu datang |
| Function as value | Resep di amplop, bisa dikirim |
| `Number()` | Penerjemah "lima" -> 5 |
| NOT operator `!` | Negasi "tidak" |

### Yang WAJIB Diingat:

> 1. **Fungsi adalah nilai**. Bisa dikirim sebagai argumen seperti string/number.
> 2. **Handler tidak kita panggil sendiri**. JavaScript engine yang panggil saat event terjadi.
> 3. **Input selalu string**. Pakai `Number()` untuk konversi kalau mau operasi matematika.
> 4. **Cek edge case pertama**. Apakah ada input? Pakai `!` untuk cek "tidak ada".

### Analogi Penutup:

Bayangkan aplikasi = **restoran**.
- **Tombol Check** = bel di meja kasir.
- **Event listener** = kasir yang dengarkan bel.
- **Event handler** = prosedur kasir: terima pesanan, hitung, kasih struk.
- **JavaScript engine** = kasir yang eksekusi prosedur (bukan kamu sebagai pemilik).
- **Input value** = pesanan dari pelanggan (masuk sebagai kata, perlu diproses).
- **`Number()`** = kasir hitung "5" jadi 5 porsi.
- **Cek "tidak ada pesanan"** = kasir tanya dulu "ada pesanan?" sebelum proses.

> **Pesan inti**: Event handling = jembatan antara user dan kode. User lakukan event, listener dengar, engine eksekusi handler. Tanpa ini, aplikasi hanya pajangan statis.

![Diagram 7: Rangkuman](images/40-rangkuman.jpg)
