#!/usr/bin/env python3
"""Generate educational diagrams for Values and Variables lesson."""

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

def draw_multiline_center(draw, box, lines, font, fill="black", line_spacing=4):
    x0, y0, x1, y1 = box
    total_h = 0
    line_sizes = []
    for line in lines:
        bb = draw.textbbox((0, 0), line, font=font)
        lw, lh = bb[2] - bb[0], bb[3] - bb[1]
        line_sizes.append((lw, lh))
        total_h += lh + line_spacing
    total_h -= line_spacing
    cy = y0 + (y1 - y0 - total_h) // 2
    for i, line in enumerate(lines):
        lw, lh = line_sizes[i]
        cx = x0 + (x1 - x0 - lw) // 2
        draw.text((cx, cy), line, fill=fill, font=font)
        cy += lh + line_spacing


# ============================================================
# DIAGRAM 1: Apa Itu Value
# ============================================================
def create_apa_itu_value():
    W, H = 950, 520
    img = Image.new("RGB", (W, H), "#FFFBEB")
    draw = ImageDraw.Draw(img)
    title_font = get_font(26, bold=True)
    label_font = get_font(20)
    small_font = get_font(16)
    big_font = get_font(24, bold=True)
    code_font = get_font(18)
    
    draw_text_center(draw, (0, 10, W, 50), "Apa Itu Value (Nilai)?", title_font, "#744210")
    
    # Definition box
    draw_rounded_rect(draw, (30, 60, 920, 130), "#FEFCBF", outline="#D69E2E", radius=15)
    draw_text_center(draw, (30, 65, 920, 100), "Value = Unit informasi TERKECIL di JavaScript", big_font, "#744210")
    draw_text_center(draw, (30, 100, 920, 125), "Seperti 'bata' paling kecil yang membangun seluruh kode kamu", small_font, "#975A16")
    
    # Text value
    draw_rounded_rect(draw, (30, 150, 310, 300), "#FFF", outline="#4299E1", radius=15)
    draw_rounded_rect(draw, (40, 160, 300, 200), "#EBF8FF", outline="#90CDF4", radius=8)
    draw_text_center(draw, (40, 163, 300, 197), "TEKS (String)", small_font, "#2B6CB0")
    draw_rounded_rect(draw, (50, 210, 290, 290), "#1A202C", radius=10)
    draw.text((65, 220), "'Jonas'", fill="#68D391", font=get_font(30, bold=True))
    draw.text((65, 260), "console.log('Jonas')", fill="#A0AEC0", font=get_font(13))
    
    # Number value
    draw_rounded_rect(draw, (330, 150, 610, 300), "#FFF", outline="#38A169", radius=15)
    draw_rounded_rect(draw, (340, 160, 600, 200), "#F0FFF4", outline="#9AE6B4", radius=8)
    draw_text_center(draw, (340, 163, 600, 197), "ANGKA (Number)", small_font, "#276749")
    draw_rounded_rect(draw, (350, 210, 590, 290), "#1A202C", radius=10)
    draw.text((365, 220), "23", fill="#63B3ED", font=get_font(30, bold=True))
    draw.text((365, 260), "console.log(23)", fill="#A0AEC0", font=get_font(13))
    
    # Calculation result
    draw_rounded_rect(draw, (630, 150, 920, 300), "#FFF", outline="#E53E3E", radius=15)
    draw_rounded_rect(draw, (640, 160, 910, 200), "#FFF5F5", outline="#FEB2B2", radius=8)
    draw_text_center(draw, (640, 163, 910, 197), "HASIL HITUNG", small_font, "#C53030")
    draw_rounded_rect(draw, (650, 210, 900, 290), "#1A202C", radius=10)
    draw.text((665, 218), "40+8+23-10", fill="#F6AD55", font=get_font(16))
    draw.text((765, 248), "= 61", fill="#FC8181", font=get_font(26, bold=True))
    
    # Bottom: Building analogy
    draw_rounded_rect(draw, (30, 320, 920, 500), "#F0FFF4", outline="#38A169", radius=15)
    draw_text_center(draw, (30, 325, 920, 355), "Analogi: Value = Bata Pembangun Rumah", label_font, "#276749")
    
    # Brick wall representation
    bricks = [
        (50, 370, 200, 405, "'Jonas'", "#FED7D7"),
        (210, 370, 350, 405, "23", "#C6F6D5"),
        (360, 370, 510, 405, "61", "#BEE3F8"),
        (520, 370, 670, 405, "40", "#FEFCBF"),
        (680, 370, 830, 405, "true", "#E9D8FD"),
        (840, 370, 910, 405, "...", "#E2E8F0"),
        (50, 415, 200, 450, "'Hello'", "#FED7D7"),
        (210, 415, 350, 450, "3.14", "#C6F6D5"),
        (360, 415, 510, 450, "null", "#BEE3F8"),
        (520, 415, 670, 450, "100", "#FEFCBF"),
        (680, 415, 830, 450, "'JS'", "#E9D8FD"),
        (840, 415, 910, 450, "...", "#E2E8F0"),
    ]
    for x0, y0, x1, y1, label, color in bricks:
        draw_rounded_rect(draw, (x0, y0, x1, y1), color, outline="#4A5568", radius=5, width=1)
        draw_text_center(draw, (x0, y0, x1, y1), label, get_font(14), "#2D3748")
    
    draw.text((50, 460), "Semua kode JavaScript dibangun dari value-value (bata-bata) sederhana ini!", fill="#276749", font=small_font)
    
    img.save(os.path.join(OUTPUT_DIR, "04-apa-itu-value.jpg"), quality=90)
    print("Created: 04-apa-itu-value.jpg")


# ============================================================
# DIAGRAM 2: Variable Seperti Kotak
# ============================================================
def create_variable_kotak():
    W, H = 950, 580
    img = Image.new("RGB", (W, H), "#EBF8FF")
    draw = ImageDraw.Draw(img)
    title_font = get_font(26, bold=True)
    label_font = get_font(20)
    small_font = get_font(16)
    code_font = get_font(17)
    
    draw_text_center(draw, (0, 10, W, 50), "Variable = Kotak dengan Label", title_font, "#2B6CB0")
    
    # Code on left
    draw_rounded_rect(draw, (30, 65, 420, 200), "#FFF", outline="#4299E1", radius=15)
    draw_text_center(draw, (30, 70, 420, 100), "Kode JavaScript", label_font, "#2B6CB0")
    draw_rounded_rect(draw, (45, 108, 405, 190), "#1A202C", radius=10)
    draw.text((60, 115), "let", fill="#D69E2E", font=code_font)
    draw.text((95, 115), "firstName", fill="#63B3ED", font=code_font)
    draw.text((220, 115), "=", fill="#FFF", font=code_font)
    draw.text((240, 115), "'Jonas'", fill="#68D391", font=code_font)
    draw.text((310, 115), ";", fill="#FFF", font=code_font)
    
    draw.text((60, 148), "// Artinya:", fill="#A0AEC0", font=get_font(14))
    draw.text((60, 168), "// \"Buat kotak 'firstName', isi 'Jonas'\"", fill="#A0AEC0", font=get_font(14))
    
    # Arrow
    draw_arrow(draw, (420, 135), (460, 135), fill="#4299E1", width=4)
    draw.text((425, 115), "jadi", fill="#4299E1", font=get_font(13))
    
    # Box representation on right
    draw_rounded_rect(draw, (470, 65, 920, 200), "#FFF", outline="#38A169", radius=15)
    draw_text_center(draw, (470, 70, 920, 100), "Analogi Kotak Nyata", label_font, "#276749")
    
    # The box
    draw_rounded_rect(draw, (500, 110, 890, 185), "#C6F6D5", outline="#276749", radius=12, width=3)
    # Label on top
    draw_rounded_rect(draw, (510, 102, 700, 125), "#38A169", radius=8)
    draw_text_center(draw, (510, 102, 700, 125), "firstName", get_font(15, bold=True), "#FFF")
    # Value inside
    draw_text_center(draw, (500, 135, 890, 180), "'Jonas'", get_font(28, bold=True), "#276749")
    
    # Explanation breakdown
    draw_rounded_rect(draw, (30, 220, 920, 400), "#FFF", outline="#4299E1", radius=15)
    draw_text_center(draw, (30, 225, 920, 255), "Penjelasan Bagian Per Bagian", label_font, "#2B6CB0")
    
    parts = [
        ("let", "Kata kunci", "Perintah:\n\"BUAT kotak baru\"", "#D69E2E", 50, 270),
        ("firstName", "Nama variable", "Label pada kotak\n(agar bisa ditemukan)", "#63B3ED", 270, 270),
        ("=", "Operator", "Perintah:\n\"MASUKKAN ke dalam\"", "#E53E3E", 500, 270),
        ("'Jonas'", "Value (nilai)", "Isi yang disimpan\ndi dalam kotak", "#68D391", 700, 270),
    ]
    
    for code, name, desc, color, x, y in parts:
        draw_rounded_rect(draw, (x, y, x+190, y+115), "#FFF", outline=color, radius=10, width=2)
        draw_text_center(draw, (x, y+5, x+190, y+30), code, get_font(18, bold=True), color)
        draw_text_center(draw, (x, y+30, x+190, y+50), name, get_font(13), "#4A5568")
        draw.text((x+10, y+55), desc, fill="#718096", font=get_font(13))
    
    # Arrows between parts
    for x in [240, 490, 690]:
        draw_arrow(draw, (x+2, 325), (x+30, 325), fill="#4A5568", width=2)
    
    # Real world analogy at bottom
    draw_rounded_rect(draw, (30, 420, 920, 565), "#FFFBEB", outline="#D69E2E", radius=15)
    draw_text_center(draw, (30, 425, 920, 455), "Analogi Dunia Nyata", label_font, "#744210")
    
    # Left: real box
    draw_rounded_rect(draw, (50, 465, 250, 550), "#FED7AA", outline="#DD6B20", radius=12, width=2)
    draw_rounded_rect(draw, (60, 458, 180, 478), "#ED8936", radius=6)
    draw_text_center(draw, (60, 458, 180, 478), "LABEL", get_font(12, bold=True), "#FFF")
    draw_text_center(draw, (50, 485, 250, 545), "Kotak sepatu\n(label: \"Buku\")\nIsi: Buku Matematika", get_font(13), "#744210")
    
    # Right: variable
    draw_rounded_rect(draw, (280, 465, 480, 550), "#BEE3F8", outline="#3182CE", radius=12, width=2)
    draw_rounded_rect(draw, (290, 458, 420, 478), "#3182CE", radius=6)
    draw_text_center(draw, (290, 458, 420, 478), "firstName", get_font(12, bold=True), "#FFF")
    draw_text_center(draw, (280, 485, 480, 545), "Variable\n(label: firstName)\nIsi: 'Jonas'", get_font(13), "#2B6CB0")
    
    # Equals sign
    draw_text_center(draw, (480, 490, 550, 530), "=", get_font(36, bold=True), "#744210")
    
    # Benefit
    draw_rounded_rect(draw, (560, 465, 900, 550), "#F0FFF4", outline="#38A169", radius=12)
    draw.text((575, 475), "Keuntungan:", fill="#276749", font=get_font(15, bold=True))
    draw.text((575, 498), "Simpan sekali, pakai berkali-kali!", fill="#2D3748", font=get_font(14))
    draw.text((575, 518), "Ganti isi = ganti di semua tempat!", fill="#2D3748", font=get_font(14))
    
    img.save(os.path.join(OUTPUT_DIR, "04-variable-seperti-kotak.jpg"), quality=90)
    print("Created: 04-variable-seperti-kotak.jpg")


# ============================================================
# DIAGRAM 3: Keuntungan Variable
# ============================================================
def create_keuntungan_variable():
    W, H = 950, 520
    img = Image.new("RGB", (W, H), "#F0FFF4")
    draw = ImageDraw.Draw(img)
    title_font = get_font(24, bold=True)
    label_font = get_font(18)
    small_font = get_font(15)
    code_font = get_font(16)
    
    draw_text_center(draw, (0, 10, W, 45), "Keuntungan Besar Menggunakan Variable", title_font, "#276749")
    
    # Scenario: With variable
    draw_rounded_rect(draw, (20, 55, 465, 330), "#FFF", outline="#38A169", radius=15)
    draw_rounded_rect(draw, (25, 58, 460, 90), "#C6F6D5", radius=10)
    draw_text_center(draw, (25, 60, 460, 88), "PAKAI VARIABLE", label_font, "#276749")
    
    draw_rounded_rect(draw, (35, 100, 450, 310), "#1A202C", radius=10)
    lines = [
        ("let firstName = 'Matilda';", "#68D391"),
        ("", "#000"),
        ("console.log(firstName);", "#63B3ED"),
        ("// Output: Matilda", "#A0AEC0"),
        ("", "#000"),
        ("console.log(firstName);", "#63B3ED"),
        ("// Output: Matilda", "#A0AEC0"),
        ("", "#000"),
        ("console.log(firstName);", "#63B3ED"),
        ("// Output: Matilda", "#A0AEC0"),
    ]
    for i, (line, color) in enumerate(lines):
        if line:
            draw.text((50, 108 + i*20), line, fill=color, font=get_font(14))
    
    draw_rounded_rect(draw, (35, 270, 450, 305), "#C6F6D5", radius=8)
    draw.text((50, 278), "Ganti 'Matilda' cukup di BARIS 1 saja!", fill="#276749", font=get_font(14, bold=True))
    
    # Scenario: Without variable
    draw_rounded_rect(draw, (485, 55, 930, 330), "#FFF", outline="#E53E3E", radius=15)
    draw_rounded_rect(draw, (490, 58, 925, 90), "#FED7D7", radius=10)
    draw_text_center(draw, (490, 60, 925, 88), "TANPA VARIABLE", label_font, "#C53030")
    
    draw_rounded_rect(draw, (500, 100, 915, 310), "#1A202C", radius=10)
    lines2 = [
        ("console.log('Matilda');", "#FC8181"),
        ("// Output: Matilda", "#A0AEC0"),
        ("", "#000"),
        ("console.log('Matilda');", "#FC8181"),
        ("// Output: Matilda", "#A0AEC0"),
        ("", "#000"),
        ("console.log('Matilda');", "#FC8181"),
        ("// Output: Matilda", "#A0AEC0"),
    ]
    for i, (line, color) in enumerate(lines2):
        if line:
            draw.text((515, 108 + i*25), line, fill=color, font=get_font(14))
    
    draw_rounded_rect(draw, (500, 270, 915, 305), "#FED7D7", radius=8)
    draw.text((515, 278), "Harus ganti 'Matilda' di SEMUA baris!", fill="#C53030", font=get_font(14, bold=True))
    
    # VS divider
    draw_rounded_rect(draw, (440, 170, 475, 210), "#FEFCBF", outline="#D69E2E", radius=10)
    draw_text_center(draw, (440, 172, 475, 208), "VS", get_font(18, bold=True), "#744210")
    
    # Bottom: Before and After
    draw_rounded_rect(draw, (20, 350, 930, 505), "#FFFBEB", outline="#D69E2E", radius=15)
    draw_text_center(draw, (20, 355, 930, 385), "Demo: Ganti Value dari 'Jonas' ke 'Matilda'", label_font, "#744210")
    
    # Before
    draw_rounded_rect(draw, (40, 395, 460, 495), "#FFF", outline="#4299E1", radius=10)
    draw_text_center(draw, (40, 398, 460, 422), "SEBELUM", get_font(14, bold=True), "#2B6CB0")
    draw.text((55, 428), "let firstName = 'Jonas';", fill="#2D3748", font=code_font)
    draw.text((55, 455), "// console: Jonas, Jonas, Jonas", fill="#718096", font=small_font)
    
    # Arrow
    draw_arrow(draw, (465, 445), (500, 445), fill="#D69E2E", width=4)
    draw.text((462, 425), "GANTI!", fill="#D69E2E", font=get_font(14, bold=True))
    
    # After
    draw_rounded_rect(draw, (510, 395, 910, 495), "#FFF", outline="#38A169", radius=10)
    draw_text_center(draw, (510, 398, 910, 422), "SESUDAH (cuma ganti 1 tempat!)", get_font(14, bold=True), "#276749")
    draw.text((525, 428), "let firstName = 'Matilda';", fill="#276749", font=code_font)
    draw.text((525, 455), "// console: Matilda, Matilda, Matilda", fill="#718096", font=small_font)
    
    img.save(os.path.join(OUTPUT_DIR, "04-keuntungan-variable.jpg"), quality=90)
    print("Created: 04-keuntungan-variable.jpg")


# ============================================================
# DIAGRAM 4: camelCase
# ============================================================
def create_camelcase():
    W, H = 950, 500
    img = Image.new("RGB", (W, H), "#F5F0FF")
    draw = ImageDraw.Draw(img)
    title_font = get_font(24, bold=True)
    label_font = get_font(18)
    small_font = get_font(15)
    
    draw_text_center(draw, (0, 10, W, 45), "Penamaan Variable: camelCase", title_font, "#553C9A")
    
    # Camel illustration
    draw_rounded_rect(draw, (30, 55, 920, 200), "#FFF", outline="#805AD5", radius=15)
    draw_text_center(draw, (30, 58, 920, 85), "Kenapa Disebut 'camelCase'?", label_font, "#553C9A")
    
    # Word breakdown
    word_parts = [
        ("my", 80, "#63B3ED", "kecil"),
        ("First", 175, "#E53E3E", "BESAR"),
        ("Job", 310, "#E53E3E", "BESAR"),
    ]
    
    y_text = 110
    for word, x, color, size_label in word_parts:
        draw_rounded_rect(draw, (x, y_text, x+100, y_text+50), color, radius=8)
        draw_text_center(draw, (x, y_text, x+100, y_text+50), word, get_font(22, bold=True), "#FFF")
        draw_text_center(draw, (x, y_text+55, x+100, y_text+75), size_label, get_font(13), color)
    
    # Punuk illustration
    draw.text((80, 185), "Huruf besar di tengah kata = seperti punuk unta (camel)!", fill="#805AD5", font=small_font)
    
    # camelCase examples
    draw_rounded_rect(draw, (30, 210, 470, 370), "#FFF", outline="#38A169", radius=15)
    draw_rounded_rect(draw, (35, 213, 465, 243), "#C6F6D5", radius=8)
    draw_text_center(draw, (35, 215, 465, 242), "camelCase (Standar JavaScript)", get_font(15, bold=True), "#276749")
    
    camel_examples = [
        ("firstName", "nama depan"),
        ("myFirstJob", "pekerjaan pertamaku"),
        ("personAge", "umur orang"),
        ("isStudentActive", "apakah siswa aktif"),
    ]
    for i, (name, meaning) in enumerate(camel_examples):
        draw.text((50, 255 + i*27), name, fill="#276749", font=get_font(17))
        draw.text((250, 255 + i*27), f"= {meaning}", fill="#718096", font=get_font(14))
    
    # snake_case examples
    draw_rounded_rect(draw, (490, 210, 920, 370), "#FFF", outline="#4299E1", radius=15)
    draw_rounded_rect(draw, (495, 213, 915, 243), "#BEE3F8", radius=8)
    draw_text_center(draw, (495, 215, 915, 242), "snake_case (Populer di Python/Ruby)", get_font(15, bold=True), "#2B6CB0")
    
    snake_examples = [
        ("first_name", "nama depan"),
        ("my_first_job", "pekerjaan pertamaku"),
        ("person_age", "umur orang"),
        ("is_student_active", "apakah siswa aktif"),
    ]
    for i, (name, meaning) in enumerate(snake_examples):
        draw.text((510, 255 + i*27), name, fill="#2B6CB0", font=get_font(17))
        draw.text((720, 255 + i*27), f"= {meaning}", fill="#718096", font=get_font(14))
    
    # Comparison
    draw_rounded_rect(draw, (30, 380, 920, 485), "#FEFCBF", outline="#D69E2E", radius=15)
    draw_text_center(draw, (30, 383, 920, 410), "Mana yang Dipakai di JavaScript?", get_font(16, bold=True), "#744210")
    
    draw_rounded_rect(draw, (60, 420, 340, 475), "#C6F6D5", outline="#38A169", radius=10)
    draw_text_center(draw, (60, 425, 340, 450), "camelCase", get_font(18, bold=True), "#276749")
    draw_text_center(draw, (60, 450, 340, 472), "STANDAR di JavaScript!", get_font(13), "#38A169")
    
    draw_rounded_rect(draw, (380, 420, 600, 475), "#BEE3F8", outline="#4299E1", radius=10)
    draw_text_center(draw, (380, 425, 600, 450), "snake_case", get_font(18, bold=True), "#2B6CB0")
    draw_text_center(draw, (380, 450, 600, 472), "Boleh, tapi jarang", get_font(13), "#4299E1")
    
    draw_rounded_rect(draw, (640, 420, 890, 475), "#FED7D7", outline="#E53E3E", radius=10)
    draw_text_center(draw, (640, 425, 890, 450), "Pilih SATU, KONSISTEN!", get_font(18, bold=True), "#C53030")
    draw_text_center(draw, (640, 450, 890, 472), "Disarankan: camelCase", get_font(13), "#E53E3E")
    
    img.save(os.path.join(OUTPUT_DIR, "04-camelcase.jpg"), quality=90)
    print("Created: 04-camelcase.jpg")


# ============================================================
# DIAGRAM 5: Aturan Nama Variable
# ============================================================
def create_aturan_nama():
    W, H = 950, 620
    img = Image.new("RGB", (W, H), "#FFF5F5")
    draw = ImageDraw.Draw(img)
    title_font = get_font(24, bold=True)
    label_font = get_font(18)
    small_font = get_font(14)
    code_font = get_font(15)
    
    draw_text_center(draw, (0, 10, W, 45), "Aturan Wajib Penamaan Variable", title_font, "#C53030")
    
    # BOLEH section
    draw_rounded_rect(draw, (20, 55, 470, 310), "#F0FFF4", outline="#38A169", radius=15)
    draw_rounded_rect(draw, (25, 58, 465, 88), "#C6F6D5", radius=8)
    draw_text_center(draw, (25, 60, 465, 86), "BOLEH", get_font(20, bold=True), "#276749")
    
    boleh_items = [
        ("Huruf di awal", "firstName, age, x", "#276749"),
        ("Angka di TENGAH/AKHIR", "job1, year2024, a3b", "#276749"),
        ("Underscore (_)", "first_name, _count", "#276749"),
        ("Dollar sign ($)", "$name, $price, $$", "#276749"),
        ("camelCase", "myFirstJob, personAge", "#276749"),
        ("Campur (huruf+angka+_+$)", "user_2, item$1", "#276749"),
    ]
    for i, (rule, example, color) in enumerate(boleh_items):
        y = 100 + i * 34
        draw.text((40, y), "OK", fill="#38A169", font=get_font(14, bold=True))
        draw.text((70, y), rule, fill="#2D3748", font=get_font(14))
        draw_rounded_rect(draw, (250, y-2, 450, y+18), "#F0FFF4", outline="#9AE6B4", radius=5)
        draw.text((258, y), example, fill="#38A169", font=get_font(13))
    
    # DILARANG section
    draw_rounded_rect(draw, (480, 55, 930, 310), "#FFF5F5", outline="#E53E3E", radius=15)
    draw_rounded_rect(draw, (485, 58, 925, 88), "#FED7D7", radius=8)
    draw_text_center(draw, (485, 60, 925, 86), "DILARANG", get_font(20, bold=True), "#C53030")
    
    dilarang_items = [
        ("Angka di AWAL", "3years", "// ERROR!"),
        ("Spasi di nama", "first name", "// ERROR!"),
        ("Simbol lain (&, %, -)", "job&name", "// ERROR!"),
        ("Reserved: new", "new = 27", "// ERROR!"),
        ("Reserved: function", "function = 'x'", "// ERROR!"),
        ("Reserved: let, return", "let = 5", "// ERROR!"),
    ]
    for i, (rule, example, err) in enumerate(dilarang_items):
        y = 100 + i * 34
        draw.text((500, y), "NO", fill="#E53E3E", font=get_font(14, bold=True))
        draw.text((530, y), rule, fill="#2D3748", font=get_font(14))
        draw_rounded_rect(draw, (700, y-2, 920, y+18), "#FFF5F5", outline="#FEB2B2", radius=5)
        draw.text((708, y), f"{example} {err}", fill="#E53E3E", font=get_font(12))
    
    # HINDARI section
    draw_rounded_rect(draw, (20, 320, 930, 400), "#FFFBEB", outline="#D69E2E", radius=15)
    draw_rounded_rect(draw, (25, 323, 925, 353), "#FEFCBF", radius=8)
    draw_text_center(draw, (25, 325, 925, 352), "HINDARI (Boleh tapi Berbahaya)", get_font(18, bold=True), "#744210")
    
    draw.text((40, 362), "name", fill="#D69E2E", font=get_font(15, bold=True))
    draw.text((110, 362), "= Secara teknis BOLEH, tapi 'name' adalah reserved keyword di beberapa browser", fill="#975A16", font=get_font(13))
    draw.text((40, 383), "Huruf besar di awal", fill="#D69E2E", font=get_font(15, bold=True))
    draw.text((210, 383), "= Boleh, tapi dikhususkan untuk Object-Oriented Programming (nanti dipelajari)", fill="#975A16", font=get_font(13))
    
    # Syntax Error explanation
    draw_rounded_rect(draw, (20, 415, 930, 510), "#FFF", outline="#E53E3E", radius=15)
    draw_text_center(draw, (20, 418, 930, 448), "Kalau Aturan Dilanggar = Syntax Error!", label_font, "#C53030")
    
    draw_rounded_rect(draw, (40, 458, 450, 500), "#1A202C", radius=8)
    draw.text((55, 465), "let 3years = 3;", fill="#FC8181", font=code_font)
    
    draw_arrow(draw, (460, 480), (500, 480), fill="#E53E3E", width=3)
    
    draw_rounded_rect(draw, (510, 455, 910, 505), "#FED7D7", outline="#E53E3E", radius=10)
    draw.text((525, 462), "SyntaxError: Invalid or", fill="#C53030", font=get_font(14, bold=True))
    draw.text((525, 482), "unexpected token", fill="#C53030", font=get_font(14, bold=True))
    
    # Bottom tip
    draw_rounded_rect(draw, (20, 525, 930, 610), "#EBF8FF", outline="#4299E1", radius=15)
    draw_text_center(draw, (20, 530, 930, 555), "Tips Membaca Error", get_font(16, bold=True), "#2B6CB0")
    draw.text((40, 560), "1. Lihat JENIS error (SyntaxError, ReferenceError, dll)", fill="#2B6CB0", font=small_font)
    draw.text((40, 580), "2. Lihat NOMOR BARIS error (misal: line 13)", fill="#2B6CB0", font=small_font)
    draw.text((40, 600), "3. Lihat PESAN error (invalid token, unexpected, dll)", fill="#2B6CB0", font=small_font)
    
    img.save(os.path.join(OUTPUT_DIR, "04-aturan-nama-variable.jpg"), quality=90)
    print("Created: 04-aturan-nama-variable.jpg")


# ============================================================
# DIAGRAM 6: Nama Deskriptif
# ============================================================
def create_nama_deskriptif():
    W, H = 950, 480
    img = Image.new("RGB", (W, H), "#F0FFF4")
    draw = ImageDraw.Draw(img)
    title_font = get_font(24, bold=True)
    label_font = get_font(18)
    small_font = get_font(15)
    
    draw_text_center(draw, (0, 10, W, 45), "Nama Variable Harus DESKRIPTIF!", title_font, "#276749")
    
    # BAD examples
    draw_rounded_rect(draw, (20, 55, 470, 300), "#FFF5F5", outline="#E53E3E", radius=15)
    draw_rounded_rect(draw, (25, 58, 465, 90), "#FED7D7", radius=8)
    draw_text_center(draw, (25, 60, 465, 87), "BURUK - Tidak Jelas", get_font(18, bold=True), "#C53030")
    
    draw_rounded_rect(draw, (40, 100, 450, 160), "#1A202C", radius=10)
    draw.text((55, 108), "let job1 = 'Programmer';", fill="#FC8181", font=get_font(15))
    draw.text((55, 130), "let job2 = 'Teacher';", fill="#FC8181", font=get_font(15))
    
    draw_rounded_rect(draw, (40, 170, 450, 290), "#FFF5F5", outline="#FEB2B2", radius=10)
    draw.text((55, 178), "Masalah:", fill="#C53030", font=get_font(15, bold=True))
    draw.text((55, 200), "- job1 = Pekerjaan apa?", fill="#718096", font=get_font(14))
    draw.text((55, 220), "- job2 = Yang mana ini?", fill="#718096", font=get_font(14))
    draw.text((55, 248), "- Kalau ada job3, job4... bikin pusing!", fill="#718096", font=get_font(14))
    draw.text((55, 268), "- Orang lain bingung baca kodemu", fill="#718096", font=get_font(14))
    
    # GOOD examples
    draw_rounded_rect(draw, (480, 55, 930, 300), "#F0FFF4", outline="#38A169", radius=15)
    draw_rounded_rect(draw, (485, 58, 925, 90), "#C6F6D5", radius=8)
    draw_text_center(draw, (485, 60, 925, 87), "BAIK - Deskriptif!", get_font(18, bold=True), "#276749")
    
    draw_rounded_rect(draw, (500, 100, 910, 160), "#1A202C", radius=10)
    draw.text((515, 108), "let myFirstJob = 'Programmer';", fill="#68D391", font=get_font(15))
    draw.text((515, 130), "let myCurrentJob = 'Teacher';", fill="#68D391", font=get_font(15))
    
    draw_rounded_rect(draw, (500, 170, 910, 290), "#F0FFF4", outline="#9AE6B4", radius=10)
    draw.text((515, 178), "Keuntungan:", fill="#276749", font=get_font(15, bold=True))
    draw.text((515, 200), "+ myFirstJob = Langsung tahu!", fill="#276749", font=get_font(14))
    draw.text((515, 220), "+ myCurrentJob = Jelas maksudnya!", fill="#276749", font=get_font(14))
    draw.text((515, 248), "+ Kode mudah dipahami siapa saja", fill="#276749", font=get_font(14))
    draw.text((515, 268), "+ Mudah di-maintain di kemudian hari", fill="#276749", font=get_font(14))
    
    # Analogy at bottom
    draw_rounded_rect(draw, (20, 320, 930, 470), "#FFFBEB", outline="#D69E2E", radius=15)
    draw_text_center(draw, (20, 325, 930, 355), "Analogi: Label di Toples Rempah", label_font, "#744210")
    
    # Bad label
    draw_rounded_rect(draw, (50, 370, 250, 455), "#FED7D7", outline="#E53E3E", radius=12)
    draw_rounded_rect(draw, (60, 378, 240, 400), "#E53E3E", radius=5)
    draw_text_center(draw, (60, 378, 240, 398), "Rempah 1", get_font(13, bold=True), "#FFF")
    draw_text_center(draw, (50, 405, 250, 445), "Isinya apa ya?\nBingung! -_-", get_font(14), "#C53030")
    
    # Good label
    draw_rounded_rect(draw, (300, 370, 500, 455), "#C6F6D5", outline="#38A169", radius=12)
    draw_rounded_rect(draw, (310, 378, 490, 400), "#38A169", radius=5)
    draw_text_center(draw, (310, 378, 490, 398), "Bawang Putih", get_font(13, bold=True), "#FFF")
    draw_text_center(draw, (300, 405, 500, 445), "Isinya jelas!\nLangsung tahu! :D", get_font(14), "#276749")
    
    # Another good
    draw_rounded_rect(draw, (550, 370, 750, 455), "#C6F6D5", outline="#38A169", radius=12)
    draw_rounded_rect(draw, (560, 378, 740, 400), "#38A169", radius=5)
    draw_text_center(draw, (560, 378, 740, 398), "Ketumbar Bubuk", get_font(13, bold=True), "#FFF")
    draw_text_center(draw, (550, 405, 750, 445), "Jelas sekali!\nMantap! :D", get_font(14), "#276749")
    
    # Lesson
    draw_rounded_rect(draw, (770, 370, 910, 455), "#FEFCBF", outline="#D69E2E", radius=12)
    draw_text_center(draw, (770, 380, 910, 450), "Label =\nnama\nvariable", get_font(14, bold=True), "#744210")
    
    img.save(os.path.join(OUTPUT_DIR, "04-nama-deskriptif.jpg"), quality=90)
    print("Created: 04-nama-deskriptif.jpg")


# ============================================================
# DIAGRAM 7: Ringkasan Values dan Variables
# ============================================================
def create_ringkasan():
    W, H = 950, 620
    img = Image.new("RGB", (W, H), "#EBF8FF")
    draw = ImageDraw.Draw(img)
    title_font = get_font(24, bold=True)
    label_font = get_font(18)
    small_font = get_font(14)
    
    draw_text_center(draw, (0, 10, W, 45), "Ringkasan: Values & Variables", title_font, "#2B6CB0")
    
    # Central flow diagram
    draw_rounded_rect(draw, (30, 55, 920, 260), "#FFF", outline="#4299E1", radius=15)
    draw_text_center(draw, (30, 58, 920, 85), "Alur Kerja Variable", label_font, "#2B6CB0")
    
    # Step 1: Value
    steps = [
        ("1", "VALUE", "Data/isi\n('Jonas', 23)", "#38A169", 50),
        ("2", "STORE", "Simpan ke\nvariable", "#4299E1", 230),
        ("3", "NAME", "Kasih nama\ncamelCase", "#D69E2E", 410),
        ("4", "USE", "Pakai berkali-kali\n(console.log)", "#805AD5", 590),
        ("5", "CHANGE", "Ganti value\ndi 1 tempat", "#E53E3E", 770),
    ]
    
    for num, title, desc, color, x in steps:
        draw_rounded_rect(draw, (x, 95, x+160, 245), color, radius=12)
        draw.text((x+10, 100), f"Step {num}", fill="#FFF", font=get_font(12))
        draw_text_center(draw, (x, 118, x+160, 148), title, get_font(18, bold=True), "#FFF")
        draw.text((x+10, 155), desc, fill="#FFF", font=get_font(13))
    
    for i in range(len(steps)-1):
        x1 = steps[i][4] + 160
        x2 = steps[i+1][4]
        draw_arrow(draw, (x1+2, 170), (x2-2, 170), fill="#4A5568", width=3)
    
    # Summary table
    draw_rounded_rect(draw, (30, 275, 920, 500), "#FFF", outline="#38A169", radius=15)
    draw_text_center(draw, (30, 278, 920, 305), "Tabel Ringkasan Konsep", label_font, "#276749")
    
    concepts = [
        ("Value", "Unit data terkecil", "'Jonas', 23, true", "#38A169"),
        ("Variable", "Kotak penyimpanan value", "let name = 'Jonas'", "#4299E1"),
        ("let", "Kata kunci buat variable", "let age = 23;", "#D69E2E"),
        ("camelCase", "Standar penamaan JS", "firstName, myJob", "#805AD5"),
        ("console.log()", "Cetak ke console browser", "console.log(firstName)", "#E53E3E"),
        ("Syntax Error", "Error aturan penulisan", "let 3x = 5; // ERROR", "#C53030"),
    ]
    
    # Header
    draw_rounded_rect(draw, (45, 310, 905, 338), "#F0FFF4", radius=5)
    draw.text((55, 314), "Konsep", fill="#276749", font=get_font(14, bold=True))
    draw.text((250, 314), "Penjelasan", fill="#276749", font=get_font(14, bold=True))
    draw.text((580, 314), "Contoh", fill="#276749", font=get_font(14, bold=True))
    
    for i, (konsep, jelasan, contoh, color) in enumerate(concepts):
        y = 345 + i * 25
        bg_color = "#F7FAFC" if i % 2 == 0 else "#FFF"
        draw_rounded_rect(draw, (45, y-2, 905, y+22), bg_color, radius=3)
        draw.text((55, y), konsep, fill=color, font=get_font(14, bold=True))
        draw.text((250, y), jelasan, fill="#2D3748", font=get_font(13))
        draw.text((580, y), contoh, fill="#4A5568", font=get_font(13))
    
    # Key takeaway
    draw_rounded_rect(draw, (30, 515, 920, 605), "#FFFBEB", outline="#D69E2E", radius=15)
    draw_text_center(draw, (30, 520, 920, 548), "Pesan Penting!", get_font(18, bold=True), "#744210")
    
    draw.text((55, 555), "1. Value = data (bata terkecil). Variable = kotak penyimpanan.", fill="#975A16", font=get_font(14))
    draw.text((55, 575), "2. Pakai let untuk bikin variable. Gunakan camelCase untuk nama.", fill="#975A16", font=get_font(14))
    draw.text((55, 595), "3. Nama variable harus DESKRIPTIF supaya kode mudah dipahami!", fill="#975A16", font=get_font(14))
    
    img.save(os.path.join(OUTPUT_DIR, "04-ringkasan-values-variables.jpg"), quality=90)
    print("Created: 04-ringkasan-values-variables.jpg")


# ============================================================
# Run all
# ============================================================
if __name__ == "__main__":
    create_apa_itu_value()
    create_variable_kotak()
    create_keuntungan_variable()
    create_camelcase()
    create_aturan_nama()
    create_nama_deskriptif()
    create_ringkasan()
    print("\nAll diagrams created successfully!")
