#!/usr/bin/env python3
"""Generate educational diagrams for Data Types lesson."""

from PIL import Image, ImageDraw, ImageFont
import os

OUTPUT_DIR = "/home/jackrizh/Documents/belajar-coding/javascript/fundamental/section-02/images"

def get_font(size=20, bold=False):
    paths = [
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/TTF/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_rounded_rect(draw, xy, fill, outline=None, radius=15, width=2):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def draw_arrow(draw, start, end, fill="black", width=3):
    draw.line([start, end], fill=fill, width=width)
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    length = (dx**2 + dy**2) ** 0.5
    if length == 0:
        return
    ux, uy = dx/length, dy/length
    px, py = -uy, ux
    arrow_size = 12
    tip = end
    left = (tip[0] - arrow_size*ux + arrow_size*px*0.5, tip[1] - arrow_size*uy + arrow_size*py*0.5)
    right = (tip[0] - arrow_size*ux - arrow_size*px*0.5, tip[1] - arrow_size*uy - arrow_size*py*0.5)
    draw.polygon([tip, left, right], fill=fill)

def draw_text_center(draw, box, text, font, fill="black"):
    x0, y0, x1, y1 = box
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = (x0 + x1 - tw) // 2
    y = (y0 + y1 - th) // 2
    draw.text((x, y), text, fill=fill, font=font)


# ============================================================
# DIAGRAM 1: Primitive vs Object
# ============================================================
def create_primitive_vs_object():
    W, H = 950, 480
    img = Image.new("RGB", (W, H), "#F0F4F8")
    draw = ImageDraw.Draw(img)
    title_font = get_font(26, bold=True)
    label_font = get_font(20)
    small_font = get_font(15)
    
    draw_text_center(draw, (0, 10, W, 50), "Dua Kelompok Value: Primitive vs Object", title_font, "#2D3748")
    
    # Root node
    draw_rounded_rect(draw, (340, 65, 610, 110), "#4A5568", radius=12)
    draw_text_center(draw, (340, 68, 610, 108), "SEMUA VALUE", get_font(20, bold=True), "#FFF")
    
    # Left branch: Primitive
    draw_arrow(draw, (400, 110), (250, 150), fill="#38A169", width=3)
    draw_rounded_rect(draw, (50, 150, 450, 440), "#F0FFF4", outline="#38A169", radius=15, width=3)
    draw_rounded_rect(draw, (55, 153, 445, 188), "#38A169", radius=10)
    draw_text_center(draw, (55, 155, 445, 186), "PRIMITIVE (7 jenis)", get_font(18, bold=True), "#FFF")
    
    primitives = [
        ("Number", "23, 3.14, -7", "#4299E1"),
        ("String", "'Jonas', \"Hello\"", "#38A169"),
        ("Boolean", "true, false", "#E53E3E"),
        ("Undefined", "(kosong, belum diisi)", "#D69E2E"),
        ("Null", "(sengaja kosong)", "#805AD5"),
        ("Symbol", "Symbol('id') — unik", "#319795"),
        ("BigInt", "9007199254740991n — raksasa", "#C53030"),
    ]
    
    for i, (name, desc, color) in enumerate(primitives):
        y = 198 + i * 34
        draw_rounded_rect(draw, (70, y, 200, y+28), color, radius=6)
        draw_text_center(draw, (70, y, 200, y+28), name, get_font(13, bold=True), "#FFF")
        draw.text((210, y+4), desc, fill="#4A5568", font=get_font(13))
    
    # Right branch: Object
    draw_arrow(draw, (550, 110), (700, 150), fill="#E53E3E", width=3)
    draw_rounded_rect(draw, (500, 150, 920, 440), "#FFF5F5", outline="#E53E3E", radius=15, width=3)
    draw_rounded_rect(draw, (505, 153, 915, 188), "#E53E3E", radius=10)
    draw_text_center(draw, (505, 155, 915, 186), "OBJECT", get_font(18, bold=True), "#FFF")
    
    draw_rounded_rect(draw, (530, 200, 890, 320), "#FFF", outline="#FEB2B2", radius=10)
    draw.text((545, 210), "Object itu seperti LEMARI", fill="#C53030", font=get_font(16, bold=True))
    draw.text((545, 235), "dengan banyak laci.", fill="#C53030", font=get_font(16))
    draw.text((545, 265), "Tiap laci bisa menyimpan", fill="#975A16", font=get_font(14))
    draw.text((545, 285), "data yang berbeda.", fill="#975A16", font=get_font(14))
    draw.text((545, 310), "(Dipelajari nanti!)", fill="#A0AEC0", font=get_font(14))
    
    draw_rounded_rect(draw, (530, 335, 890, 420), "#FEFCBF", outline="#D69E2E", radius=10)
    draw.text((545, 345), "Sekarang fokus ke", fill="#744210", font=get_font(16, bold=True))
    draw.text((545, 370), "7 PRIMITIVE dulu!", fill="#D69E2E", font=get_font(22, bold=True))
    draw.text((545, 400), "Object menyusul :)", fill="#975A16", font=get_font(14))
    
    # Arrow labels
    draw.text((290, 125), "Belajar ini!", fill="#38A169", font=get_font(13, bold=True))
    draw.text((610, 125), "Nanti aja", fill="#E53E3E", font=get_font(13))
    
    img.save(os.path.join(OUTPUT_DIR, "05-primitive-vs-object.jpg"), quality=90)
    print("Created: 05-primitive-vs-object.jpg")


# ============================================================
# DIAGRAM 2: 7 Tipe Data Primitive
# ============================================================
def create_tujuh_tipe_data():
    W, H = 950, 650
    img = Image.new("RGB", (W, H), "#FFFBEB")
    draw = ImageDraw.Draw(img)
    title_font = get_font(26, bold=True)
    label_font = get_font(18)
    small_font = get_font(14)
    
    draw_text_center(draw, (0, 10, W, 50), "7 Tipe Data Primitive di JavaScript", title_font, "#744210")
    
    # Top 3 most important
    draw_rounded_rect(draw, (20, 60, 930, 85), "#38A169", radius=10)
    draw_text_center(draw, (20, 62, 930, 83), "3 PALING PENTING (paling sering dipakai)", get_font(15, bold=True), "#FFF")
    
    types = [
        # (name, example, description, analogy, color, is_important)
        ("Number", "23, 3.14, -7", "Semua angka\n(selalu desimal)", "Timbangan digital", "#4299E1", True),
        ("String", "'Jonas', \"Hi\"", "Teks\n(WAJIB kutip!)", "Surat dalam amplop", "#38A169", True),
        ("Boolean", "true / false", "Hanya benar/salah\n(untuk keputusan)", "Saklar lampu", "#E53E3E", True),
        ("Undefined", "(otomatis)", "Kotak masih kosong\n(belum diisi)", "Kotak kosong baru", "#D69E2E", False),
        ("Null", "null", "Sengaja dikosongkan", "Isi kotak dikeluarkan", "#805AD5", False),
        ("Symbol", "Symbol('id')", "Unik, tidak berubah\n(jarang dipakai)", "Sidik jari", "#319795", False),
        ("BigInt", "123456789n", "Angka super besar\n(jarang dipakai)", "Truk raksasa", "#C53030", False),
    ]
    
    y_start = 95
    for i, (name, example, desc, analogy, color, important) in enumerate(types):
        y = y_start + i * 77
        
        bg = "#F0FFF4" if important else "#FFF"
        border = color
        draw_rounded_rect(draw, (20, y, 930, y+72), bg, outline=border, radius=12, width=2 if important else 1)
        
        # Name badge
        draw_rounded_rect(draw, (30, y+8, 150, y+42), color, radius=8)
        draw_text_center(draw, (30, y+8, 150, y+42), name, get_font(16, bold=True), "#FFF")
        
        if important:
            draw.text((155, y+14), "*", fill="#E53E3E", font=get_font(18, bold=True))
        
        # Example
        draw_rounded_rect(draw, (175, y+8, 350, y+42), "#F7FAFC", outline="#CBD5E0", radius=6)
        draw_text_center(draw, (175, y+8, 350, y+42), example, get_font(13), "#4A5568")
        
        # Description
        draw.text((365, y+6), desc, fill="#2D3748", font=get_font(13))
        
        # Analogy
        draw_rounded_rect(draw, (610, y+5, 920, y+65), "#FFFBEB", outline="#D69E2E", radius=8)
        draw.text((620, y+10), "Analogi:", fill="#975A16", font=get_font(11, bold=True))
        draw.text((620, y+25), analogy, fill="#744210", font=get_font(14))
    
    img.save(os.path.join(OUTPUT_DIR, "05-tujuh-tipe-data.jpg"), quality=90)
    print("Created: 05-tujuh-tipe-data.jpg")


# ============================================================
# DIAGRAM 3: Dynamic Typing
# ============================================================
def create_dynamic_typing():
    W, H = 950, 600
    img = Image.new("RGB", (W, H), "#EBF8FF")
    draw = ImageDraw.Draw(img)
    title_font = get_font(24, bold=True)
    label_font = get_font(18)
    small_font = get_font(14)
    
    draw_text_center(draw, (0, 10, W, 45), "Dynamic Typing: Variable Bisa Ganti Tipe!", title_font, "#2B6CB0")
    
    # Key concept box
    draw_rounded_rect(draw, (30, 55, 920, 110), "#FEFCBF", outline="#D69E2E", radius=12)
    draw_text_center(draw, (30, 58, 920, 85), "Yang punya tipe = VALUE, bukan VARIABLE!", get_font(20, bold=True), "#744210")
    draw_text_center(draw, (30, 85, 920, 108), "Variable cuma kotak. Isinya yang punya tipe. Ganti isi = ganti tipe.", small_font, "#975A16")
    
    # Step 1: Initial
    draw_rounded_rect(draw, (30, 125, 300, 260), "#C6F6D5", outline="#38A169", radius=12)
    draw_rounded_rect(draw, (35, 128, 295, 158), "#38A169", radius=8)
    draw_text_center(draw, (35, 130, 295, 155), "Step 1: Buat Variable", get_font(14, bold=True), "#FFF")
    
    draw_rounded_rect(draw, (50, 170, 280, 248), "#1A202C", radius=8)
    draw.text((60, 178), "let x = 23;", fill="#68D391", font=get_font(16))
    draw.text((60, 205), "typeof x = \"number\"", fill="#63B3ED", font=get_font(14))
    draw.text((60, 225), "// Kotak x berisi Number", fill="#A0AEC0", font=get_font(12))
    
    # Arrow 1→2
    draw_arrow(draw, (305, 195), (340, 195), fill="#4299E1", width=3)
    draw.text((305, 175), "ganti", fill="#4299E1", font=get_font(12))
    draw.text((305, 215), "isi", fill="#4299E1", font=get_font(12))
    
    # Step 2: Reassign
    draw_rounded_rect(draw, (345, 125, 615, 260), "#BEE3F8", outline="#4299E1", radius=12)
    draw_rounded_rect(draw, (350, 128, 610, 158), "#4299E1", radius=8)
    draw_text_center(draw, (350, 130, 610, 155), "Step 2: Ganti Isi (reassign)", get_font(14, bold=True), "#FFF")
    
    draw_rounded_rect(draw, (365, 170, 595, 248), "#1A202C", radius=8)
    draw.text((375, 178), "x = 'Jonas';", fill="#F6AD55", font=get_font(16))
    draw.text((375, 205), "typeof x = \"string\"", fill="#63B3ED", font=get_font(14))
    draw.text((375, 225), "// TANPA let! Kotak masih sama", fill="#A0AEC0", font=get_font(12))
    
    # Arrow 2→3
    draw_arrow(draw, (620, 195), (655, 195), fill="#E53E3E", width=3)
    draw.text((622, 175), "ganti", fill="#E53E3E", font=get_font(12))
    draw.text((622, 215), "lagi", fill="#E53E3E", font=get_font(12))
    
    # Step 3: Reassign again
    draw_rounded_rect(draw, (660, 125, 930, 260), "#FED7D7", outline="#E53E3E", radius=12)
    draw_rounded_rect(draw, (665, 128, 925, 158), "#E53E3E", radius=8)
    draw_text_center(draw, (665, 130, 925, 155), "Step 3: Ganti Lagi!", get_font(14, bold=True), "#FFF")
    
    draw_rounded_rect(draw, (680, 170, 910, 248), "#1A202C", radius=8)
    draw.text((690, 178), "x = true;", fill="#FC8181", font=get_font(16))
    draw.text((690, 205), "typeof x = \"boolean\"", fill="#63B3ED", font=get_font(14))
    draw.text((690, 225), "// Fleksibel sekali!", fill="#A0AEC0", font=get_font(12))
    
    # Box analogy
    draw_rounded_rect(draw, (30, 280, 930, 440), "#FFF", outline="#805AD5", radius=15)
    draw_text_center(draw, (30, 283, 930, 310), "Analogi Kotak Serbaguna", label_font, "#553C9A")
    
    # Three boxes showing transformation
    boxes_data = [
        (50, 325, 280, 430, "Kotak 'x'", "Isi: 23", "(Number)", "#38A169", "#C6F6D5"),
        (330, 325, 560, 430, "Kotak 'x'", "Isi: 'Jonas'", "(String)", "#4299E1", "#BEE3F8"),
        (610, 325, 840, 430, "Kotak 'x'", "Isi: true", "(Boolean)", "#E53E3E", "#FED7D7"),
    ]
    
    for x0, y0, x1, y1, label, isi, tipe, color, bg in boxes_data:
        draw_rounded_rect(draw, (x0, y0, x1, y1), bg, outline=color, radius=10, width=2)
        draw_rounded_rect(draw, (x0+10, y0-10, x0+140, y0+12), color, radius=6)
        draw_text_center(draw, (x0+10, y0-10, x0+140, y0+12), label, get_font(12, bold=True), "#FFF")
        draw_text_center(draw, (x0, y0+30, x1, y0+70), isi, get_font(20, bold=True), color)
        draw_text_center(draw, (x0, y0+75, x1, y0+100), tipe, get_font(14), "#4A5568")
    
    # Arrows between boxes
    draw_arrow(draw, (285, 378), (325, 378), fill="#805AD5", width=3)
    draw_arrow(draw, (565, 378), (605, 378), fill="#805AD5", width=3)
    
    # Bottom rules
    draw_rounded_rect(draw, (30, 460, 930, 585), "#FFFBEB", outline="#D69E2E", radius=12)
    draw_text_center(draw, (30, 463, 930, 490), "Aturan Penting!", get_font(18, bold=True), "#744210")
    
    rules = [
        ("let x = 23;", "PERTAMA kali buat variable", "PAKAI let", "#38A169"),
        ("x = 'Jonas';", "KEDUA kali dst (reassign)", "TIDAK pakai let!", "#E53E3E"),
        ("// let x = 'J';", "JANGAN buat ulang!", "ERROR!", "#C53030"),
    ]
    
    for i, (code, desc, rule, color) in enumerate(rules):
        y = 500 + i * 28
        draw_rounded_rect(draw, (50, y, 260, y+24), "#1A202C", radius=5)
        draw.text((60, y+3), code, fill="#68D391", font=get_font(13))
        draw.text((275, y+3), desc, fill="#4A5568", font=get_font(13))
        draw_rounded_rect(draw, (650, y, 910, y+24), "#FFF", outline=color, radius=5)
        draw_text_center(draw, (650, y, 910, y+24), rule, get_font(13, bold=True), color)
    
    img.save(os.path.join(OUTPUT_DIR, "05-dynamic-typing.jpg"), quality=90)
    print("Created: 05-dynamic-typing.jpg")


# ============================================================
# DIAGRAM 4: Code Commenting
# ============================================================
def create_code_commenting():
    W, H = 950, 520
    img = Image.new("RGB", (W, H), "#F5F0FF")
    draw = ImageDraw.Draw(img)
    title_font = get_font(24, bold=True)
    label_font = get_font(18)
    small_font = get_font(14)
    
    draw_text_center(draw, (0, 10, W, 45), "Code Commenting: Memberi Komentar pada Kode", title_font, "#553C9A")
    
    # Left: Single-line
    draw_rounded_rect(draw, (20, 55, 465, 340), "#FFF", outline="#4299E1", radius=15)
    draw_rounded_rect(draw, (25, 58, 460, 88), "#4299E1", radius=10)
    draw_text_center(draw, (25, 60, 460, 86), "Single-line Comment (//)", get_font(16, bold=True), "#FFF")
    
    draw_rounded_rect(draw, (40, 100, 445, 240), "#1A202C", radius=10)
    lines = [
        ("// Ini komentar, diabaikan JS", "#A0AEC0"),
        ("let age = 23; // Komentar di akhir baris", "#68D391"),
        ("// let x = 10;  <-- kode dinonaktifkan", "#F6AD55"),
        ("let name = 'Jonas';", "#68D391"),
        ("// console.log(age); <-- dimatikan", "#F6AD55"),
    ]
    for i, (line, color) in enumerate(lines):
        draw.text((55, 110 + i*25), line, fill=color, font=get_font(13))
    
    draw_rounded_rect(draw, (40, 250, 445, 330), "#EBF8FF", outline="#90CDF4", radius=8)
    draw.text((55, 258), "Cara pakai:", fill="#2B6CB0", font=get_font(14, bold=True))
    draw.text((55, 278), "- Tulis // di awal baris", fill="#2B6CB0", font=get_font(13))
    draw.text((55, 295), "- Shortcut: Ctrl+/ (VS Code)", fill="#2B6CB0", font=get_font(13))
    draw.text((55, 312), "- Cocok untuk komentar singkat", fill="#2B6CB0", font=get_font(13))
    
    # Right: Multi-line
    draw_rounded_rect(draw, (485, 55, 930, 340), "#FFF", outline="#38A169", radius=15)
    draw_rounded_rect(draw, (490, 58, 925, 88), "#38A169", radius=10)
    draw_text_center(draw, (490, 60, 925, 86), "Multi-line Comment (/* */)", get_font(16, bold=True), "#FFF")
    
    draw_rounded_rect(draw, (505, 100, 910, 240), "#1A202C", radius=10)
    lines2 = [
        ("/* Kode lama sebagai referensi:", "#A0AEC0"),
        ("   let js = 'amazing';", "#F6AD55"),
        ("   if (js === 'amazing') {", "#F6AD55"),
        ("     alert('JS is fun');", "#F6AD55"),
        ("   }", "#F6AD55"),
        ("*/", "#A0AEC0"),
        ("// Di atas semua jadi komentar!", "#68D391"),
    ]
    for i, (line, color) in enumerate(lines2):
        draw.text((520, 108 + i*19), line, fill=color, font=get_font(13))
    
    draw_rounded_rect(draw, (505, 250, 910, 330), "#F0FFF4", outline="#9AE6B4", radius=8)
    draw.text((520, 258), "Cara pakai:", fill="#276749", font=get_font(14, bold=True))
    draw.text((520, 278), "- Buka dengan /* tutup dengan */", fill="#276749", font=get_font(13))
    draw.text((520, 295), "- Bisa beberapa baris sekaligus", fill="#276749", font=get_font(13))
    draw.text((520, 312), "- Cocok untuk nonaktifkan kode banyak", fill="#276749", font=get_font(13))
    
    # Bottom: Use cases
    draw_rounded_rect(draw, (20, 360, 930, 505), "#FFFBEB", outline="#D69E2E", radius=15)
    draw_text_center(draw, (20, 363, 930, 390), "4 Kegunaan Comment", get_font(18, bold=True), "#744210")
    
    uses = [
        ("Menjelaskan kode", "// Menghitung total harga", "#38A169"),
        ("Membagi kode jadi bagian", "// === SECTION: Data ===", "#4299E1"),
        ("Nonaktifkan kode sementara", "// console.log('test');", "#D69E2E"),
        ("Simpan referensi kode lama", "/* kode lama di sini */", "#805AD5"),
    ]
    
    for i, (title, example, color) in enumerate(uses):
        x = 40 + (i % 2) * 460
        y = 400 + (i // 2) * 50
        draw_rounded_rect(draw, (x, y, x+440, y+42), "#FFF", outline=color, radius=8)
        draw.text((x+10, y+4), title, fill=color, font=get_font(14, bold=True))
        draw.text((x+10, y+22), example, fill="#4A5568", font=get_font(12))
    
    img.save(os.path.join(OUTPUT_DIR, "05-code-commenting.jpg"), quality=90)
    print("Created: 05-code-commenting.jpg")


# ============================================================
# DIAGRAM 5: Ringkasan Data Types
# ============================================================
def create_ringkasan():
    W, H = 950, 650
    img = Image.new("RGB", (W, H), "#F0F4F8")
    draw = ImageDraw.Draw(img)
    title_font = get_font(24, bold=True)
    label_font = get_font(18)
    small_font = get_font(13)
    
    draw_text_center(draw, (0, 10, W, 45), "Ringkasan: Data Types di JavaScript", title_font, "#2D3748")
    
    # typeof table
    draw_rounded_rect(draw, (20, 55, 680, 380), "#FFF", outline="#4299E1", radius=15)
    draw_text_center(draw, (20, 58, 680, 85), "Tabel typeof untuk Semua Tipe", label_font, "#2B6CB0")
    
    # Header
    draw_rounded_rect(draw, (35, 92, 665, 118), "#EBF8FF", radius=5)
    draw.text((45, 96), "Tipe Data", fill="#2B6CB0", font=get_font(14, bold=True))
    draw.text((200, 96), "Contoh Value", fill="#2B6CB0", font=get_font(14, bold=True))
    draw.text((420, 96), "typeof Hasil", fill="#2B6CB0", font=get_font(14, bold=True))
    draw.text((580, 96), "Catatan", fill="#2B6CB0", font=get_font(14, bold=True))
    
    data = [
        ("Number", "23", '"number"', "Normal", "#4299E1"),
        ("String", "'Jonas'", '"string"', "Normal", "#38A169"),
        ("Boolean", "true", '"boolean"', "Normal", "#E53E3E"),
        ("Undefined", "(kosong)", '"undefined"', "value=type", "#D69E2E"),
        ("Null", "null", '"object"', "BUG!", "#805AD5"),
        ("Symbol", "Symbol()", '"symbol"', "Normal", "#319795"),
        ("BigInt", "123n", '"bigint"', "Normal", "#C53030"),
    ]
    
    for i, (tipe, contoh, typeof_hasil, catatan, color) in enumerate(data):
        y = 125 + i * 35
        bg = "#F7FAFC" if i % 2 == 0 else "#FFF"
        draw_rounded_rect(draw, (35, y, 665, y+30), bg, radius=3)
        draw.text((45, y+4), tipe, fill=color, font=get_font(14, bold=True))
        draw.text((200, y+4), contoh, fill="#4A5568", font=get_font(13))
        draw.text((420, y+4), typeof_hasil, fill="#2D3748", font=get_font(13))
        note_color = "#E53E3E" if catatan == "BUG!" else "#718096"
        draw.text((580, y+4), catatan, fill=note_color, font=get_font(13, "BUG!" == catatan))
    
    # Bug callout
    draw_rounded_rect(draw, (35, 365, 665, 378), "#FED7D7", outline="#E53E3E", radius=5)
    draw_text_center(draw, (35, 367, 665, 377), "typeof null = 'object' itu BUG sejak awal JavaScript! Tidak diperbaiki karena alasan kompatibilitas.", get_font(11), "#C53030")
    
    # Right side: Key concepts
    draw_rounded_rect(draw, (700, 55, 930, 380), "#FFFBEB", outline="#D69E2E", radius=15)
    draw_text_center(draw, (700, 58, 930, 85), "Konsep Kunci", get_font(15, bold=True), "#744210")
    
    concepts = [
        "Value punya tipe,",
        "bukan variable!",
        "",
        "Dynamic typing =",
        "tipe bisa berubah",
        "",
        "String WAJIB kutip",
        "",
        "let hanya pertama",
        "kali buat variable",
        "",
        "Kode jalan dari",
        "ATAS ke BAWAH",
    ]
    for i, line in enumerate(concepts):
        draw.text((715, 90 + i*22), line, fill="#744210", font=get_font(13))
    
    # Bottom: Visual diagram of types
    draw_rounded_rect(draw, (20, 395, 930, 635), "#F0FFF4", outline="#38A169", radius=15)
    draw_text_center(draw, (20, 398, 930, 425), "Visual: 7 Tipe Data sebagai Kotak", label_font, "#276749")
    
    boxes = [
        ("Number", "23", "#4299E1", 40, 440),
        ("String", "'Jonas'", "#38A169", 210, 440),
        ("Boolean", "true", "#E53E3E", 380, 440),
        ("Undefined", "???", "#D69E2E", 550, 440),
        ("Null", "---", "#805AD5", 720, 440),
        ("Symbol", "Sym()", "#319795", 40, 545),
        ("BigInt", "999n", "#C53030", 210, 545),
    ]
    
    for name, value, color, x, y in boxes:
        draw_rounded_rect(draw, (x, y, x+150, y+80), color, radius=10)
        draw_text_center(draw, (x, y+5, x+150, y+28), name, get_font(14, bold=True), "#FFF")
        draw_rounded_rect(draw, (x+10, y+35, x+140, y+70), "#FFF", radius=6)
        draw_text_center(draw, (x+10, y+38, x+140, y+68), value, get_font(16, bold=True), color)
    
    # Important badge for top 3
    draw_rounded_rect(draw, (40, 545, 460, 625), "#FEFCBF", outline="#D69E2E", radius=10)
    draw_text_center(draw, (40, 550, 460, 575), "3 Tipe PALING PENTING:", get_font(15, bold=True), "#744210")
    draw_text_center(draw, (40, 578, 460, 618), "Number = Angka | String = Teks | Boolean = true/false", get_font(14), "#975A16")
    
    # typeof badge
    draw_rounded_rect(draw, (480, 545, 910, 625), "#EBF8FF", outline="#4299E1", radius=10)
    draw_text_center(draw, (480, 550, 910, 575), "Cek tipe data:", get_font(15, bold=True), "#2B6CB0")
    draw_text_center(draw, (480, 578, 910, 618), "typeof value  =>  mengembalikan tipe datanya", get_font(14), "#2B6CB0")
    
    img.save(os.path.join(OUTPUT_DIR, "05-ringkasan-data-types.jpg"), quality=90)
    print("Created: 05-ringkasan-data-types.jpg")


# ============================================================
# Run all
# ============================================================
if __name__ == "__main__":
    create_primitive_vs_object()
    create_tujuh_tipe_data()
    create_dynamic_typing()
    create_code_commenting()
    create_ringkasan()
    print("\nAll diagrams created successfully!")
