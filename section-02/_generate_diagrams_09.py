#!/usr/bin/env python3
"""Generate educational diagrams for Template Literals lesson.
   Extra care with padding/margin/border so nothing overlaps.
"""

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
    length = (dx ** 2 + dy ** 2) ** 0.5
    if length == 0:
        return
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    arrow_size = 12
    tip = end
    left = (tip[0] - arrow_size * ux + arrow_size * px * 0.5,
            tip[1] - arrow_size * uy + arrow_size * py * 0.5)
    right = (tip[0] - arrow_size * ux - arrow_size * px * 0.5,
             tip[1] - arrow_size * uy - arrow_size * py * 0.5)
    draw.polygon([tip, left, right], fill=fill)


def draw_text_center(draw, box, text, font, fill="black"):
    x0, y0, x1, y1 = box
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = (x0 + x1 - tw) // 2
    y = (y0 + y1 - th) // 2
    draw.text((x, y), text, fill=fill, font=font)


def text_w(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0]


# ============================================================
# DIAGRAM 1: String Concatenation (Cara Lama - Susah!)
# ============================================================
def create_concat_old():
    W, H = 940, 620
    img = Image.new("RGB", (W, H), "#FFF5F5")
    draw = ImageDraw.Draw(img)

    # Title bar
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#991B1B", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Cara Lama: String Concatenation (+)", get_font(24, bold=True), "#FFF")

    # Analogy
    ay = 80
    draw_rounded_rect(draw, (40, ay, W - 40, ay + 85), "#FEE2E2", outline="#E53E3E", radius=12, width=2)
    draw.text((65, ay + 12), "ANALOGI: Seperti menyambung kertas pakai selotip.", fill="#991B1B", font=get_font(15, bold=True))
    draw.text((65, ay + 38), "Teks + variabel + teks + variabel... terus disambung-sambung.", fill="#2D3748", font=get_font(13))
    draw.text((65, ay + 60), "Masalah: Lupa spasi? Kalimat jadi berantakan! Susah baca kodenya.", fill="#DC2626", font=get_font(13))

    # Variables
    vy = ay + 100
    draw_rounded_rect(draw, (40, vy, W - 40, vy + 60), "#FFF", outline="#9CA3AF", radius=10, width=1)
    draw.text((60, vy + 8), "Variabel yang dipakai:", fill="#4A5568", font=get_font(13, bold=True))
    draw.text((60, vy + 32), 'const firstName = "Jonas";   const job = "teacher";   const birthYear = 1991;   const year = 2037;',
              fill="#1E40AF", font=get_font(12))

    # Code example with visual breakdown
    cy = vy + 75
    draw_rounded_rect(draw, (40, cy, W - 40, cy + 200), "#FFF", outline="#991B1B", radius=12, width=2)
    draw_rounded_rect(draw, (50, cy + 8, 320, cy + 35), "#991B1B", radius=8)
    draw.text((65, cy + 12), "Kode (cara lama):", fill="#FFF", font=get_font(13, bold=True))

    code_lines = [
        ('"I\'m " + firstName + ", a "', "#1E40AF"),
        ('+ (year - birthYear) + " year old "', "#1E40AF"),
        ('+ job + "!"', "#1E40AF"),
    ]
    cly = cy + 45
    for code, color in code_lines:
        draw.text((70, cly), code, fill=color, font=get_font(13))
        cly += 25

    # Problems highlighted
    prob_y = cly + 15
    draw_rounded_rect(draw, (60, prob_y, W - 60, prob_y + 90), "#FEF2F2", outline="#E53E3E", radius=8, width=1)
    draw.text((80, prob_y + 8), "MASALAH:", fill="#DC2626", font=get_font(13, bold=True))
    problems = [
        "1. Harus pikirin spasi di mana:  \" \" susah dikelola",
        "2. Kutip tunggal/ganda bikin bingung:  \"I'm\"  butuh kutip ganda",
        "3. Banyak operator +, kode jadi panjang dan susah dibaca",
        "4. Harus pakai kurung () untuk perhitungan di tengah kalimat",
    ]
    py = prob_y + 28
    for p in problems:
        draw.text((80, py), p, fill="#7F1D1D", font=get_font(11))
        py += 16

    # Output
    out_y = cy + 210
    draw_rounded_rect(draw, (40, out_y, W - 40, out_y + 50), "#2D3748", radius=10)
    draw.text((65, out_y + 8), "Output:", fill="#F6E05E", font=get_font(12, bold=True))
    draw.text((65, out_y + 28), "I'm Jonas, a 46 year old teacher!", fill="#FFF", font=get_font(14, bold=True))

    img.save(os.path.join(OUTPUT_DIR, "09-concat-cara-lama.jpg"), quality=90)
    print("Created: 09-concat-cara-lama.jpg")


# ============================================================
# DIAGRAM 2: Template Literals (Cara Baru - Mudah!)
# ============================================================
def create_template_literals():
    W, H = 940, 680
    img = Image.new("RGB", (W, H), "#F0FFF4")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#276749", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Cara Baru: Template Literals (Backticks)",
                     get_font(24, bold=True), "#FFF")

    # Analogy
    ay = 80
    draw_rounded_rect(draw, (40, ay, W - 40, ay + 85), "#C6F6D5", outline="#38A169", radius=12, width=2)
    draw.text((65, ay + 12), "ANALOGI: Seperti FORMULIR isi titik-titik.", fill="#276749", font=get_font(15, bold=True))
    draw.text((65, ay + 38), "Nama: _____, Umur: _____. Tinggal isi kotak kosongnya!", fill="#2D3748", font=get_font(13))
    draw.text((65, ay + 60), "Kode jadi bersih, gampang dibaca, spasi otomatis benar.", fill="#38A169", font=get_font(13, bold=True))

    # Syntax explanation
    sy = ay + 100
    draw_rounded_rect(draw, (40, sy, W - 40, sy + 80), "#FFF", outline="#38A169", radius=12, width=2)

    # Backtick symbol
    draw_rounded_rect(draw, (60, sy + 12, 140, sy + 55), "#38A169", radius=8)
    draw_text_center(draw, (60, sy + 15, 140, sy + 52), "` `", get_font(20, bold=True), "#FFF")
    draw.text((155, sy + 15), "= Backtick (di keyboard: di atas tombol Tab)", fill="#276749", font=get_font(13, bold=True))
    draw.text((155, sy + 38), "Bukan kutip tunggal ' dan bukan kutip ganda \"", fill="#718096", font=get_font(12))

    # Placeholder syntax
    draw_rounded_rect(draw, (60, sy + 62, 200, sy + 90), "#D69E2E", radius=6)
    draw_text_center(draw, (60, sy + 65, 200, sy + 87), "${...}", get_font(14, bold=True), "#FFF")
    draw.text((215, sy + 67), "= Sisipkan variabel / ekspresi ke dalam string", fill="#92400E", font=get_font(12, bold=True))

    # Code comparison
    cy = sy + 100
    draw_rounded_rect(draw, (40, cy, W - 40, cy + 220), "#FFF", outline="#276749", radius=12, width=2)
    draw_rounded_rect(draw, (50, cy + 8, 350, cy + 38), "#276749", radius=8)
    draw.text((65, cy + 12), "Kode (cara baru - Template Literal):", fill="#FFF", font=get_font(13, bold=True))

    # The template literal code
    cly = cy + 50
    code_parts = [
        ("`I'm ", "#276749"),
        ("${firstName}", "#D69E2E"),
        (", a ", "#276749"),
        ("${year - birthYear}", "#D69E2E"),
        (" year old ", "#276749"),
        ("${job}", "#D69E2E"),
        ("!`", "#276749"),
    ]
    cx = 70
    for text, color in code_parts:
        draw.text((cx, cly), text, fill=color, font=get_font(15, bold=True))
        cx += text_w(draw, text, get_font(15, bold=True))

    # Explanation of parts
    ey = cly + 35
    draw.text((70, ey), "Teks biasa (hijau) = ditulis langsung dalam backtick", fill="#276749", font=get_font(12))
    draw.text((70, ey + 22), "Placeholder ${} (kuning) = variabel/ekspresi yang disisipkan", fill="#D69E2E", font=get_font(12, bold=True))
    draw.text((70, ey + 44), "Spasi otomatis! Tidak perlu pikirkan + \" \" lagi", fill="#38A169", font=get_font(12, bold=True))

    # Benefits
    by = ey + 75
    draw_rounded_rect(draw, (60, by, W - 60, by + 100), "#F0FFF4", outline="#38A169", radius=8, width=1)
    draw.text((80, by + 8), "KEUNGGULAN Template Literals:", fill="#276749", font=get_font(13, bold=True))
    benefits = [
        "1. Tidak perlu operator + untuk sambung string",
        "2. Spasi otomatis benar — ikuti tulisan di backtick",
        "3. Bisa sisipkan variabel LANGSUNG di tengah string",
        "4. Bisa tulis ekspresi: ${year - birthYear}",
        "5. Kode jauh lebih bersih dan mudah dibaca",
    ]
    bby = by + 28
    for b in benefits:
        draw.text((85, bby), b, fill="#2D3748", font=get_font(11))
        bby += 16

    # Output
    out_y = cy + 230
    draw_rounded_rect(draw, (40, out_y, W - 40, out_y + 50), "#2D3748", radius=10)
    draw.text((65, out_y + 8), "Output:", fill="#F6E05E", font=get_font(12, bold=True))
    draw.text((65, out_y + 28), "I'm Jonas, a 46 year old teacher!", fill="#FFF", font=get_font(14, bold=True))

    img.save(os.path.join(OUTPUT_DIR, "09-template-literals.jpg"), quality=90)
    print("Created: 09-template-literals.jpg")


# ============================================================
# DIAGRAM 3: Backtick Keyboard Position
# ============================================================
def create_backtick_guide():
    W, H = 940, 450
    img = Image.new("RGB", (W, H), "#F0F4F8")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#2D3748", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "3 Jenis Kutip di JavaScript", get_font(24, bold=True), "#FFF")

    # Three columns with generous spacing
    cols = [
        ("Kutip Tunggal", "'", "'Hello'", "String biasa", "#4299E1", "#EBF8FF"),
        ("Kutip Ganda", '"', '"Hello"', "String biasa", "#805AD5", "#FAF5FF"),
        ("Backtick", "`", "`Hello ${name}`", "Template Literal!", "#38A169", "#F0FFF4"),
    ]

    col_w = 270
    gap = 25
    start_x = (W - (3 * col_w + 2 * gap)) // 2
    start_y = 85

    for i, (name, symbol, example, desc, color, bg) in enumerate(cols):
        cx = start_x + i * (col_w + gap)
        cy = start_y

        # Card background
        draw_rounded_rect(draw, (cx, cy, cx + col_w, cy + 290), bg, outline=color, radius=15, width=3)

        # Symbol header (big symbol)
        draw_rounded_rect(draw, (cx + 15, cy + 15, cx + col_w - 15, cy + 75), color, radius=10)
        draw_text_center(draw, (cx + 15, cy + 18, cx + col_w - 15, cy + 72),
                         symbol, get_font(30, bold=True), "#FFF")

        # Name
        draw.text((cx + 18, cy + 90), name, fill=color, font=get_font(16, bold=True))

        # Example code
        draw_rounded_rect(draw, (cx + 15, cy + 120, cx + col_w - 15, cy + 155), "#FFF",
                          outline="#D1D5DB", radius=6, width=1)
        draw_text_center(draw, (cx + 15, cy + 125, cx + col_w - 15, cy + 150),
                         example, get_font(13, bold=True), "#2D3748")

        # Description
        draw.text((cx + 18, cy + 170), desc, fill="#4A5568", font=get_font(13))

        # Features
        if i < 2:
            features = [
                "- String biasa saja",
                "- Tidak bisa sisip",
                "  variabel langsung",
            ]
        else:
            features = [
                "- Bisa sisip ${variabel}",
                "- Bisa multiline",
                "- Bisa sisip ekspresi",
            ]
        fy = cy + 200
        for f in features:
            draw.text((cx + 18, fy), f, fill="#718096", font=get_font(12))
            fy += 20

        # Badge
        badge_y = cy + 262
        if i == 2:
            draw_rounded_rect(draw, (cx + 20, badge_y, cx + col_w - 20, badge_y + 22), "#38A169", radius=6)
            draw_text_center(draw, (cx + 20, badge_y + 2, cx + col_w - 20, badge_y + 20),
                             "TERBAIK!", get_font(11, bold=True), "#FFF")
        else:
            draw_rounded_rect(draw, (cx + 20, badge_y, cx + col_w - 20, badge_y + 22), "#9CA3AF", radius=6)
            draw_text_center(draw, (cx + 20, badge_y + 2, cx + col_w - 20, badge_y + 20),
                             "Standar", get_font(11, bold=True), "#FFF")

    # Bottom note
    ny = start_y + 305
    draw_rounded_rect(draw, (80, ny, W - 80, ny + 50), "#FEF3C7", outline="#D97706", radius=10, width=1)
    draw.text((105, ny + 8), "TIP: Posisi backtick ` di keyboard: di atas tombol Tab, sebelah kiri angka 1",
              fill="#92400E", font=get_font(13, bold=True))
    draw.text((105, ny + 30), "Banyak developer pakai backtick untuk SEMUA string agar konsisten!",
              fill="#718096", font=get_font(12))

    img.save(os.path.join(OUTPUT_DIR, "09-jenis-kutip.jpg"), quality=90)
    print("Created: 09-jenis-kutip.jpg")


# ============================================================
# DIAGRAM 4: Multiline Strings
# ============================================================
def create_multiline():
    W, H = 940, 520
    img = Image.new("RGB", (W, H), "#FAF5FF")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#805AD5", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Multiline Strings (String Banyak Baris)",
                     get_font(24, bold=True), "#FFF")

    # LEFT: Old way
    lx = 40
    ly = 80
    lw = 420
    draw_rounded_rect(draw, (lx, ly, lx + lw, ly + 320), "#FFF5F5", outline="#E53E3E", radius=12, width=2)
    draw_rounded_rect(draw, (lx + 10, ly + 10, lx + lw - 10, ly + 45), "#E53E3E", radius=8)
    draw_text_center(draw, (lx + 10, ly + 13, lx + lw - 10, ly + 43),
                     "Cara Lama (SUSAH)", get_font(14, bold=True), "#FFF")

    old_y = ly + 60
    draw.text((lx + 20, old_y), 'Pakai \\n (newline):', fill="#991B1B", font=get_font(12, bold=True))
    old_y += 25
    old_code = [
        '"String with \\n',
        'multiple \\n',
        'lines"',
    ]
    for line in old_code:
        draw_rounded_rect(draw, (lx + 20, old_y, lx + lw - 20, old_y + 25), "#FEE2E2", radius=4)
        draw.text((lx + 30, old_y + 3), line, fill="#991B1B", font=get_font(12))
        old_y += 32

    old_y += 15
    draw.text((lx + 20, old_y), "Masalah:", fill="#DC2626", font=get_font(12, bold=True))
    old_y += 22
    problems = [
        "- Harus pakai \\n di tiap baris baru",
        "- Susah dibaca, kode jadi berantakan",
        "- \\n = karakter khusus = baris baru",
    ]
    for p in problems:
        draw.text((lx + 25, old_y), p, fill="#7F1D1D", font=get_font(11))
        old_y += 18

    # RIGHT: New way
    rx = 490
    ry = 80
    rw = W - 40 - rx
    draw_rounded_rect(draw, (rx, ry, rx + rw, ry + 320), "#F0FFF4", outline="#38A169", radius=12, width=2)
    draw_rounded_rect(draw, (rx + 10, ry + 10, rx + rw - 10, ry + 45), "#38A169", radius=8)
    draw_text_center(draw, (rx + 10, ry + 13, rx + rw - 10, ry + 43),
                     "Template Literal (MUDAH!)", get_font(14, bold=True), "#FFF")

    new_y = ry + 60
    draw.text((rx + 20, new_y), "Langsung tekan Enter:", fill="#276749", font=get_font(12, bold=True))
    new_y += 25
    new_code = [
        "`String with",
        "multiple",
        "lines`",
    ]
    for line in new_code:
        draw_rounded_rect(draw, (rx + 20, new_y, rx + rw - 20, new_y + 25), "#C6F6D5", radius=4)
        draw.text((rx + 30, new_y + 3), line, fill="#276749", font=get_font(12))
        new_y += 32

    new_y += 15
    draw.text((rx + 20, new_y), "Keuntungan:", fill="#38A169", font=get_font(12, bold=True))
    new_y += 22
    benefits = [
        "+ Langsung tekan Enter untuk baris baru",
        "+ Kode rapi dan mudah dibaca",
        "+ Sangat berguna untuk HTML nanti!",
    ]
    for b in benefits:
        draw.text((rx + 25, new_y), b, fill="#276749", font=get_font(11))
        new_y += 18

    # Output at bottom
    out_y = 420
    draw_rounded_rect(draw, (40, out_y, W - 40, out_y + 80), "#2D3748", radius=12)
    draw.text((65, out_y + 10), "Output (sama untuk keduanya):", fill="#F6E05E", font=get_font(12, bold=True))
    draw.text((65, out_y + 32), "String with", fill="#FFF", font=get_font(14))
    draw.text((65, out_y + 52), "multiple", fill="#FFF", font=get_font(14))
    draw.text((65, out_y + 72), "lines", fill="#FFF", font=get_font(14))

    img.save(os.path.join(OUTPUT_DIR, "09-multiline-strings.jpg"), quality=90)
    print("Created: 09-multiline-strings.jpg")


# ============================================================
# DIAGRAM 5: Type Coercion Preview
# ============================================================
def create_type_coercion():
    W, H = 940, 350
    img = Image.new("RGB", (W, H), "#FFFFF0")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#D69E2E", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Preview: Type Coercion (Konversi Otomatis)",
                     get_font(22, bold=True), "#FFF")

    # Analogy
    ay = 80
    draw_rounded_rect(draw, (40, ay, W - 40, ay + 60), "#FEF3C7", outline="#D69E2E", radius=10, width=2)
    draw.text((65, ay + 10), "ANALOGI: JavaScript seperti penerjemah otomatis.", fill="#92400E", font=get_font(14, bold=True))
    draw.text((65, ay + 35), "Saat angka harus disambung dengan teks, JS otomatis ubah angka jadi teks!", fill="#2D3748", font=get_font(13))

    # Visual example
    vy = ay + 75
    draw_rounded_rect(draw, (40, vy, W - 40, vy + 180), "#FFF", outline="#D69E2E", radius=12, width=2)

    # The expression
    draw.text((65, vy + 15), "Ekspresi:", fill="#92400E", font=get_font(14, bold=True))
    draw.text((65, vy + 42), '"I\'m " + firstName + ", a " + (year - birthYear) + " year old"', fill="#1E40AF", font=get_font(13))

    # Step by step
    step_y = vy + 75
    steps = [
        ('(year - birthYear)', '46', 'angka (number)', "#4299E1"),
        ('+', '+', 'operator concatenation', "#38A169"),
        ('" year old"', 'string', 'dikirim ke concatenation', "#805AD5"),
        ('Hasil akhir', '"46 year old"', 'angka diubah jadi teks otomatis!', "#D69E2E"),
    ]
    sx = 65
    for expr, val, desc, color in steps:
        draw_rounded_rect(draw, (sx, step_y, sx + 195, step_y + 40), "#FEF3C7", outline=color, radius=6, width=1)
        draw.text((sx + 8, step_y + 4), expr, fill=color, font=get_font(11, bold=True))
        draw.text((sx + 8, step_y + 22), desc, fill="#718096", font=get_font(10))
        sx += 215

    # Bottom note
    ny = step_y + 55
    draw_rounded_rect(draw, (65, ny, W - 65, ny + 38), "#FEF3C7", outline="#D97706", radius=6, width=1)
    draw.text((85, ny + 10), "Konversi otomatis number -> string ini disebut TYPE COERCION. Dibahas detail nanti!",
              fill="#92400E", font=get_font(12, bold=True))

    img.save(os.path.join(OUTPUT_DIR, "09-type-coercion-preview.jpg"), quality=90)
    print("Created: 09-type-coercion-preview.jpg")


# ============================================================
# DIAGRAM 6: Ringkasan Template Literals
# ============================================================
def create_ringkasan():
    W, H = 940, 580
    img = Image.new("RGB", (W, H), "#F0F4F8")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#2D3748", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Ringkasan: Template Literals", get_font(24, bold=True), "#FFF")

    # Comparison cards
    # Old way
    ox, oy = 40, 85
    ow = 420
    draw_rounded_rect(draw, (ox, oy, ox + ow, oy + 230), "#FFF5F5", outline="#E53E3E", radius=12, width=2)
    draw_rounded_rect(draw, (ox + 10, oy + 10, ox + ow - 10, oy + 45), "#E53E3E", radius=8)
    draw_text_center(draw, (ox + 10, oy + 13, ox + ow - 10, oy + 43),
                     "Cara Lama: Concatenation (+)", get_font(14, bold=True), "#FFF")
    draw.text((ox + 20, oy + 60), '"I\'m " + name + ", " + age + " old"', fill="#991B1B", font=get_font(12))
    old_points = [
        "x  Banyak operator +",
        "x  Spasi harus dikelola manual",
        "x  Kutip tunggal/ganda bikin bingung",
        "x  Susah baca dan rawan error",
    ]
    py = oy + 90
    for p in old_points:
        draw.text((ox + 20, py), p, fill="#DC2626", font=get_font(12))
        py += 25

    # New way
    nx = 490
    nw = W - 40 - nx
    draw_rounded_rect(draw, (nx, oy, nx + nw, oy + 230), "#F0FFF4", outline="#38A169", radius=12, width=2)
    draw_rounded_rect(draw, (nx + 10, oy + 10, nx + nw - 10, oy + 45), "#38A169", radius=8)
    draw_text_center(draw, (nx + 10, oy + 13, nx + nw - 10, oy + 43),
                     "Cara Baru: Template Literals", get_font(14, bold=True), "#FFF")
    draw.text((nx + 20, oy + 60), '`I\'m ${name}, ${age} old`', fill="#276749", font=get_font(12, bold=True))
    new_points = [
        "+ Tanpa operator +",
        "+ Spasi otomatis benar",
        "+ Sisip variabel dengan ${...}",
        "+ Kode bersih, mudah dibaca",
    ]
    py = oy + 90
    for p in new_points:
        draw.text((nx + 20, py), p, fill="#38A169", font=get_font(12))
        py += 25

    # Feature cards
    fy = 330
    features = [
        ("${variable}", "Sisip variabel\ndi tengah string", "#4299E1"),
        ("${expression}", "Sisip hasil\nperhitungan", "#38A169"),
        ("Backtick ``", "Bisa dipakai\nuntuk semua string", "#805AD5"),
        ("Multiline", "Tekan Enter\nlangsung baris baru", "#D69E2E"),
        ("Type Coercion", "Number otomatis\njadi string", "#E53E3E"),
    ]

    fw = 160
    fgap = 15
    fsx = (W - (5 * fw + 4 * fgap)) // 2
    for i, (title, desc, color) in enumerate(features):
        fx = fsx + i * (fw + fgap)
        # Card
        draw_rounded_rect(draw, (fx, fy, fx + fw, fy + 130), "#FFF", outline=color, radius=10, width=2)
        # Header
        draw_rounded_rect(draw, (fx + 8, fy + 8, fx + fw - 8, fy + 38), color, radius=6)
        draw_text_center(draw, (fx + 8, fy + 10, fx + fw - 8, fy + 36),
                         title, get_font(11, bold=True), "#FFF")
        # Desc
        lines = desc.split('\n')
        dy = fy + 50
        for line in lines:
            draw.text((fx + 12, dy), line, fill="#4A5568", font=get_font(11))
            dy += 18

    # Bottom golden rule
    gry = H - 60
    draw_rounded_rect(draw, (80, gry, W - 80, gry + 45), "#2D3748", radius=12)
    draw_text_center(draw, (80, gry + 3, W - 80, gry + 22),
                     "ATURAN EMAS", get_font(13, bold=True), "#F6E05E")
    draw_text_center(draw, (80, gry + 22, W - 80, gry + 42),
                     "Selalu pakai Template Literals (backtick) untuk string yang butuh variabel di dalamnya!",
                     get_font(12, bold=True), "#FFF")

    img.save(os.path.join(OUTPUT_DIR, "09-ringkasan-template-literals.jpg"), quality=90)
    print("Created: 09-ringkasan-template-literals.jpg")


# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    create_concat_old()
    create_template_literals()
    create_backtick_guide()
    create_multiline()
    create_type_coercion()
    create_ringkasan()
    print("\nSemua diagram berhasil dibuat!")
