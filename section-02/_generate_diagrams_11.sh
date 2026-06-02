#!/usr/bin/env bash
# Generate educational diagrams for Type Conversion & Coercion lesson.
# All diagrams: white background, dark text, colored borders only, high contrast.

OUTDIR="/home/jackrizh/Documents/belajar-coding/javascript/fundamental/section-02/images"
mkdir -p "$OUTDIR"

F="/usr/share/fonts/TTF/DejaVuSans.ttf"
B="/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"

# Shared palette
NAVY="#1E3A5F"
GRN="#047857"
RED="#B91C1C"
AMB="#92400E"
PUR="#6D28D9"
BLU="#2563EB"
TXT="#111111"
SUB="#374151"
MUT="#6B7280"
# Light fills (very pale)
LGRN="#ECFDF5"
LRED="#FEF2F2"
LBLU="#EFF6FF"
LAMB="#FFF7ED"
LPUR="#F5F3FF"
LGRY="#F3F4F6"

echo "Generating diagrams..."

# ============================================================
# DIAGRAM 1: Type Conversion vs Type Coercion (Overview)
# ============================================================
cat > /tmp/d11_1.mvg << 'EOF'
viewbox 0 0 940 560
fill 'white'
rectangle 0,0 940,560

# Title bar
fill '#1E3A5F'
roundrectangle 30,20 910,65 12,12
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 22
text 200,50 'Type Conversion vs Type Coercion'

# LEFT: Type Conversion
fill '#ECFDF5'
stroke '#047857' stroke-width 2
roundrectangle 40,85 460,310 12,12
stroke 'none'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 18
text 120,115 'TYPE CONVERSION'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 70,140 '(Manual / Explicit)'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 60,170 'Kamu SENDIRI yang mengubah tipe data.'
text 60,195 'ANALOGI: Kamu sendiri menukar'
text 60,215 'baju seragam sekolah jadi baju olahraga.'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 60,250 'Contoh:'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 75,275 'Number("1991")   => 1991 (number)'
text 75,298 'String(23)        => "23" (string)'

# RIGHT: Type Coercion
fill '#FEF2F2'
stroke '#B91C1C' stroke-width 2
roundrectangle 480,85 900,310 12,12
stroke 'none'
fill '#B91C1C'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 18
text 560,115 'TYPE COERCION'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 510,140 '(Otomatis / Implicit)')
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 500,170 'JavaScript OTOMATIS mengubah tipe'
text 500,195 'di belakang layar tanpa kamu suruh.'
text 500,215 'ANALOGI: Tukang parkir otomatis ganti'
text 500,235 'sepatu kamu saat masuk mushola.'
fill '#B91C1C'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 500,260 'Contoh:'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 515,285 '"I am " + 23 + " years old"'
text 515,308 '=> "I am 23 years old" (otomatis!)'

# Bottom note
fill '#F5F3FF'
stroke '#6D28D9' stroke-width 2
roundrectangle 40,330 900,400 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,358 'PERBEDAAN UTAMA:'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
fill '#374151'
text 65,382 'Conversion = kamu tulis sendiri. Coercion = JavaScript lakukan otomatis.'

# Three types box
fill '#FFF7ED'
stroke '#F59E0B' stroke-width 2
roundrectangle 40,415 900,530 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 16
text 65,445 'JavaScript hanya bisa convert ke 3 tipe:'
fill '#2563EB'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 80,478 'Number()    String()    Boolean()'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 80,505 'TIDAK bisa convert ke undefined atau null.'
text 80,525 'Boolean punya aturan khusus (dibahas di materi truthy/falsy).'
EOF

magick convert mvg:/tmp/d11_1.mvg -quality 92 "$OUTDIR/11-konversi-vs-koersi.jpg" 2>/dev/null
echo "Created: 11-konversi-vs-koersi.jpg"


# ============================================================
# DIAGRAM 2: Number() Function — String ke Number
# ============================================================
cat > /tmp/d11_2.mvg << 'EOF'
viewbox 0 0 940 620
fill 'white'
rectangle 0,0 940,620

# Title bar
fill '#047857'
roundrectangle 30,20 910,65 12,12
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 22
text 230,50 'Number() : Mengubah String jadi Angka'

# Problem box
fill '#FEF2F2'
stroke '#B91C1C' stroke-width 2
roundrectangle 40,85 900,190 12,12
stroke 'none'
fill '#B91C1C'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 65,110 'MASALAH:'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 65,133 'Input dari form HTML selalu berupa STRING:'
text 65,155 'const inputYear = "1991";  // string, bukan number!'
text 65,178 'inputYear + 18  =>  "199118"  (disambung, bukan dijumlahkan!)'

# Solution box
fill '#ECFDF5'
stroke '#047857' stroke-width 2
roundrectangle 40,205 900,310 12,12
stroke 'none'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 65,230 'SOLUSI: Pakai Number()'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 65,258 'Number(inputYear)  // mengubah "1991" jadi 1991'
text 65,282 'Number(inputYear) + 18  =>  2009  (benar!)'
fill '#2563EB'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 65,305 'PENTING: Huruf N besar! number() salah, Number() benar.'

# Warning box
fill '#FFF7ED'
stroke '#F59E0B' stroke-width 2
roundrectangle 40,325 900,400 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 65,350 'INGAT: Variabel asli TIDAK berubah!'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
fill '#374151'
text 65,375 'Number(inputYear) bikin nilai baru, tapi inputYear tetap string "1991".'

# NaN box
fill '#F5F3FF'
stroke '#6D28D9' stroke-width 2
roundrectangle 40,415 900,530 12,12
stroke 'none'
fill '#6D28D9'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,445 'NaN = Not a Number (Tapi sebenarnya tetap number!)'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 65,472 'Number("Jonas")  =>  NaN  (gagal convert!)'
text 65,498 'typeof NaN       =>  "number" (aneh tapi bener!)'
fill '#374151'
font-size 13
text 65,522 'NaN muncul kalau operasi angka GAGAL menghasilkan angka.'
text 65,545 'Artinya: NaN = "invalid number", bukan "bukan number".'

# Bottom note
fill '#F3F4F6'
stroke '#D1D5DB' stroke-width 2
roundrectangle 40,545 900,600 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 65,570 'ANALOGI: Number() itu seperti kasir toko yang cek uang.'
text 65,592 'Kalau uang asli = bisa ditukar. Kalau uang palsu ("Jonas") = NaN (ditolak!).'
EOF

magick convert mvg:/tmp/d11_2.mvg -quality 92 "$OUTDIR/11-number-function.jpg" 2>/dev/null
echo "Created: 11-number-function.jpg"


# ============================================================
# DIAGRAM 3: String() Function
# ============================================================
cat > /tmp/d11_3.mvg << 'EOF'
viewbox 0 0 940 350
fill 'white'
rectangle 0,0 940,350

# Title bar
fill '#2563EB'
roundrectangle 30,20 910,65 12,12
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 22
text 300,50 'String() : Mengubah Angka jadi Teks'

# Content box
fill '#EFF6FF'
stroke '#2563EB' stroke-width 2
roundrectangle 40,85 900,210 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 65,112 'Cara pakai:'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 80,138 'String(23)  =>  "23" (sekarang jadi string!)'
text 80,165 'Huruf S besar! string() salah, String() benar.'
fill '#374151'
font-size 13
text 80,192 'Di console: number warna PINK, string warna PUTIH.'

# Note box
fill '#F3F4F6'
stroke '#D1D5DB' stroke-width 2
roundrectangle 40,225 900,330 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 65,252 'Kapan dipakai?'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
fill '#374151'
text 80,278 'Lebih jarang dipakai daripada Number().'
text 80,300 'Karena JavaScript punya type coercion otomatis'
text 80,322 'yang sering menconvert ke string tanpa kita tulis String().'
EOF

magick convert mvg:/tmp/d11_3.mvg -quality 92 "$OUTDIR/11-string-function.jpg" 2>/dev/null
echo "Created: 11-string-function.jpg"


# ============================================================
# DIAGRAM 4: Type Coercion Rules — Operator Table
# ============================================================
cat > /tmp/d11_4.mvg << 'EOF'
viewbox 0 0 940 640
fill 'white'
rectangle 0,0 940,640

# Title bar
fill '#B91C1C'
roundrectangle 30,20 910,65 12,12
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 22
text 210,50 'Type Coercion: Aturan per Operator'

# Explanation
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 65,95 'JavaScript otomatis convert tipe data BERDASARKAN operator yang dipakai:'
text 65,118 'ANALOGI: Seperti wasit yang tentukan aturan permainan beda-beda tiap olahraga.'

# Table header
fill '#1E3A5F'
roundrectangle 40,140 900,170 8,8
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 60,162 'Operator'
text 220,162 'Contoh'
text 530,162 'Yang Diconvert'
text 730,162 'Hasil'

# Row 1: Plus (string direction)
fill 'white'
stroke '#E5E7EB' stroke-width 1
roundrectangle 40,175 900,215 4,4
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 60,198 '+ (plus)'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 220,198 '"I am " + 23'
fill '#2563EB'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 530,198 'Number => String'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 730,198 '"I am 23"'

# Row 2: Minus (number direction)
fill '#F3F4F6'
stroke '#E5E7EB' stroke-width 1
roundrectangle 40,220 900,260 4,4
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 60,243 '- (minus)'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 220,243 '"23" - "10" - "3"'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 530,243 'String => Number'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 730,243 '10 (number)'

# Row 3: Multiply
fill 'white'
stroke '#E5E7EB' stroke-width 1
roundrectangle 40,265 900,305 4,4
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 60,288 '* (kali)'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 220,288 '"23" * "2"'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 530,288 'String => Number'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 730,288 '46 (number)'

# Row 4: Divide
fill '#F3F4F6'
stroke '#E5E7EB' stroke-width 1
roundrectangle 40,310 900,350 4,4
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 60,333 '/ (bagi)'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 220,333 '"23" / "2"'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 530,333 'String => Number'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 730,333 '11.5 (number)'

# Key insight
fill '#F5F3FF'
stroke '#6D28D9' stroke-width 2
roundrectangle 40,370 900,445 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,398 'RAHASIANYA:'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
fill '#374151'
text 65,422 'Operator +  =>  convert ke STRING (kecuali keduanya number)'
text 65,445 'Operator - * /  =>  convert ke NUMBER selalu!'

# Warning box
fill '#FEF2F2'
stroke '#B91C1C' stroke-width 2
roundrectangle 40,460 900,530 12,12
stroke 'none'
fill '#B91C1C'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 65,485 'HATI-HATI: Ini yang sering bikin bug di JavaScript!'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 65,510 '"23" + 10 + 3  =>  "23103" (disambung string!)'
text 65,533 '"23" - 10 - 3  =>  10 (dihitung angka!)'

# Template literals note
fill '#ECFDF5'
stroke '#047857' stroke-width 2
roundrectangle 40,545 900,625 12,12
stroke 'none'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 65,570 'TEMPLATE LITERALS juga pakai coercion:'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 80,595 '`I am ${23} years old`  =>  "I am 23 years old"'
text 80,618 'Template literal otomatis convert semua value jadi string.'
EOF

magick convert mvg:/tmp/d11_4.mvg -quality 92 "$OUTDIR/11-koersi-operator.jpg" 2>/dev/null
echo "Created: 11-koersi-operator.jpg"


# ============================================================
# DIAGRAM 5: Guess the Output Game
# ============================================================
cat > /tmp/d11_5.mvg << 'EOF'
viewbox 0 0 940 720
fill 'white'
rectangle 0,0 940,720

# Title bar
fill '#92400E'
roundrectangle 30,20 910,65 12,12
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 22
text 260,50 'Permainan: Tebak Output-nya!'

# Challenge 1
fill '#ECFDF5'
stroke '#047857' stroke-width 2
roundrectangle 40,85 900,260 12,12
stroke 'none'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,112 'Soal 1:'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 80,140 'let n = "1" + 1;   // "1" (string) + 1 (number)'
text 80,165 'n = n - 1;'
text 80,190 'console.log(n);   // ???'
fill '#6D28D9'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 80,220 'Jawaban: 10 (number!)'
fill '#374151'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 80,248 'Kenapa? "1"+1 => "11" (plus = string), lalu "11"-1 => 10 (minus = number)'

# Challenge 2
fill '#EFF6FF'
stroke '#2563EB' stroke-width 2
roundrectangle 40,275 900,440 12,12
stroke 'none'
fill '#2563EB'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,302 'Soal 2:'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 80,330 '2 + 3 + 4 + "5"'
fill '#6D28D9'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 80,362 'Jawaban: "95" (string!)'
fill '#374151'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 80,390 'Kenapa? 2+3=5, 5+4=9, lalu 9+"5" => "95"'
text 80,415 '(dihitung dari kiri, terus ketemu string di akhir)'

# Challenge 3
fill '#FFF7ED'
stroke '#F59E0B' stroke-width 2
roundrectangle 40,455 900,640 12,12
stroke 'none'
fill '#92400E'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,482 'Soal 3:'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 80,510 '"10" - "4" - "3" - 2 + "5"'
fill '#6D28D9'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 80,542 'Jawaban: "15" (string!)'
fill '#374151'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 13
text 80,570 '"10"-"4" = 6, 6-"3" = 3, 3-2 = 1'
text 80,595 'lalu 1+"5" => "15" (plus = convert ke string!)'
text 80,625 'Kuncinya: lihat operator TERAKHIR itu + atau -!*'

# Bottom tip
fill '#F5F3FF'
stroke '#6D28D9' stroke-width 2
roundrectangle 40,655 900,705 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 65,680 'TIPS: Evaluasi dari KIRI ke KANAN, perhatikan setiap operator!'
text 65,700 'Plus = sambung string. Minus/Kali/Bagi = hitung angka.'
EOF

magick convert mvg:/tmp/d11_5.mvg -quality 92 "$OUTDIR/11-tebak-output.jpg" 2>/dev/null
echo "Created: 11-tebak-output.jpg"


# ============================================================
# DIAGRAM 6: Ringkasan
# ============================================================
cat > /tmp/d11_6.mvg << 'EOF'
viewbox 0 0 940 650
fill 'white'
rectangle 0,0 940,650

# Title bar
fill '#1E3A5F'
roundrectangle 30,20 910,65 12,12
fill 'white'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 22
text 310,50 'Ringkasan: Conversion & Coercion'

# Summary 1
fill '#ECFDF5'
stroke '#047857' stroke-width 2
roundrectangle 40,85 900,155 12,12
stroke 'none'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,112 '1. Type Conversion = MANUAL'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 80,138 'Number("1991") => 1991    |    String(23) => "23"'

# Summary 2
fill '#FEF2F2'
stroke '#B91C1C' stroke-width 2
roundrectangle 40,170 900,260 12,12
stroke 'none'
fill '#B91C1C'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,198 '2. Type Coercion = OTOMATIS (JavaScript yang lakukan)'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 80,225 'Operator + => convert ke STRING'
text 80,250 'Operator - * / => convert ke NUMBER'

# Summary 3
fill '#F5F3FF'
stroke '#6D28D9' stroke-width 2
roundrectangle 40,275 900,345 12,12
stroke 'none'
fill '#6D28D9'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,302 '3. NaN = Invalid Number (bukan "bukan number")'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 80,330 'Number("Jonas") => NaN  |  typeof NaN => "number"'

# Summary 4
fill '#FFF7ED'
stroke '#F59E0B' stroke-width 2
roundrectangle 40,360 900,430 12,12
stroke 'none'
fill '#92400E'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,388 '4. Variabel asli TIDAK berubah!'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 80,415 'Number(inputYear) bikin nilai BARU. inputYear tetap string.'

# Summary 5
fill '#EFF6FF'
stroke '#2563EB' stroke-width 2
roundrectangle 40,445 900,520 12,12
stroke 'none'
fill '#2563EB'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 15
text 65,472 '5. Coercion itu BERGAYA, bukan musuh!'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans.ttf' font-size 14
text 80,498 'Bikin kode lebih pendek dan mudah dibaca.'
text 80,518 'Asal kamu PAHAM aturannya, bug bisa dihindari.'

# Key table
fill '#F3F4F6'
stroke '#D1D5DB' stroke-width 2
roundrectangle 40,535 900,640 12,12
stroke 'none'
fill '#111111'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 14
text 65,560 'Cheat Sheet:'
fill '#047857'
font '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf' font-size 13
text 80,585 'Number("123")  =>  123        String(123)  =>  "123"'
fill '#B91C1C'
text 80,610 'Number("abc")  =>  NaN        "5" + 3      =>  "53"'
fill '#2563EB'
text 80,635 '"10" - 3       =>  7          "10" * 2     =>  20'
EOF

magick convert mvg:/tmp/d11_6.mvg -quality 92 "$OUTDIR/11-ringkasan-konversi.jpg" 2>/dev/null
echo "Created: 11-ringkasan-konversi.jpg"

echo ""
echo "All 6 diagrams generated with high contrast!"
