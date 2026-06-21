# Project Guess My Number! — Pengenalan DOM

> Transkrip ini membuka **project pertama** di section ini: game **"Guess My Number!"** dengan gaya retro 80s. Tujuannya: tebak angka rahasia 1-20. Tapi tujuan **belajar** sebenarnya bukan bikin gamenya, melainkan memahami konsep besar: **DOM dan DOM Manipulation**. Kita belajar cara JavaScript "berbicara" dengan halaman web (HTML) lewat `document.querySelector`. Dipecah jadi **5 bagian kronologis**.

---

## BAGIAN 1: Demo Project — Cara Main Guess My Number!

### Apa yang terjadi?
Instruktur menunjukkan demo game yang akan dibangun. Pemain ketik angka di input, klik **Check!**, lalu dapat pesan: "Too Low!", "Too High!", atau "Correct Number!". Ada fitur **Score** (mulai dari 20, turun 1 setiap tebakan salah) dan **Highscore** (rekor tercepat). Tombol **Again!** reset permainan tapi simpan highscore.

### Istilah Teknis:
- **Project** = Aplikasi kecil yang kita bangun untuk praktek. Analoginya **mainan edukasi**: belajar sambil bermain, konsep jadi lebih melekat.
- **Score** = Skor saat ini. Bayangkan **nyawa di game Mario**: berkurang setiap kali salah. Mulai 20, tiap tebakan salah turun 1.
- **Highscore** = Rekor skor tertinggi yang **tersimpan** walau main lagi. Analoginya **piagam penghargaan di dinding**: tidak hilang saat kamu mulai game baru.

### Poin Penting:
- Angka rahasia acak antara **1 dan 20**.
- Tebak -> klik **Check!** -> dapat pesan.
- **Score** mulai 20, turun 1 setiap salah.
- **Highscore** = skor terbaik yang **tetap ada** setelah reset.
- Tombol **Again!** reset semua, **kecuali highscore**.

![Diagram 1: Demo Guess My Number](images/37-demo-game.jpg)

---

## BAGIAN 2: Starter Files — Apa yang Ada di Folder Project?

### Apa yang terjadi?
Sebelum ngoding, instruktur menunjukkan isi starter files dari GitHub. Ada beberapa file penting: **.prettierrc** (config formatter), **script.js** (kosong, kita isi), **style.css** (tampilan), dan **index.html** (struktur halaman). Yang **paling penting** buat kita adalah HTML karena di sana ada **class names** elemen yang akan kita pilih dari JavaScript.

### Istilah Teknis:
- **Starter files** = File awal siap pakai dari GitHub. Analoginya **kit LEGO lengkap**: kamu tinggal merangkai sesuai instruksi, tidak perlu bikin dari nol.
- **Prettier** = Tool yang merapikan kode otomatis (indentasi, spasi). Bayangkan **asisten yang rapikan meja kerjamu** tiap save.
- **HTML** = Bahasa struktur halaman web. Analoginya **kerangka rumah**: mendefinisikan dinding, jendela, pintu (elemen-elemen).
- **CSS** = Bahasa gaya/tampilan. Bayangkan **cat dan hiasan rumah**: warna, ukuran, posisi.
- **JavaScript** = Bahasa yang bikin halaman **interaktif**. Analoginya **listrik dan tukang**: membuat tombol bisa diklik dan bereaksi.

### Poin Penting:
- Starter files ambil dari GitHub repo kursus.
- .prettierrc dipakai di **setiap project** mulai sekarang.
- script.js awalnya **kosong**, kita isi.
- **index.html paling penting** karena di sana ada class names elemen.
- Kalau belum paham HTML/CSS, tonton **crash course** di section sebelumnya.

![Diagram 2: Starter Files](images/37-starter-files.jpg)

---

## BAGIAN 3: Cara Memilih Elemen — `document.querySelector`

### Apa yang terjadi?
Instruktur mulai ngoding. Tujuan pertama: pilih elemen `<p class="message">` dari HTML. Caranya: pakai `document.querySelector('.message')`. Method ini ada di object `document`, menerima **selector string** (sama persis seperti di CSS: `.class`, `#id`). Hasilnya: elemen HTML itu sendiri.

### Istilah Teknis:
- **DOM (Document Object Model)** = Representasi halaman HTML sebagai object yang bisa dimanipulasi JavaScript. Analoginya **peta digital kota**: tiap bangunan (elemen) bisa kamu klik, pindah, ubah dari komputer.
- **document** = Object utama yang mewakili seluruh halaman HTML. Bayangkan **pusat informasi kota**: semua data bangunan ada di sini.
- **method** = Fungsi yang melekat di object. Analoginya **tombol di mesin**: tekan untuk melakukan sesuatu.
- **querySelector** = Method untuk **mencari elemen** pertama yang cocok dengan selector. Bayangkan **pencarian Google**: ketik kata kunci, dapat hasil.
- **selector** = String pola pencarian (sama seperti CSS). `.message` = cari class message, `#header` = cari id header.
- **string** = Teks dibungkus tanda kutip. Analoginya **label di kotak**: pakai kutip biar tidak dibaca sebagai perintah.

### Kode:

```javascript
// Pilih elemen <p class="message"> dari HTML
document.querySelector('.message');
//                      ^^^^^^^^ selector: titik = class
```

### Poin Penting:
- `querySelector` = method di `document` object.
- Selector **sama persis** dengan CSS: `.class`, `#id`, `tag`.
- Hasilnya = **elemen HTML itu sendiri** (bukan teks).
- Konsep ini adalah **pondasi DOM manipulation**.

![Diagram 3: querySelector](images/37-query-selector.jpg)

---

## BAGIAN 4: Baca Isi Elemen — Property `.textContent`

### Apa yang terjadi?
Elemen yang dipilih belum berguna. Kita butuh **isi teksnya** ("Start guessing..."). Caranya: tambah `.textContent` setelah querySelector. Konsep penting: operator `.` dieksekusi **kiri ke kanan**. Artinya: dulu `querySelector` dipanggil, hasilnya elemen, lalu di elemen itu kita baca property `textContent`.

### Istilah Teknis:
- **property** = Data/atribut yang melekat di object. Analoginya **kacamata di wajah**: tinggal pakai untuk lihat data.
- **textContent** = Property yang berisi **teks murni** di dalam elemen. Bayangkan **isi pulpen**: tulisan yang sebenarnya, bukan pulpen-nya.
- **`.` operator** = Cara akses method/property di object. Dieksekusi **kiri ke kanan**. Analoginya **tangga**: naik anak tangga satu-satu, dari bawah ke atas.

### Kode:

```javascript
// Step by step (dipahami kiri ke kanan):
document.querySelector('.message').textContent;
// 1. document.querySelector('.message')  -> hasil: elemen <p>
// 2. elemen.textContent                   -> hasil: teks "Start guessing..."

console.log(document.querySelector('.message').textContent);
// Output: "Start guessing..."
```

### Poin Penting:
- `querySelector` mengembalikan **elemen**, bukan teks.
- Untuk dapat teksnya, pakai property **`.textContent`**.
- Operator `.` dieksekusi **kiri ke kanan**.
- Ini adalah **jembatan pertama** antara JavaScript dan UI browser.

![Diagram 4: textContent](images/37-text-content.jpg)

---

## BAGIAN 5: Setup Editor & Live Server — Cara Cek Hasil

### Apa yang terjadi?
Instruktur pakai workflow yang sudah disiapkan di Editor Setup section: snippet `cl` untuk auto `console.log`, buka terminal, jalankan `live-server` agar browser auto-reload tiap save. Lalu buka Console, lihat hasil `document.querySelector('.message').textContent`. Confirmed: keluar teks "Start guessing...". Ini pertama kalinya kita **successfully connect** JavaScript dengan halaman web.

### Istilah Teknis:
- **snippet** = Template kode singkat. `cl` + Tab = `console.log()`. Analoginya **stempel**: cap sekali, hasilnya muncul.
- **live-server** = Server lokal yang auto-refresh browser tiap file berubah. Bayangkan **asisten yang selalu reload otomatis**: kamu save, dia refresh, kamu lihat hasil langsung.
- **Console** = Tempat lihat output JavaScript di browser. Analoginya **panel dashboard**: semua log dan hasil tampil di sini.
- **DOM Manipulation** = Proses mengubah halaman web lewat JavaScript. Ini **topik besar** section ini.

### Poin Penting:
- Workflow: save -> live-server reload -> cek Console.
- Pakai snippet `cl` untuk cepat menulis `console.log`.
- Buka Console: Inspect -> Console.
- Hover di elemen hasil Console -> elemen disorot di halaman (visual feedback).
- **First DOM manipulation berhasil!**

![Diagram 5: Workflow Editor](images/37-workflow-editor.jpg)

---

## RANGKUMAN AKHIR

### Alur Belajar Section Ini:

1. **Demo dulu** -> paham goal project (game tebak angka).
2. **Kenal starter files** -> HTML penting karena ada class names.
3. **Pilih elemen** -> `document.querySelector('.class')`.
4. **Baca isinya** -> `.textContent` setelah querySelector.
5. **Cek hasil** -> Console + live-server.
6. **Pertanyaan besar next video**: Apa itu DOM dan DOM Manipulation?

### Konsep Kunci:

> JavaScript bisa "membaca" elemen HTML lewat DOM.
> `document.querySelector(selector)` = cari elemen.
> `.textContent` = baca/ubah teksnya.
> Operator `.` jalan dari **kiri ke kanan**.

### Analogi Penutup:

Halaman web itu seperti **rumah kaca**. Dulu (tanpa JS), kamu hanya bisa lihat dari luar. Dengan DOM, kamu punya **kunci pintu**: bisa masuk, baca, ubah, bahkan pindah perabotan (elemen HTML) dari dalam. `querySelector` = cari ruangan, `.textContent` = baca tulisan di dinding ruangan itu.

![Diagram 6: Rangkuman DOM](images/37-rangkuman.jpg)
