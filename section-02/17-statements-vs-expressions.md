# Statements vs Expressions di JavaScript

> Transkrip ini menjelaskan perbedaan antara **Expression** dan **Statement** — dua konsep fundamental di JavaScript. Expression itu potongan kode yang **menghasilkan nilai**, sedangkan Statement itu kode yang **menjalankan aksi** tapi tidak menghasilkan nilai. Konsep ini penting supaya materi berikutnya lebih mudah dipahami.

---

## BAGIAN 1: Apa Itu Expression?

### Apa yang terjadi?
Instruktur memperkenalkan konsep **expression** — potongan kode yang menghasilkan sebuah **nilai**. Ini bukan satu baris penuh, tapi cukup bagian kecil dari kode yang kalau dijalankan, hasilnya berupa nilai.

### Istilah Teknis:
- **Expression** = Potongan kode yang **menghasilkan nilai**. Bayangkan kamu punya **kalkulator** — kalau kamu ketik `3 + 4`, kalkulatornya ngasih jawaban `7`. Nah, `3 + 4` itu expression, karena dia menghasilkan nilai (`7`).

### Contoh Expression:

| Expression | Hasilnya | Penjelasan |
|------------|----------|------------|
| `3 + 4` | `7` | Hitung-hitungan = hasilnya angka |
| `2037 - 1991` | `46` | Pengurangan = hasilnya angka |
| `42` | `42` | Angka saja juga expression! |
| `true && !false` | `true` | Operasi logika = hasilnya boolean |
| `"Jonas"` | `"Jonas"` | String saja juga expression! |

### Poin Penting:
- Expression **tidak perlu satu baris penuh** — cukup bagian kecil kode yang menghasilkan nilai
- Bahkan angka sederhana seperti `42` itu expression, karena dia sendiri sudah bernilai
- `true && !false` juga expression karena akhirnya menghasilkan boolean `true`

> **Analogi Sederhana**: Bayangkan kamu di pasar. Kamu tanya berapa harga mangga? Jawabannya "5000 perak". Harga itu **nilai**. Nah, semua yang bisa kamu tanya "ini berapa?" dan ada jawabannya — itulah expression. `3 + 4` kamu tanya "ini berapa?" jawabnya `7`. `42` kamu tanya "ini berapa?" jawabnya `42`.

![Gambar: Overview Expression vs Statement](./images/17-expression-vs-statement-overview.jpg)

---

## BAGIAN 2: Apa Itu Statement?

### Apa yang terjadi?
Instruktur menjelaskan bahwa **statement** itu kebalikan dari expression — dia adalah kode yang **menjalankan aksi**, tapi **tidak menghasilkan nilai**. Statement itu seperti kalimat lengkap dalam bahasa kita sehari-hari.

### Istilah Teknis:
- **Statement** = Kode yang menjalankan **aksi** tapi tidak menghasilkan nilai. Bayangkan **surat perintah** dari bos — surat itu menyuruh kamu kerjakan sesuatu (aksi), tapi surat itu sendiri **bukan nilai** yang bisa dihitung.

### Contoh Statement:

```javascript
// if/else = statement (menjalankan aksi, tidak menghasilkan nilai)
if (23 > 10) {
  const str = "23 is bigger";
}

// switch = statement juga
switch (day) {
  case "Monday":
    console.log("Plan course");
    break;
}
```

### Poin Penting:
- `if/else` dan `switch` adalah **statement** — mereka menjalankan aksi, tapi tidak menghasilkan nilai yang bisa dipakai
- Statement seperti `if/else` bisa **mengandung** expression di dalamnya (misalnya `"23 is bigger"` itu expression)
- Yang bikin sesuatu jadi statement adalah: dia **melakukan aksi**, bukan **menghasilkan nilai**

> **Analogi Sederhana**: Kalau expression itu seperti **kata** ("merah", "besar", "23"), maka statement itu seperti **kalimat lengkap** ("Kalau hari hujan, bawa payung!"). Kalimat itu menyuruh kamu melakukan sesuatu, tapi kalimat itu sendiri bukan "nilai" yang bisa kamu ukur.

![Gambar: Analogi Kata vs Kalimat](./images/17-analogi-kata-kalimat.jpg)

---

## BAGIAN 3: Expression dalam Berbagai Bentuk

### Apa yang terjadi?
Instruktur menunjukkan bahwa expression punya banyak bentuk — mulai dari hitung-hitungan, nilai langsung, operasi logika, sampai variabel.

### 4 Jenis Expression:

**1. Arithmetic Expression (Hitung-hitungan)**
```javascript
3 + 4           // -> 7
2037 - 1991     // -> 46
10 * 5          // -> 50
```

**2. Value Expression (Nilai Langsung)**
```javascript
42              // -> 42
"Jonas"         // -> "Jonas"
true            // -> true
```

**3. Boolean Expression (Logika)**
```javascript
true && !false  // -> true
23 > 10         // -> true
5 === 5         // -> true
```

**4. Variable Expression (Variabel)**
```javascript
const name = "Jonas";
// name -> menghasilkan "Jonas" (expression!)
```

### Poin Penting:
- Bahkan angka `42` sendiri sudah expression — karena dia **bernilai**
- Variabel juga expression karena dia **menyimpan nilai** yang bisa diambil
- Ciri utama expression: **bisa dihitung jadi nilai**

> **Analogi Sederhana**: Bayangkan kamu punya dompet berisi Rp50.000. Dompet itu (variabel) = expression, karena isinya bisa dihitung. Uang Rp50.000 itu sendiri = expression, karena nilainya jelas. Kalau kamu tambah Rp10.000 + Rp20.000 = Rp30.000, operasi itu juga expression.

![Gambar: Berbagai Jenis Expression](./images/17-jenis-expression.jpg)

---

## BAGIAN 4: Template Literal Hanya Terima Expression!

### Apa yang terjadi?
Instruktur menunjukkan **kenapa** perbedaan expression vs statement itu penting. Di dalam **template literal** (`${...}`), kita **hanya bisa** memasukkan expression, **bukan** statement.

### Istilah Teknis:
- **Template Literal** = String yang pakai backtick (`` ` ``) dan bisa menyisipkan nilai dengan `${...}`. Bayangkan **formulir kosong** — kolom `${...}` itu tempat kamu isi data (nilai). Kamu harus isi dengan **data/nilai**, bukan **surat perintah**.

### BOLEH (Expression):

```javascript
const age = 46;
`I am ${2037 - 1991} years old.`   // OK! 2037 - 1991 = expression
`I am ${age} years old.`           // OK! age = variabel = expression
```

**Kenapa boleh?** Karena `2037 - 1991` menghasilkan nilai `46`, dan `age` juga menghasilkan nilai `46`. Template literal butuh **nilai** untuk dimasukkan ke string. Nilai `46` PAS!

### DILARANG (Statement):

```javascript
`I am ${if (23 > 10) { ... }} years old.`
// ERROR: unexpected token 'if'
```

**Kenapa dilarang?** Karena `if` itu **statement**, bukan expression! JavaScript bingung: "Apa nilai yang harus masuk ke string ini?" Statement tidak menghasilkan nilai, jadi tidak bisa diisi ke template literal.

### Poin Penting:
- `${...}` di template literal **hanya menerima expression** (sesuatu yang menghasilkan nilai)
- Variabel itu expression karena menyimpan nilai — jadi boleh dipakai di `${...}`
- `if/else`, `switch`, dll. adalah statement — **tidak boleh** di `${...}`
- Error `unexpected token 'if'` terjadi karena JavaScript tahu itu statement

> **Analogi Sederhana**: Bayangkan template literal itu **formulir** yang butuh diisi. Kolom "Umur:" harus kamu isi dengan **angka** (expression). Kalau kamu tulis "Kalau umurku di atas 10, tulis dewasa" (if statement), pihak formulir bingung — dia cuma butuh **angka**, bukan **perintah**!

![Gambar: Template Literal hanya terima Expression](./images/17-template-literal-expression.jpg)

---

## BAGIAN 5: Statement, Expression, dan Titik Koma (;)

### Apa yang terjadi?
Instruktur menjelaskan aturan praktis: kalau sesuatu diakhiri **titik koma (;)**, itu biasanya **statement**. Dan dia menunjukkan bagaimana expression dan statement bisa berada dalam satu baris yang sama.

### Istilah Teknis:
- **Titik koma (;)** = Tanda bahwa statement sudah selesai. Bayangkan **titik** di akhir kalimat — "Saya makan nasi." Kalimat selesai, ada titiknya. Begitu juga statement diakhiri `;`.

### Contoh Campuran:

```javascript
const str = "23 is bigger";
```

Analisis baris ini:
- `"23 is bigger"` = **expression** (string yang bernilai)
- `str` = **expression** (variabel yang menyimpan nilai)
- Seluruh baris `const str = "23 is bigger";` = **statement** (ada `;` di akhir)

### If/Else = Statement (tidak ada `;` di akhir):

```javascript
if (23 > 10) {
  const str = "23 is bigger";   // <- baris ini statement
}                               // <- if/else statement, tidak ada ;
```

### Poin Penting:
- **Seluruh baris** yang diakhiri `;` = statement
- Di dalam baris itu, bisa ada expression (misalnya string atau variabel)
- `if/else` dan `switch` tidak diakhiri `;` karena mereka blok statement
- Tapi **isi** dari if/else bisa berisi statement lain yang diakhiri `;`

> **Analogi Sederhana**: Bayangkan sebuah paragraf berisi beberapa kalimat. Setiap kalimat (statement) diakhiri titik (;). Di dalam kalimat, ada kata-kata (expression). Kalimat itu menyuruh kita lakukan sesuatu, tapi kata-kata di dalamnya punya nilai sendiri.

![Gambar: Titik Koma = Penutup Statement](./images/17-semicolon-statement.jpg)

---

## BAGIAN 6: Ringkasan — Yang Harus Kamu Ingat

### Apa yang terjadi?
Instruktur menekankan bahwa tujuan utamanya **bukan** membuat kita hafal aturan detail expression vs statement. Cukup pahami konsep dasarnya: expression menghasilkan nilai, statement melakukan aksi. Materi ini akan makin masuk akal seiring berjalannya kursus.

### Cheat Sheet:

| Konsep | Expression | Statement |
|--------|------------|-----------|
| **Apa?** | Potongan kode yang menghasilkan nilai | Kode yang menjalankan aksi |
| **Menghasilkan nilai?** | Ya | Tidak |
| **Analogi** | Kata dalam kalimat | Kalimat lengkap |
| **Diakhiri ;** | Tidak (dia bagian dari statement) | Ya |
| **Bisa di ${...}?** | Bisa! | Tidak! |
| **Contoh** | `3+4`, `true`, `"hello"`, `myVar` | `if/else`, `switch`, deklarasi variabel |

### Poin-Poin Penting dari Seluruh Transkrip:

1. **Expression** = kode yang menghasilkan nilai (angka, string, boolean, hasil hitung, variabel)
2. **Statement** = kode yang menjalankan aksi tapi tidak menghasilkan nilai (if/else, switch, deklarasi)
3. **Hubungan**: Statement tersusun dari expression (kalimat tersusun dari kata)
4. **Template literal** (`${...}`) hanya terima expression, bukan statement
5. **Titik koma** (`;`) menandai akhir statement
6. **Tidak perlu hafal detail** — cukup pahami konsepnya, akan makin jelas di materi berikutnya

> **Analogi Terakhir**: Bayangkan kamu nulis surat. Expression itu seperti **kata-kata** yang kamu tulis ("besar", "5", "merah"). Statement itu seperti **kalimat-kalimat** yang menyuruh pembaca melakukan sesuatu ("Tolong belikan mangga."). Suratmu (program) tersusun dari kalimat-kalimat (statement), dan setiap kalimat tersusun dari kata-kata (expression).

![Gambar: Ringkasan Expression vs Statement](./images/17-ringkasan-expression-statement.jpg)
