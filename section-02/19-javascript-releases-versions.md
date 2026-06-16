# Sejarah & Rilis JavaScript (ECMAScript Versions)

> Transkrip ini membahas **sejarah JavaScript** dari awal mula penciptaannya sampai sistem rilis modern, konsep **backward compatibility** (kode lama tetap jalan), **transpiling & polyfilling** (cara pakai JS modern di browser lama), serta perbedaan fase **development** vs **production**. Ini penting supaya kamu paham istilah seperti ES5, ES6, ES2015, ESNext yang sering muncul di komunitas developer.

---

## BAGIAN 1: Sejarah JavaScript dari Awal

### Apa yang terjadi?
Instruktur menelusuri sejarah JavaScript dari tahun 1995 — saat internet masih baru, browser butuh bahasa pemrograman untuk bikin website interaktif. Seorang bernama **Brendan Eich** menciptakan JavaScript dalam **hanya 10 hari**!

### Istilah Teknis:
- **Mocha** = Nama pertama JavaScript (1995). Bayangkan kalau kamu bikin barang baru dan kasih nama sementara dulu.
- **LiveScript** = Nama kedua JavaScript (1996). Masih belum pakai nama JavaScript.
- **JavaScript** = Nama final (1996). Dipilih karena **Java** lagi ngetren saat itu. Tapi **JavaScript dan Java itu BAHASA YANG BERBEDA** — cuma namanya doang yang mirip, seperti "hot dog" dan "dog" (tidak ada hubungannya!).
- **Netscape Navigator** = Browser paling populer di tahun 90an (sebelum Chrome/Firefox lahir).
- **JScript** = Copy JavaScript buatan Microsoft untuk Internet Explorer. Namanya beda karena masalah hukum (tidak boleh copy mentah-mentah).

### Timeline Singkat:

| Tahun | Kejadian |
|-------|----------|
| **1995** | Brendan Eich bikin **Mocha** dalam 10 hari di Netscape |
| **1996** | Rename: Mocha → LiveScript → **JavaScript** (alasan marketing!) |
| **1996** | Microsoft copy jadi **JScript** di Internet Explorer |
| **1997** | **ECMA** standarkan jadi **ECMAScript 1 (ES1)** |
| **2009** | **ES5** dirilis (setelah bertahun-tahun perdebatan) |
| **2015** | **ES6 / ES2015** = update TERBESAR sepanjang sejarah! |
| **2015+** | Rilis **tiap tahun**: ES2016, ES2017, ES2018... |

### Poin Penting:
- JavaScript dibuat dalam **10 hari** — tidak ada yang menyangka akan jadi bahasa paling populer di dunia
- Nama "JavaScript" cuma untuk **marketing** — tidak ada hubungan dengan Java
- Karena Microsoft copy dan bikin JScript, terjadi **dua bahasa saingan** → perlu distandardisasi
- **ECMA** = badan independen yang bikin standar resmi

> **Analogi Sederhana**: Bayangkan kamu buat resep masakan baru. Awalnya kamu kasih nama "Cobaan 1" (Mocha). Lalu rename "Masakan Special" (LiveScript). Terus karena "Sate" lagi ngetren, kamu rename jadi "Sate Special" (JavaScript) — padahal masakanmu BUKAN sate! Cuma namanya mirip biar laku. Nah, "Sate Special" (JavaScript) dan "Sate" asli (Java) itu masakan yang **beda total**.

![Gambar: Timeline Sejarah JavaScript](./images/19-timeline-sejarah-js.jpg)

---

## BAGIAN 2: ECMAScript vs JavaScript — Apa Bedanya?

### Apa yang terjadi?
Setelah JavaScript dan JScript bersaing, orang sadar butuh **standar**. Bahasa diserahkan ke **ECMA** (badan standar independen), yang merilis **ECMAScript 1** di tahun 1997. Sejak itu, "ECMAScript" = nama standar, "JavaScript" = nama bahasa praktisnya.

### Istilah Teknis:
- **ECMA** = Singkatan dari *European Computer Manufacturers Association*. Bayangkan **komisi standar nasional** (seperti SNI untuk produk Indonesia) — mereka yang bikin aturan resmi.
- **ECMAScript** = Nama **standar/spesifikasi** resmi. Ini dokumen yang menjelaskan "bahasa ini harus kerja begini".
- **JavaScript** = Nama **bahasa praktis** yang dipakai programmer. Ini implementasi dari standar ECMAScript.
- **ES1, ES5, ES6** = Versi dari standar ECMAScript (ES = ECMAScript).

### Hubungan ECMAScript dan JavaScript:

```
ECMAScript (standar/dokumen aturan)
       ↓ diimplementasikan oleh
JavaScript (bahasa di browser)
       ↓ dipakai oleh
Programmer (kamu!)
```

### Kenapa ES6 Disebut ES2015?

Sejak 2015, ECMA ganti ke **rilis tahunan**. Jadi ES6 secara resmi disebut **ES2015** (nama resmi), lalu ES2016 (ES7), ES2017 (ES8), dst. Tapi kebanyakan orang tetap bilang **ES6** karena lebih familiar.

### Poin Penting:
- **ECMAScript** = standar tertulis. **JavaScript** = bahasa yang dipakai.
- Sejak 2015, rilis **setiap tahun** (bukan nunggu 6 tahun seperti ES5→ES6)
- Tujuan rilis tahunan: sedikit fitur baru per tahun → lebih mudah diikuti
- ES6 = ES2015 (nama yang sama, orang bilang ES6 lebih sering)

> **Analogi Sederhana**: Bayangkan **buku resep masakan** (ECMAScript). Resepnya bilang "cara bikin nasi goreng begini...". Lalu **koki di restoran** (JavaScript) masak sesuai resep itu. Kamu (programmer) makan hasil masakannya. Resep dan masakan itu hal yang **terkait tapi beda**.

---

## BAGIAN 3: Backward Compatibility — "Don't Break the Web!"

### Apa yang terjadi?
Ini prinsip **PALING PENTING** dalam JavaScript: **backward compatible** sampai ES1! Artinya kode dari tahun 1997 **masih jalan** di browser 2024. Prinsip ini disebut **"Don't break the web"** — jangan pernah menghancurkan website lama.

### Istilah Teknis:
- **Backward Compatibility** = Kode lama bisa jalan di sistem baru. Bayangkan **kakek-nenek** (kode 1997) bisa masuk **restoran modern** (browser 2024) tanpa masalah.
- **Forward Compatibility** = Kode baru bisa jalan di sistem lama. JavaScript **TIDAK** punya ini! Bayangkan **orang dari tahun 2089** (kode masa depan) mencoba masuk restoran sekarang — ditolak!
- **Don't Break the Web** = Aturan sakral JavaScript: tidak boleh hapus fitur lama, cuma boleh **tambah** fitur baru. Supaya website dari 2008 tetap berfungsi selamanya.

### Perbandingan:

| Konsep | Bisa? | Contoh |
|--------|-------|--------|
| **Backward** (kode lama → browser baru) | **BISA!** ✅ | Kode 1997 jalan di Chrome 2024 |
| **Forward** (kode baru → browser lama) | **TIDAK BISA!** ❌ | Kode 2089 error di Chrome 2024 |

### Konsekuensi "Don't Break the Web":

- **Keuntungan**: Website lama tidak pernah rusak. Browser tidak perlu versi/upgrade wajib.
- **Kerugian**: Bug dan "quirks" lama **stuck selamanya**. Tidak bisa dibersihkan.
- JavaScript punya reputasi buruk karena bug dari versi awal (yang dibuat dalam 10 hari!) tidak bisa dihapus.
- **Solusi**: Belajar JavaScript **modern** saja, abaikan yang lama dan aneh.

### Poin Penting:
- JavaScript **backward compatible** dari ES1 (1997) sampai sekarang
- **Forward compatible TIDAK** — kode masa depan tidak jalan di browser lama
- Fitur **tidak pernah dihapus**, hanya **ditambah** — itulah sebabnya disebut "releases" bukan "versions"
- Bug lama (dari Brendan Eich's 10-day sprint) **stuck selamanya**
- Solusi: Fokus belajar JavaScript **modern**, abaikan cara lama yang aneh

> **Analogi Sederhana**: Bayangkan bahasa Indonesia. Kata-kata lama seperti "edan" (gila dalam bahasa Jawa kuno) masih dipahami orang sekarang. Tapi kata baru seperti "halu" (alay lucu) tidak dipahami orang zaman dulu. JavaScript seperti bahasa: kata lama tetap dipakai, kata baru terus ditambah, tapi tidak pernah dihapus supaya semua orang tetap ngerti.

![Gambar: Backward vs Forward Compatibility](./images/19-compatibility.jpg)

---

## BAGIAN 4: Development vs Production

### Apa yang terjadi?
Karena JavaScript **tidak forward compatible**, ada masalah: user mungkin pakai browser lama yang belum support fitur baru. Solusinya berbeda tergantung fase: **development** (saat bikin) vs **production** (saat sudah live).

### Istilah Teknis:
- **Development** = Fase saat kamu **bikin aplikasi** di komputer sendiri. Kamu **kontrol 100%** browser yang dipakai.
- **Production** = Fase saat aplikasi **sudah online** dan dipakai **user**. Kamu **TIDAK kontrol** browser user — bisa Chrome terbaru, bisa IE jadul!

### Perbedaan:

| Aspek | Development | Production |
|-------|-------------|------------|
| **Kapan** | Saat bikin aplikasi | Saat aplikasi sudah live |
| **Browser** | Chrome terbaru (kamu pilih!) | Macam-macam (user pilih!) |
| **Kontrol** | 100% kamu | Tidak sama sekali |
| **Solusi** | Langsung pakai ES6+ | Transpile + polyfill ke ES5 |
| **Transpiling?** | Tidak perlu | Wajib! |

### Solusi per Fase:

**Development:**
- Pakai browser **terbaru** (Chrome auto-update)
- Langsung pakai **semua fitur ES6+**
- Tidak perlu transpiling/polyfilling
- Di kursus ini: cukup pakai Chrome terbaru!

**Production:**
- User mungkin pakai **browser lama** (IE, Chrome versi lama, dll.)
- Solusi: **transpile** kode ES6+ ke ES5 sebelum deploy
- Pakai tool bernama **Babel** untuk transpiling
- Transpiling dilakukan **setelah development**, sebelum deploy

### Poin Penting:
- **Development** = kamu kontrol → langsung pakai JS modern
- **Production** = tidak kontrol → harus transpile ke ES5
- Di kursus ini: **tidak perlu Babel** dulu, cukup Chrome terbaru
- Transpiling = proses konversi yang dilakukan **setelah** development selesai

> **Analogi Sederhana**: Bayangkan kamu bikin **surat undangan** (development). Di rumah, kamu pakai **kertas premium dan printer terbaik** (Chrome terbaru). Tapi saat kirim ke tamu (production), kamu tidak tahu tamu pakai **kulkas jadul atau modern**. Jadi kamu kirim versi **sederhana** yang bisa dibaca di kulkas manapun (transpile ke ES5).

![Gambar: Development vs Production](./images/19-dev-vs-production.jpg)

---

## BAGIAN 5: Transpiling & Polyfilling (Babel)

### Apa yang terjadi?
Instruktur menjelaskan **cara** agar JavaScript modern bisa jalan di browser lama: **transpiling** (ubah sintaks) dan **polyfilling** (tambah fungsi yang belum ada). Tool yang dipakai: **Babel**.

### Istilah Teknis:
- **Transpile** = Ubah **sintaks** (cara nulis) dari baru ke lama. Bayangkan **penerjemah** — kamu nulis bahasa Indonesia modern, dia terjemah ke bahasa Indonesia kuno supaya orang jadul ngerti.
- **Polyfill** = Tambah **fungsi** baru yang belum ada di browser lama. Bayangkan **pasang peralatan tambahan** — browser lama tidak punya fitur X, polyfill bikin "peralatan pengganti" supaya tetap jalan.
- **Babel** = Tool transpiler paling populer di dunia JavaScript. Ini yang akan dipakai nanti di kursus.

### Contoh Transpiling:

```javascript
// SEBELUM (ES6+ - arrow function):
const add = (a, b) => a + b;

// SESUDAH transpile ke ES5:
var add = function(a, b) { return a + b; };
// Arrow function -> function biasa. Hasil jalan sama!
```

### Contoh Polyfilling:

```javascript
// Array.includes() tidak ada di ES5
// Polyfill = kode pengganti yang menambahkan fungsi ini

// SEBELUM polyfill (ES5 error):
[1, 2, 3].includes(2);  // ❌ Error di browser lama!

// SESUDAH polyfill:
// Polyfill menambahkan Array.prototype.includes()
// Sekarang jalan di semua browser!
```

### Beda Transpile vs Polyfill:

| Konsep | Apa yang diubah | Contoh |
|--------|----------------|--------|
| **Transpile** | Sintaks (cara nulis) | `=>` → `function()`, `let` → `var` |
| **Polyfill** | Fungsi (method baru) | `Array.includes()` yang belum ada |

### Kenapa ES5 Jadi Target?

- ES5 **didukung semua browser**, bahkan Internet Explorer 9 (2011!)
- Artinya: transpile ke ES5 = **jaminan jalan di mana saja**
- Itulah sebabnya ES5 disebut "safe baseline"

### Poin Penting:
- **Transpile** = ubah sintaks baru ke lama (arrow function → function biasa)
- **Polyfill** = tambah fungsi yang belum ada di browser lama
- **Babel** = tool transpiler paling populer
- Target transpiling = **ES5** (didukung semua browser, bahkan IE9)
- Di kursus ini: **belum perlu** Babel, transpiling dibahas nanti

> **Analogi Sederhana**: Bayangkan kamu bikin **lagu modern** dengan alat musik elektronik. **Transpile** = mengubah aransemen lagunya jadi pakai alat musik tradisional (sintaks berubah, tapi lagunya sama). **Polyfill** = kalau alat musik tradisional tidak punya "synthesizer", kamu bikin alat pengganti yang bunyinya mirip (fungsi baru yang belum ada, ditambahkan manual).

![Gambar: Transpiling & Polyfilling](./images/19-transpiling-polyfill.jpg)

---

## BAGIAN 6: ES5 vs ES6+ vs ESNext — 3 Kelompok Versi

### Apa yang terjadi?
Instruktur mengelompokkan versi JavaScript jadi 3 kelompok praktis: **ES5** (klasik), **ES6+** (modern), dan **ESNext** (masa depan). Plus menjelaskan **proposal stages** — tahap bagaimana fitur baru masuk ke bahasa.

### Istilah Teknis:
- **ES5** = Versi 2009. Didukung **semua browser** (bahkan IE9). Jadi **target transpiling**.
- **ES6+** = Versi 2015-2020 (ES6, ES2016, ES2017... ES2020). Ini **JavaScript modern** yang kita pakai.
- **ESNext** = Fitur masa depan yang masih **tahap proposal** (belum resmi).
- **Proposal Stages** = Tahap proposal fitur baru (Stage 1-4). Stage 4 = resmi masuk bahasa.

### 3 Kelompok:

**1. ES5 (2009) — JavaScript Klasik**
- Support: **SEMUA browser** (bahkan IE9 dari 2011)
- Status: Safe! Jadi target transpiling
- Kegunaan: Belajar cara lama, kerja di codebase lawas
- Contoh fitur: `var`, `function` biasa, `callback`

**2. ES6+ (2015-2020) — JavaScript Modern**
- Support: Browser modern sudah dukung baik
- Status: Inilah JavaScript yang **dipakai sekarang!**
- Contoh fitur: `let`/`const`, arrow function, template literal, class, destructuring

**3. ESNext (2021+) — JavaScript Masa Depan**
- Fitur tahap **proposal** (Stage 1-4)
- Browser mulai implement di **Stage 3** (belum resmi tapi sudah mau)
- Contoh: Top-level await, pattern matching, dll

### Proposal Stages (4 Tahap):

```
Stage 1 (proposal awal)
   ↓
Stage 2 (draft)
   ↓
Stage 3 (candidate) ← Browser mulai implement di sini!
   ↓
Stage 4 (finished) ← Resmi masuk ECMAScript!
```

### ES6 Compatibility Table:

- Website untuk cek fitur ES6+ didukung browser mana saja
- Link ada di resources page instruktur (jonas.io)
- Sangat berguna untuk cek dukungan fitur sebelum dipakai

### Poin Penting:
- **ES5** = safe baseline, didukung semua browser
- **ES6+** = JavaScript modern, dipakai sekarang
- **ESNext** = masa depan, masih tahap proposal
- Fitur baru lewat **4 tahap** proposal sebelum resmi
- Browser implement fitur di **Stage 3** (sebelum resmi)
- Cek dukungan fitur di **ES6 Compatibility Table**

> **Analogi Sederhana**: Bayangkan versi HP. **ES5** = HP jadul (semua orang punya, jalan di semua jaringan). **ES6+** = HP modern sekarang (fitur keren, mayoritas orang pakai). **ESNext** = HP konsep masa depan (masih di pameran, belum dijual). **Proposal Stages** = seperti proses riset HP: dari ide (Stage 1) → prototype → uji coba (Stage 3) → launching resmi (Stage 4).

![Gambar: ES5 vs ES6+ vs ESNext](./images/19-es5-es6-esnext.jpg)

---

## BAGIAN 7: Kenapa Belajar ES5 Juga?

### Apa yang terjadi?
Instruktur menjelaskan **kenapa** kita masih perlu belajar ES5, padahal fokus kursus adalah JavaScript modern (ES6+).

### 4 Alasan Belajar ES5:

1. **Paham "behind the scenes"**
   - ES6 class sebenarnya cuma "gula-gula" (syntactic sugar) di atas prototype ES5
   - Tau cara lama = paham cara kerja JavaScript lebih dalam

2. **Tutorial dan contoh online masih ES5**
   - Banyak artikel/StackOverflow masih pakai ES5
   - Kalau tidak ngerti ES5, kamu bingung baca contoh online

3. **Kerja di codebase lama**
   - Banyak perusahaan masih punya codebase ES5
   - Sebagai developer, kamu mungkin harus kerja di kode lama

4. **Ngerti evolusi bahasa**
   - Tau dari mana fitur modern berasal
   - Hargai kemajuan bahasa dari ES5 ke ES6+

### Cara Kursus Ini Mengajar:

- **Fokus: JavaScript modern (ES6+)** dari awal
- Tapi selalu tunjukkan **cara lama ES5** untuk perbandingan
- Contoh: `let`/`const` (modern) vs `var` (lama)
- Akan banyak contoh seperti ini sepanjang kursus

### Poin Penting:
- Belajar ES5 bukan buang-buang waktu — ada **alasan praktisnya**
- Banyak **resource online** masih pakai ES5
- **Codebase tempat kerja** mungkin masih ES5
- Tau ES5 = paham JavaScript lebih **dalam**
- Kursus ini: fokus modern, tapi bandingkan dengan cara lama

> **Analogi Sederhana**: Bayangkan kamu belajar nyetir mobil **otomatis** (ES6+). Tapi kamu tetap perlu tau nyetir **manual** (ES5), karena: (1) banyak mobil di jalan masih manual, (2) paham manual = paham cara kerja mesin, (3) kalau darurat harus nyetir mobil orang lain yang manual, kamu bisa!

---

## BAGIAN 8: Ringkasan — Cheat Sheet

### Cheat Sheet JavaScript Releases:

| Istilah | Artinya |
|---------|---------|
| **ECMAScript** | Nama standar resmi (dari badan ECMA) |
| **JavaScript** | Nama bahasa praktis yang dipakai |
| **ES5 (2009)** | Versi lama, didukung semua browser |
| **ES6 / ES2015** | Update terbesar sepanjang sejarah |
| **ES6+** | JavaScript modern (ES6 s/d ES2020) |
| **ESNext** | Fitur masa depan (tahap proposal) |
| **Transpiling** | Ubah kode baru ke ES5 (pakai Babel) |
| **Polyfilling** | Tambah fungsi baru yang belum ada |
| **Babel** | Tool transpiler paling populer |
| **Backward Compatible** | Kode lama jalan di browser baru |
| **Don't Break the Web** | Prinsip: tidak hapus fitur lama |

### Yang Harus Diingat dari Seluruh Transkrip:

1. **Java ≠ JavaScript** — dua bahasa berbeda, cuma namanya mirip (marketing!)
2. **Sejak 2015**, JavaScript rilis **tiap tahun** (bukan nunggu 6 tahun)
3. **Backward compatible** — kode 1997 masih jalan di browser 2024
4. **Forward compatible TIDAK** — kode 2089 tidak jalan di browser sekarang
5. **Don't break the web** — fitur tidak pernah dihapus, cuma ditambah
6. **Bug lama stuck selamanya** — solusi: fokus belajar JS modern
7. **Development** = pakai Chrome terbaru, langsung ES6+
8. **Production** = transpile ke ES5 karena user mungkin pakai browser lama
9. **Babel** = tool untuk transpile (dipakai nanti di kursus)
10. **ES5** = safe baseline, **ES6+** = modern, **ESNext** = masa depan

> **Analogi Terakhir**: JavaScript itu seperti **buku resep hidangan nasional** yang terus di-update tiap tahun. Resep lama (ES5) tetap ada di buku dan bisa dipakai selamanya (backward compatible). Resep baru (ES6+) lebih praktis dan keren. Resep masa depan (ESNext) masih diuji dapur sebelum dimasukkan buku. Kamu sebagai koki belajar resep modern, tapi tetap harus ngerti resep lama karena banyak restoran (codebase) masih pakainya!

![Gambar: Ringkasan JavaScript Releases](./images/19-ringkasan-releases.jpg)
