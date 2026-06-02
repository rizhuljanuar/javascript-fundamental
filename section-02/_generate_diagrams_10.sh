#!/usr/bin/env bash
# Generate educational diagrams for if-else statement lesson using ImageMagick.
# FIXED: High contrast - dark text on light backgrounds, white text only on dark panels.

OUTDIR="/home/jackrizh/Documents/belajar-coding/javascript/fundamental/section-02/images"
mkdir -p "$OUTDIR"

FONT="/usr/share/fonts/TTF/DejaVuSans.ttf"
BFONT="/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"

echo "Using fonts: $FONT / $BFONT"

# Color palette:
# Backgrounds: white (#FFFFFF), very light tints
# Text: pure black (#111111) or near-black (#1F2937) on light bg
# Dark panels: navy (#1E3A5F), green (#047857), red (#B91C1C), purple (#6D28D9)
# On dark panels: white text (#FFFFFF)

# ============================================================
# DIAGRAM 1: Decision Making - Analogi
# ============================================================
magick -size 940x580 xc:white \
  -font "$BFONT" -pointsize 24 \
  -draw "roundrectangle 30,20 910,65 15,15" \
  -fill white -draw "text 130,50 'Mengambil Keputusan dengan Kode'" \
  \
  -fill "#EBF5FF" -draw "roundrectangle 40,80 900,160 12,12" \
  -fill "#111111" -font "$BFONT" -pointsize 15 \
  -draw "text 65,108 'ANALOGI: Seperti pos satpam di gerbang.'" \
  -font "$FONT" -pointsize 14 -fill "#1F2937" \
  -draw "text 65,132 'Sebelum masuk, satpam nanya: Umurmu sudah 18 belum?'" \
  -draw "text 65,152 'Kalau SUDAH = silakan masuk! Kalau BELUM = tunggu dulu ya!'" \
  \
  -fill "#FFF7ED" -draw "roundrectangle 40,170 900,255 12,12" \
  -fill "#111111" -font "$BFONT" -pointsize 15 \
  -draw "text 65,198 'Skenario: Sarah mau ambil SIM'" \
  -font "$FONT" -pointsize 14 -fill "#1F2937" \
  -draw "text 65,222 'Umur Sarah = 19 tahun. Syarat ambil SIM: umur >= 18 tahun'" \
  -draw "text 65,246 'Pertanyaan: Apakah umur Sarah memenuhi syarat?'" \
  \
  -fill "#ECFDF5" -draw "roundrectangle 50,270 450,380 12,12" \
  -fill "#111111" -font "$BFONT" -pointsize 15 \
  -draw "text 75,295 'Kondisi: age >= 18'" \
  -fill "#047857" -draw "text 75,318 'Hasil: TRUE (19 >= 18 = benar!)'" \
  -font "$BFONT" -pointsize 16 \
  -draw "text 75,345 'Sarah BOLEH ambil SIM!'" \
  -fill "#1F2937" -font "$FONT" -pointsize 12 \
  -draw "text 75,370 'Output: Sarah can start driving license'" \
  \
  -fill "#FEF2F2" -draw "roundrectangle 490,270 900,380 12,12" \
  -fill "#111111" -font "$BFONT" -pointsize 15 \
  -draw "text 515,295 'Kondisi: age >= 18'" \
  -fill "#B91C1C" -draw "text 515,318 'Hasil: FALSE (15 < 18 = salah!)'" \
  -draw "text 515,345 'Sarah BELUM boleh ambil SIM!'" \
  -fill "#1F2937" -font "$FONT" -pointsize 12 \
  -draw "text 515,370 'Output: Wait another 3 years'" \
  \
  -draw "roundrectangle 40,400 900,470 12,12" \
  -fill white -font "$BFONT" -pointsize 15 \
  -draw "text 65,428 'POIN KUNCI: Komputer bisa mengambil keputusan!'" \
  -font "$FONT" -pointsize 13 -fill "#1F2937" \
  -draw "text 65,452 'Caranya: pakai if/else - kalau BENAR lakukan A, kalau SALAH lakukan B.'" \
  \
  "$OUTDIR/10-analogi-keputusan.jpg"

echo "Created: 10-analogi-keputusan.jpg"


# ============================================================
# DIAGRAM 2: Comparison Operator >=
# ============================================================
magick -size 940x540 xc:white \
  -font "$BFONT" -pointsize 24 \
  -draw "roundrectangle 30,20 910,65 12,12" \
  -fill white -draw "text 80,50 'Operator Perbandingan: >= (Greater or Equal)'" \
  \
  -fill "#EBF5FF" -draw "roundrectangle 40,80 900,165 12,12" \
  -fill "#111111" -font "$BFONT" -pointsize 15 \
  -draw "text 65,108 'ANALOGI: Seperti timbangan di pasar.'" \
  -font "$FONT" -pointsize 14 -fill "#1F2937" \
  -draw "text 65,132 'Apakah berat barang >= 18 kg? Kalau ya = TRUE, kalau tidak = FALSE.'" \
  -draw "text 65,155 'Operator >= berarti: lebih besar ATAU sama dengan.'" \
  \
  -fill "#ECFDF5" -draw "roundrectangle 40,175 900,255 12,12" \
  -fill "#111111" -font "$BFONT" -pointsize 14 \
  -draw "text 65,198 'Kode:'" \
  -font "$FONT" -pointsize 15 -fill "#1F2937" \
  -draw "text 65,222 'const age = 19;'" \
  -fill "#047857" \
  -draw "text 65,246 'const isOldEnough = age >= 18;   // isOldEnough = true'" \
  \
  -draw "roundrectangle 40,265 900,290 10,10" \
  -fill white -font "$BFONT" -pointsize 15 \
  -draw "text 280,284 'Tabel Hasil Perbandingan age >= 18'" \
  \
  -fill "#F3F4F6" -draw "roundrectangle 45,300 895,324 6,6" \
  -fill "#111111" -font "$BFONT" -pointsize 13 \
  -draw "text 65,318 'Nilai age'  text 210,318 'Pertanyaan'  text 500,318 'Hasil'  text 650,318 'Arti'" \
  \
  -fill white -draw "roundrectangle 45,328 895,352 6,6" \
  -fill "#1F2937" -font "$FONT" -pointsize 13 \
  -draw "text 65,346 '19'  text 210,346 '19 >= 18 ?'  text 500,346 'true'  text 650,346 'Boleh ambil SIM'" \
  \
  -fill "#F3F4F6" -draw "roundrectangle 45,356 895,380 6,6" \
  -fill "#1F2937" \
  -draw "text 65,374 '18'  text 210,374 '18 >= 18 ?'  text 500,374 'true'  text 650,374 'Boleh ambil SIM'" \
  \
  -fill white -draw "roundrectangle 45,384 895,408 6,6" \
  -fill "#1F2937" \
  -draw "text 65,402 '17'  text 210,402 '17 >= 18 ?'  text 500,402 'false'  text 650,402 'Belum boleh'" \
  \
  -fill "#F3F4F6" -draw "roundrectangle 45,412 895,436 6,6" \
  -fill "#1F2937" \
  -draw "text 65,430 '15'  text 210,430 '15 >= 18 ?'  text 500,430 'false'  text 650,430 'Belum boleh'" \
  \
  -fill white -draw "roundrectangle 45,440 895,464 6,6" \
  -fill "#1F2937" \
  -draw "text 65,458 '10'  text 210,458 '10 >= 18 ?'  text 500,458 'false'  text 650,458 'Belum boleh'" \
  \
  -draw "roundrectangle 40,478 900,530 12,12" \
  -fill white -font "$BFONT" -pointsize 14 \
  -draw "text 65,500 'INGAT: >= berarti lebih besar ATAU sama dengan'" \
  -font "$FONT" -pointsize 13 -fill "#1F2937" \
  -draw "text 65,522 'Jadi umur 18 itu SUDAH memenuhi syarat! Bukan harus di atas 18.'" \
  \
  "$OUTDIR/10-operator-perbandingan.jpg"

echo "Created: 10-operator-perbandingan.jpg"


# ============================================================
# DIAGRAM 3: if Statement Flowchart (using MVG for reliability)
# ============================================================
cat > /tmp/diagram3.mvg << 'MVGEOF'
viewbox 0 0 940 680
fill 'white'
rectangle 0,0 940,680

# Title bar
fill '#1E3A5F'
roundrectangle 30,20 910,65 12,12
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 22
text 210,50 'if Statement: Alur Kerja (Flowchart)'

# Start box
fill '#EFF6FF'
stroke '#3B82F6' stroke-width 2
roundrectangle 370,90 570,130 20,20
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 16
text 435,116 'Mulai'

# Arrow
fill '#6B7280'
line 470,130 470,155
polygon 464,150 476,150 470,165

# Code step
fill '#F9FAFB'
stroke '#D1D5DB' stroke-width 2
roundrectangle 290,170 650,205 10,10
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 15
text 385,193 'const age = 19'

# Arrow
fill '#6B7280'
line 470,205 470,235
polygon 464,230 476,230 470,245

# Diamond
fill '#FEF3C7'
stroke '#F59E0B' stroke-width 2
polygon 470,250 610,305 470,360 330,305
stroke 'none'
fill '#78350F'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 16
text 415,312 'age >= 18 ?'

# TRUE label
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 225,285 'TRUE'
# Arrow to left
fill '#047857'
line 330,305 220,335
polygon 213,330 227,330 218,345

# TRUE block (green bg)
fill '#ECFDF5'
stroke '#047857' stroke-width 2
roundrectangle 55,345 410,420 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 80,368 'if block:'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 12
fill '#1F2937'
text 95,388 'console.log('
text 110,408 'Sarah boleh ambil SIM!'

# FALSE label
fill '#B91C1C'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 625,285 'FALSE'
fill '#6B7280'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 12
text 625,310 '(tidak ada output)'

# Code version box (right)
fill '#F9FAFB'
stroke '#D1D5DB' stroke-width 2
roundrectangle 600,345 905,480 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 620,368 'Versi Kode:'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 620,392 'if (age >= 18) {'
fill '#1F2937'
font-size 12
text 640,412 'console.log('
text 660,432 'Sarah boleh SIM!'
text 640,452 ')'
fill '#047857'
font-size 14
text 620,472 '}'

# Bottom note
fill '#F5F3FF'
stroke '#6D28D9' stroke-width 2
roundrectangle 40,510 900,580 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 65,538 'KALAU FALSE: Tidak ada yang dieksekusi.'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
fill '#1F2937'
text 65,562 'Program lanjut ke baris berikutnya setelah if statement.'
MVGEOF

magick convert mvg:/tmp/diagram3.mvg -quality 92 "$OUTDIR/10-if-flowchart.jpg" 2>/dev/null
echo "Created: 10-if-flowchart.jpg"


# ============================================================
# DIAGRAM 4: if-else Flowchart
# ============================================================
cat > /tmp/diagram4.mvg << 'MVGEOF'
viewbox 0 0 940 720
fill 'white'
rectangle 0,0 940,720

# Title bar
fill '#B45309'
roundrectangle 30,20 910,65 12,12
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 22
text 230,50 'if-else Statement: Alur Lengkap'

# Start box
fill '#EFF6FF'
stroke '#3B82F6' stroke-width 2
roundrectangle 350,85 590,125 20,20
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 390,112 'const age = 15'

# Arrow
fill '#6B7280'
line 470,125 470,148
polygon 464,143 476,143 470,158

# Diamond
fill '#FEF3C7'
stroke '#F59E0B' stroke-width 2
polygon 470,163 610,213 470,263 330,213
stroke 'none'
fill '#78350F'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 16
text 415,220 'age >= 18 ?'

# TRUE branch
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 220,200 'TRUE'
fill '#047857'
line 330,213 215,245
polygon 208,240 222,240 213,255

# TRUE block
fill '#ECFDF5'
stroke '#047857' stroke-width 2
roundrectangle 45,255 415,360 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 70,280 'if block:'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 12
fill '#1F2937'
text 85,302 'console.log('
text 100,322 'Sarah boleh ambil SIM!'
text 85,345 ')'

# FALSE branch
fill '#B91C1C'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 630,200 'FALSE'
fill '#B91C1C'
line 610,213 710,245
polygon 703,240 717,240 708,255

# FALSE block
fill '#FEF2F2'
stroke '#B91C1C' stroke-width 2
roundrectangle 530,255 900,360 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 555,280 'else block:'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 12
fill '#1F2937'
text 570,302 'const yearsLeft = 18 - age;'
text 570,322 'console.log('
text 590,345 'Wait another X years'

# Code box
fill '#F9FAFB'
stroke '#D1D5DB' stroke-width 2
roundrectangle 45,380 895,575 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 70,405 'Kode Lengkap:'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
fill '#1F2937'
text 90,430 'const age = 15;'
fill '#047857'
text 90,454 'if (age >= 18) {'
fill '#1F2937'
text 110,478 "  console.log('Sarah boleh ambil SIM!');"
fill '#B91C1C'
text 90,502 '} else {'
fill '#1F2937'
text 110,526 '  const yearsLeft = 18 - age;'
text 110,550 '  console.log(`Wait another ${yearsLeft} years`);'
fill '#1F2937'
text 90,570 '}'

# Result box
fill '#FFF7ED'
stroke '#F59E0B' stroke-width 2
roundrectangle 45,590 895,660 12,12
stroke 'none'
fill '#78350F'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 70,618 'Hasil: Wait another 3 years (karena 18 - 15 = 3)'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 12
fill '#92400E'
text 70,645 'age = 15, jadi 15 >= 18 itu FALSE, masuk ke else block'
MVGEOF

magick convert mvg:/tmp/diagram4.mvg -quality 92 "$OUTDIR/10-if-else-flowchart.jpg" 2>/dev/null
echo "Created: 10-if-else-flowchart.jpg"


# ============================================================
# DIAGRAM 5: Control Structure
# ============================================================
cat > /tmp/diagram5.mvg << 'MVGEOF'
viewbox 0 0 940 620
fill 'white'
rectangle 0,0 940,620

# Title bar
fill '#6D28D9'
roundrectangle 30,20 910,65 12,12
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 22
text 170,50 'Control Structure: Mengontrol Alur Kode'

# Analogy box
fill '#F5F3FF'
stroke '#6D28D9' stroke-width 2
roundrectangle 40,80 900,162 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,108 'ANALOGI: Seperti rambu lalu lintas di jalan.'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
fill '#1F2937'
text 65,132 'Tanpa rambu: mobil jalan terus lurus (kode dieksekusi baris per baris).'
text 65,154 'Dengan rambu: bisa belok kiri, belok kanan, atau berhenti (kode bercabang)!'

# LEFT: Without control structure
fill '#FEF2F2'
stroke '#B91C1C' stroke-width 2
roundrectangle 50,175 460,435 12,12
stroke 'none'
fill '#B91C1C'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,202 'TANPA Control Structure:'
fill '#6B7280'
font-size 12
text 65,222 '(Linear - Jalan Lurus)'

# Step boxes
fill 'white'
stroke '#D1D5DB' stroke-width 1
roundrectangle 70,240 440,264 8,8
roundrectangle 70,278 440,302 8,8
roundrectangle 70,316 440,340 8,8
roundrectangle 70,354 440,378 8,8
roundrectangle 70,392 440,416 8,8
stroke 'none'
fill '#1F2937'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 90,258 'Baris 1: eksekusi'
text 90,296 'Baris 2: eksekusi'
text 90,334 'Baris 3: eksekusi'
text 90,372 'Baris 4: eksekusi'
text 90,410 'Baris 5: eksekusi'

# Arrows between steps
fill '#6B7280'
line 255,264 255,274
polygon 250,270 260,270 255,280
line 255,302 255,312
polygon 250,308 260,308 255,318
line 255,340 255,350
polygon 250,346 260,346 255,356
line 255,378 255,388
polygon 250,384 260,384 255,394

# RIGHT: With if-else
fill '#ECFDF5'
stroke '#047857' stroke-width 2
roundrectangle 480,175 900,435 12,12
stroke 'none'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 500,202 'DENGAN if-else (Bercabang):'
fill '#6B7280'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 12
text 500,222 '(Bisa pilih jalan!)'

# Start step
fill '#EFF6FF'
stroke '#3B82F6' stroke-width 1
roundrectangle 540,240 840,262 10,10
stroke 'none'
fill '#111111'
font-size 12
text 620,256 'Baris 1: eksekusi'

# Arrow
fill '#6B7280'
line 690,262 690,278
polygon 684,274 696,274 690,286

# Diamond simplified
fill '#FEF3C7'
stroke '#F59E0B' stroke-width 1
roundrectangle 580,290 800,314 6,6
stroke 'none'
fill '#78350F'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 12
text 660,306 'Kondisi?'

# TRUE box
fill 'white'
stroke '#047857' stroke-width 1
roundrectangle 500,335 680,360 8,8
stroke 'none'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 11
text 510,320 'TRUE'
text 520,352 'if block'

# FALSE box
fill 'white'
stroke '#B91C1C' stroke-width 1
roundrectangle 710,335 890,360 8,8
stroke 'none'
fill '#B91C1C'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 11
text 720,320 'FALSE'
text 730,352 'else block'

# Conclusion box
fill '#EFF6FF'
stroke '#1E3A5F' stroke-width 2
roundrectangle 40,455 900,540 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 16
text 65,482 'KESIMPULAN:'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
fill '#1F2937'
text 65,506 'Control Structure membuat kode bisa BERCABANG - tidak cuma jalan lurus!'
fill '#1E3A5F'
font-size 13
text 65,530 'if-else = salah satu control structure. Nanti belajar loop, switch, dll.'
MVGEOF

magick convert mvg:/tmp/diagram5.mvg -quality 92 "$OUTDIR/10-control-structure.jpg" 2>/dev/null
echo "Created: 10-control-structure.jpg"


# ============================================================
# DIAGRAM 6: Century Example
# ============================================================
cat > /tmp/diagram6.mvg << 'MVGEOF'
viewbox 0 0 940 700
fill 'white'
rectangle 0,0 940,700

# Title bar
fill '#047857'
roundrectangle 30,20 910,65 12,12
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 22
text 120,50 'Contoh: Membuat Variabel Secara Kondisional'

# Problem box
fill '#FFF7ED'
stroke '#F59E0B' stroke-width 2
roundrectangle 40,80 900,165 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,108 'MASALAH: Tentukan abad kelahiran seseorang.'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
fill '#1F2937'
text 65,132 'Lahir <= tahun 2000 = abad 20. Lahir > tahun 2000 = abad 21.'
fill '#78350F'
font-size 12
text 65,156 'ANALOGI: Seperti menentukan anak SD atau SMP berdasarkan umur.'

# WRONG box
fill '#FEF2F2'
stroke '#B91C1C' stroke-width 2
roundrectangle 40,180 460,390 12,12
stroke 'none'
fill '#B91C1C'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 60,205 'SALAH (Error!):'
fill '#1F2937'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 70,230 'if (birthYear <= 2000) {'
text 85,252 '  let century = 20;'
text 70,274 '} else {'
text 85,296 '  let century = 21;'
text 70,318 '}'
text 70,340 'console.log(century);'
fill '#B91C1C'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 70,368 '// ERROR! century is not defined'

# CORRECT box
fill '#ECFDF5'
stroke '#047857' stroke-width 2
roundrectangle 480,180 900,390 12,12
stroke 'none'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 500,205 'BENAR:'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 510,232 'let century;  // deklarasi di LUAR!'
fill '#1F2937'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 510,258 'if (birthYear <= 2000) {'
text 530,280 '  century = 20;  // reassign'
text 510,302 '} else {'
text 530,324 '  century = 21;  // reassign'
text 510,346 '}'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 510,375 'console.log(century); // OK!'

# Scope explanation
fill '#F5F3FF'
stroke '#6D28D9' stroke-width 2
roundrectangle 40,405 900,540 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,432 'KENAPA HARUS DI LUAR? (Konsep Scope)'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
fill '#1F2937'
text 65,458 'Variabel yang dibuat di DALAM kurung kurawal { } hanya hidup di dalamnya.'
text 65,482 'Keluar dari kurung kurawal = variabelnya hilang (seperti hantu!).'
fill '#4C1D95'
text 65,508 'ANALOGI: Seperti bikin pesan di botol di dalam kamar.'
text 65,530 'Kalau kamar dikunci, orang di luar tidak bisa baca pesanmu!'

# Test header
fill '#1E3A5F'
roundrectangle 40,555 900,580 10,10
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 380,573 'Hasil Pengujian'

# Test row 1
fill '#ECFDF5'
stroke '#D1D5DB' stroke-width 1
roundrectangle 45,588 895,618 8,8
stroke 'none'
fill '#1F2937'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 65,608 'birthYear = 1991'
text 280,608 '1991 <= 2000 = true'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 530,608 'century = 20 (Abad 20)'

# Test row 2
fill '#EFF6FF'
stroke '#D1D5DB' stroke-width 1
roundrectangle 45,624 895,654 8,8
stroke 'none'
fill '#1F2937'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 65,644 'birthYear = 2012'
text 280,644 '2012 <= 2000 = false'
fill '#1E3A5F'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 530,644 'century = 21 (Abad 21)'
MVGEOF

magick convert mvg:/tmp/diagram6.mvg -quality 92 "$OUTDIR/10-century-example.jpg" 2>/dev/null
echo "Created: 10-century-example.jpg"


# ============================================================
# DIAGRAM 7: Ringkasan
# ============================================================
cat > /tmp/diagram7.mvg << 'MVGEOF'
viewbox 0 0 940 780
fill 'white'
rectangle 0,0 940,780

# Title bar
fill '#1E3A5F'
roundrectangle 30,20 910,65 12,12
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 22
text 280,50 'Ringkasan: if-else Statement'

# Step 1
fill '#EFF6FF'
stroke '#3B82F6' stroke-width 2
roundrectangle 40,80 900,158 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,108 '1. TULIS if dan kondisi di dalam kurung ( )'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 65,132 'if (kondisi) { ... }'
fill '#1F2937'
font-size 13
text 65,152 'Kondisi = kode yang menghasilkan true atau false'

# Step 2
fill '#ECFDF5'
stroke '#047857' stroke-width 2
roundrectangle 40,170 900,248 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,198 '2. Kalau TRUE, kode di dalam { } dijalankan'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
fill '#1F2937'
text 65,222 'Bisa 1 baris atau banyak baris - semua akan dieksekusi!'
text 65,244 'ANALOGI: Seperti pintu yang terbuka kalau kuncinya cocok.'

# Step 3
fill '#FEF2F2'
stroke '#B91C1C' stroke-width 2
roundrectangle 40,260 900,340 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,288 '3. Kalau FALSE, kode di else { } yang dijalankan'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
fill '#1F2937'
text 65,312 'else block = jalan alternatif kalau kondisi salah.'
text 65,334 'ANALOGI: Seperti jalur detour kalau jalan utama ditutup.'

# Step 4
fill '#FFF7ED'
stroke '#F59E0B' stroke-width 2
roundrectangle 40,352 900,410 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,378 '4. else block itu OPSIONAL (boleh ada, boleh tidak)'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
fill '#1F2937'
text 65,400 'Kalau tidak ada else dan kondisi false, JS cuma lanjut ke baris berikutnya.'

# Template box
fill '#F9FAFB'
stroke '#D1D5DB' stroke-width 2
roundrectangle 40,425 900,610 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,452 'Template if-else:'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
fill '#047857'
text 90,478 'if (kondisi) {'
fill '#6B7280'
text 110,498 '// kode yang jalan kalau TRUE'
fill '#B91C1C'
text 90,518 '} else {'
fill '#6B7280'
text 110,538 '// kode yang jalan kalau FALSE'
fill '#1F2937'
text 90,558 '}'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 90,585 'Contoh:'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 90,605 'if (age >= 18) { ... } else { ... }'

# Important box
fill '#F5F3FF'
stroke '#6D28D9' stroke-width 2
roundrectangle 40,625 900,700 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,652 'PENTING: if-else = salah satu konsep TERPENTING dalam programming!'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
fill '#1F2937'
text 65,678 'Hampir semua program butuh keputusan. Ini baru awal - nanti ada else-if, switch, dll.'
MVGEOF

magick convert mvg:/tmp/diagram7.mvg -quality 92 "$OUTDIR/10-ringkasan-if-else.jpg" 2>/dev/null
echo "Created: 10-ringkasan-if-else.jpg"

echo ""
echo "All diagrams regenerated with high contrast!"
