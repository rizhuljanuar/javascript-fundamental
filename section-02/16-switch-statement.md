# Switch Statement di JavaScript

> Transkrip ini menjelaskan **switch statement** — cara alternatif untuk menulis if/else yang panjang, ketika kita ingin membandingkan **satu nilai** dengan **banyak opsi**. Cocok untuk situasi seperti memetakan hari ke aktivitas.

---

## BAGIAN 1: Apa itu Switch Statement?

### Apa yang terjadi?
Instruktur memperkenalkan switch statement sebagai alternatif yang **lebih bersih** dari if/else dengan banyak `else if`. Digunakan ketika kita cuma mau membandingkan **satu nilai** terhadap **banyak pilihan**.

### Istilah Teknis:
- **Switch Statement** = Struktur kontrol yang membandingkan satu nilai terhadap banyak opsi (`case`). Bayangkan **mesin vending** — kamu masukkan uang (nilai), lalu pencet tombol A1/A2/A3 (case). Setiap tombol mengeluarkan minuman berbeda.
- **Case** = Opsi yang dicocokkan. Seperti tombol di vending machine.
- **Break** = Perintah "berhenti". Tanpa ini, kode terus jalan ke case berikutnya!
- **Default** = Opsi terakhir kalau semua case tidak cocok. Seperti **"uang kembali"** di vending machine.

### Switch vs If/Else:

| Aspek | Switch | If/Else |
|-------|--------|---------|
| Kegunaan | 1 nilai vs banyak opsi | Kondisi apapun |
| Perbandingan | Strict `===` otomatis | Bisa `>`, `<`, `>=`, `===`, dll |
| Kode | Lebih bersih, mudah dibaca | Banyak repetisi `day === ...` |
| Grouping | Case berurutan tanpa break | Harus pakai `||` operator |
| Popularitas | Makin jarang dipakai | Lebih umum |

### Poin Penting:
- Switch dirancang **khusus untuk equality comparison** (perbandingan sama dengan)
- Bisa technically dipakai untuk perbandingan lain dengan workaround, tapi **bukan tujuannya**
- Di dunia nyata, data biasanya datang dari **user input**, bukan hard-coded
- Switch **makin jarang** dipakai, tapi tetap penting untuk dipahami

> **Analogi Sederhana**: Bayangkan kamu di **restoran** dan mau pesan menu. Kamu bilang angka (1 = nasi goreng, 2 = mie goreng, 3 = ayam goreng, selain itu = "tidak ada di menu"). Itu switch! Kalau if/else, pelayan nanya satu-satu: "Mau nasi goreng? Nggak? Mie goreng? Nggak? Ayam goreng?"

![Gambar: Switch vs If/Else](./images/16-switch-vs-ifelse.jpg)

---

## BAGIAN 2: Anatomi Switch Statement

### Apa yang terjadi?
Instruktur menulis switch statement lengkap dan menjelaskan setiap bagiannya.

### Struktur Dasar:

```javascript
switch (value) {
  case 'option1':
    // kode dijalankan kalau value === 'option1'
    break;
  case 'option2':
    // kode dijalankan kalau value === 'option2'
    break;
  default:
    // kode kalau semua case tidak cocok
}
```

### Bagian-bagian:

| Bagian | Penjelasan | Ingat! |
|--------|------------|--------|
| `switch (value)` | Nilai yang ingin dicek | Bisa variabel apapun |
| `case 'option':` | Opsi yang dicocokkan | Pakai **titik dua `:`** bukan titik koma `;` |
| Kode setelah case | Dijalankan kalau cocok | **Tidak perlu** kurung kurawal `{}` |
| `break;` | **WAJIB!** Stop eksekusi | Tanpa ini, kode jalan terus (fall-through!) |
| `default:` | Kalau semua tidak cocok | Seperti `else` di if/else |

### Contoh Kode:

```javascript
const day = 'Monday';

switch (day) {
  case 'Monday':                       // pakai : (titik dua)
    console.log('Plan course structure');
    console.log('Go to coding meetup');
    break;                              // WAJIB!
  case 'Tuesday':
    console.log('Prepare theory videos');
    break;
  case 'Wednesday':                    // grouping (lihat bagian 3)
  case 'Thursday':
    console.log('Write code examples');
    break;
  case 'Friday':
    console.log('Record videos');
    break;
  case 'Saturday':
  case 'Sunday':
    console.log('Enjoy the weekend');
    break;
  default:                             // seperti else
    console.log('Not a valid day');
}
```

### Poin Penting:
- Sintaks switch **tidak biasa** — berbeda dari apapun di JavaScript, tapi begitulah adanya
- Case pakai **titik dua `:`** — BUKAN titik koma `;`! Sering salah tulis!
- Bisa jalankan **lebih dari 1 baris** kode tanpa kurung kurawal
- **`break;` WAJIB** di setiap case — lupa break = bug!
- Switch melakukan **strict comparison** (`===`) — tipe data harus sama persis

> **Analogi Sederhana**: Bayangkan switch itu **koridor hotel**. Kamu masuk koridor (switch), cek nomor kamar (case). Kalau ketemu kamarmu, masuk dan kunci pintu (break). Kalau tidak break, kamu terus jalan masuk ke kamar orang lain (fall-through)!

![Gambar: Anatomi Switch](./images/16-anatomi-switch.jpg)

---

## BAGIAN 3: Grouping Cases — 2 Nilai, 1 Kode

### Apa yang terjadi?
Instruktur menunjukkan **trik keren**: menjalankan kode yang sama untuk dua case berbeda, tanpa perlu logical operator!

### Cara Grouping:

```javascript
case 'Wednesday':    // <- tidak ada kode, tidak ada break
case 'Thursday':     // <- jatuh ke sini
  console.log('Write code examples');
  break;
```

### Cara Kerjanya:
1. JavaScript cek `case 'Wednesday'` — kalau cocok, **tidak ada break**, jadi jatuh ke bawah
2. Sampai `case 'Thursday'` — kode dijalankan, lalu `break;` menghentikan
3. Hasilnya: Wednesday DAN Thursday menjalankan **kode yang sama**!

### Bandingkan dengan If/Else:

```javascript
// Dengan switch: GROUPING (clean)
case 'Wednesday':
case 'Thursday':
  console.log('Write code examples');
  break;

// Dengan if/else: pakai OR operator (lebih panjang)
} else if (day === 'Wednesday' || day === 'Thursday') {
  console.log('Write code examples');
}
```

### Poin Penting:
- Grouping terjadi **secara alami** karena fall-through behavior
- Tidak perlu logical operator (`||`) seperti di if/else
- Ini salah satu **keunggulan switch** — lebih clean untuk kasus ini
- Pastikan tetap ada `break;` setelah kode grouping!

> **Analogi Sederhana**: Grouping itu seperti **dua pintu masuk ke ruangan yang sama**. Kamu bisa masuk lewat pintu Wednesday ATAU pintu Thursday — keduanya membawamu ke ruangan yang sama ("Write code examples").

---

## BAGIAN 4: Bahaya tanpa Break! (Fall-through)

### Apa yang terjadi?
Instruktur mendemonstrasikan apa yang terjadi kalau `break;` **dihapus**. Ini salah satu bug paling umum di switch!

### Demonstrasi:

```javascript
const day = 'Monday';

switch (day) {
  case 'Monday':
    console.log('Plan course');
    // break;  <- DIHAPUS!
  case 'Tuesday':
    console.log('Prepare videos');
    break;
  case 'Wednesday':
    console.log('Write examples');
    break;
}

// Output:
// "Plan course"         <- dari case Monday (benar)
// "Prepare videos"      <- dari case Tuesday (SALAH! seharusnya tidak muncul!)
```

### Kenapa ini terjadi?

```
ALUR FALL-THROUGH:

case 'Monday': cocok! -> jalankan "Plan course"
                tidak ada break -> TERUS JALAN!
case 'Tuesday': -> jalankan "Prepare videos" (padahal salah!)
                ada break -> BERHENTI di sini
```

- Tanpa `break;`, JavaScript **terus menjalankan** semua kode di case berikutnya
- Ini disebut **fall-through** — kode "jatuh" ke case berikutnya
- Akan terus berlanjut sampai ketemu `break;` atau sampai akhir switch

### Poin Penting:
- **SELALU tulis `break;`** di akhir setiap case!
- Lupa `break;` = bug yang **sangat susah ditemukan** karena tidak ada error message
- Satu-satunya waktu **tanpa break** yang boleh = grouping cases
- Di kode produksi, beberapa programmer sengaja tidak pakai break (sangat jarang dan harus dikomentari)

> **Analogi Sederhana**: Bayangkan `break;` itu **lampu merah** di jalan. Kalau tidak ada lampu merah, mobilmu terus jalan dan masuk ke gang lain (case berikutnya). Bahaya! Pastikan selalu ada lampu merah di setiap perhentian!

![Gambar: Grouping & Break](./images/16-grouping-break.jpg)

---

## BAGIAN 5: Switch ke If/Else — Terjemahan

### Apa yang terjadi?
Instruktur menantang viewer untuk menulis ulang logika switch yang sama dalam bentuk if/else. Ini latihan yang bagus untuk memahami hubungan keduanya.

### Tantangan:
"Pause video ini dan coba tulis switch statement di atas sebagai if/else!"

### Jawaban — If/Else Equivalent:

```javascript
const day = 'Monday';

if (day === 'Monday') {
  console.log('Plan course structure');
  console.log('Go to coding meetup');
} else if (day === 'Tuesday') {
  console.log('Prepare theory videos');
} else if (day === 'Wednesday' || day === 'Thursday') {
  //                          ^^ OR operator untuk grouping!
  console.log('Write code examples');
} else if (day === 'Friday') {
  console.log('Record videos');
} else if (day === 'Saturday' || day === 'Sunday') {
  //                          ^^ grouping weekend juga!
  console.log('Enjoy the weekend');
} else {
  console.log('Not a valid day');
}
```

### Perbandingan Detail:

| Fitur | Switch | If/Else |
|-------|--------|---------|
| Grouping Wed+Thu | `case 'Wed': case 'Thu':` | `day === 'Wed' \|\| day === 'Thu'` |
| Grouping Sat+Sun | `case 'Sat': case 'Sun':` | `day === 'Sat' \|\| day === 'Sun'` |
| Default/else | `default:` | `else { }` |
| Perbandingan | Otomatis strict `===` | Manual tulis `===` |
| Break | WAJIB | Tidak perlu (blok otomatis terpisah) |
| Repetisi | Sedikit | Banyak `day === ...` |

### Kenapa Wednesday/Thursday pakai `||` (OR) bukan `&&` (AND)?

```javascript
// BENAR: OR
day === 'Wednesday' || day === 'Thursday'
// Hari ini TIDAK BISA jadi Wednesday DAN Thursday sekaligus!
// Tapi bisa jadi salah satunya, jadi OR yang benar

// SALAH: AND
day === 'Wednesday' && day === 'Thursday'
// Ini TIDAK MUNGKIN! Tidak ada hari yang Wednesday SEKALIGUS Thursday!
```

### Poin Penting:
- Kedua cara menghasilkan **output yang persis sama**
- Switch **lebih mudah dibaca** untuk kasus ini (menurut instruktur)
- If/else **lebih banyak kode repetitif** — `day ===` ditulis berulang-ulang
- Semua perbandingan pakai **strict `===`** — switch melakukannya otomatis
- Tidak ada yang "lebih benar" — tergantung preferensi pribadi
- Switch **makin jarang dipakai** di kode modern, tapi tetap penting dipahami

> **Analogi Sederhana**: Bayangkan switch itu **terjemahan bahasa Inggris** dan if/else itu **terjemahan bahasa Jepang** — kedua-duanya mengatakan hal yang sama, cuma pakai bahasa (sintaks) yang berbeda!

![Gambar: Switch vs If/Else Code](./images/16-switch-vs-ifelse-code.jpg)

---

## BAGIAN 6: Recap — Ringkasan Lengkap

### Semua Konsep yang Dipelajari:

| Konsep | Penjelasan | Analogi |
|--------|------------|---------|
| **switch** | Alternatif if/else untuk 1 nilai vs banyak opsi | Mesin vending |
| **case** | Opsi yang dicocokkan (pakai titik dua `:`) | Tombol vending |
| **break** | WAJIB! Stop eksekusi. Lupa = fall-through! | Lampu merah |
| **default** | Kalau semua case tidak cocok (seperti else) | Uang kembali |
| **grouping** | 2 case tanpa break = kode sama | 2 pintu ke ruangan yang sama |
| **strict ===** | Switch otomatis pakai strict comparison | Sidik jari, bukan mirip-mirip |

### Cheat Sheet:

```javascript
// STRUKTUR DASAR
switch (value) {
  case 'option1':
    // kode
    break;                    // WAJIB!
  case 'option2':
    // kode
    break;
  case 'optA':               // GROUPING
  case 'optB':
    // kode untuk optA ATAU optB
    break;
  default:
    // kalau semua tidak cocok
}

// EQUIVALENT IF/ELSE
if (value === 'option1') {
  // kode
} else if (value === 'optA' || value === 'optB') {
  // grouping -> pakai || (OR)
} else {
  // default -> else
}
```

### Hal-hal yang Harus Diingat:

1. **`break;` WAJIB** — tanpa ini, fall-through terjadi
2. **Strict `===`** — switch otomatis strict, tipe data harus cocok
3. **Titik dua `:`** — case pakai titik dua, bukan titik koma
4. **Grouping** — taruh 2 case berturutan tanpa break di antara
5. **Default** — seperti else, dijalankan kalau semua case tidak cocok
6. **Cocok untuk equality** — switch cuma cocok untuk perbandingan sama dengan
7. **Makin jarang dipakai** — tapi tetap penting dipahami

![Gambar: Ringkasan Switch](./images/16-ringkasan-switch.jpg)

---

## Referensi Tambahan dari javascript.info & MDN

Berdasarkan dokumentasi JavaScript terkini:

- **Switch menggunakan strict equality (`===`)** untuk membandingkan value dengan setiap case. Artinya `prompt()` yang mengembalikan string `"18"` tidak akan cocok dengan `case 18:` (number)
- **Break statement** menghentikan eksekusi switch. Tanpa break, eksekusi berlanjut ke case berikutnya tanpa pengecekan (fall-through)
- **Multiple case grouping** adalah pola yang valid dan umum — buat case berturutan tanpa kode di antara
- **Default case** bersifat opsional — switch tetap valid tanpa default
- **Type matters**: `switch("1")` tidak akan cocok dengan `case 1:` karena string !== number
- Switch statement semakin jarang digunakan di kode modern JavaScript, sering digantikan oleh **object literals** atau **Map** untuk mapping nilai
