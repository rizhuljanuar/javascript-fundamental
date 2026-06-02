#!/usr/bin/env python3
"""Generate educational diagrams for Operator Precedence lesson.
   Extra care with padding/margin so text and icons never overlap.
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
# DIAGRAM 1: Tabel Precedence (Simplified)
# ============================================================
def create_precedence_table():
    W, H = 960, 720
    img = Image.new("RGB", (W, H), "#F0F4F8")
    draw = ImageDraw.Draw(img)

    # Title bar
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#2D3748", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Tabel Operator Precedence (Urutan Eksekusi)",
                     get_font(24, bold=True), "#FFF")

    # Analogy box
    draw_rounded_rect(draw, (40, 80, W - 40, 165), "#EBF8FF", outline="#4299E1", radius=12, width=2)
    draw.text((65, 92), "ANALOGI: Seperti ANTRIAN di kantor. Siapa nomor", fill="#2B6CB0", font=get_font(15, bold=True))
    draw.text((65, 115), "urutannya kecil (precedence tinggi), dilayani duluan!", fill="#2B6CB0", font=get_font(15, bold=True))
    draw.text((65, 142), "Kamu tidak perlu hafal angkanya, cukup pahami URUTANNYA.", fill="#718096", font=get_font(13))

    # Table
    table_x = 50
    table_y = 180
    table_w = W - 100
    row_h = 38

    # Table header
    draw_rounded_rect(draw, (table_x, table_y, table_x + table_w, table_y + 40), "#4A5568", radius=10)
    headers = [
        ("Precedence", 80),
        ("Operator", 240),
        ("Contoh", 430),
        ("Arah Eksekusi", 660),
    ]
    for name, x in headers:
        draw.text((table_x + x, table_y + 10), name, fill="#FFF", font=get_font(14, bold=True))

    # Table rows with generous spacing
    rows = [
        ("21 (Tertinggi)", "Grouping ( )", "( a + b ) * c", "—", "#E53E3E", "#FFF5F5"),
        ("17", "Increment / Decrement  ++  --", "x++  x--", "—", "#805AD5", "#FAF5FF"),
        ("16", "typeof", "typeof x", "Kanan ke Kiri", "#319795", "#F0FDFA"),
        ("15", "Perkalian / Bagi / Sisa  *  /  %", "46 * 2", "Kiri ke Kanan", "#4299E1", "#EBF8FF"),
        ("15", "Pangkat  **", "2 ** 3", "Kanan ke Kiri", "#4299E1", "#EBF8FF"),
        ("14", "Tambah / Kurang  +  -", "10 + 5 - 3", "Kiri ke Kanan", "#38A169", "#F0FFF4"),
        ("14", "String concat  +", '"a" + "b"', "Kiri ke Kanan", "#38A169", "#F0FFF4"),
        ("12", "Perbandingan  >  <  >=  <=", "46 > 19", "Kiri ke Kanan", "#D69E2E", "#FFFFF0"),
        ("10", "Persamaan  ==  ===", "x === 10", "Kiri ke Kanan", "#E53E3E", "#FFF5F5"),
        ("3  (Terendah)", "Assignment  =  +=  *= ...", "x = 10", "Kanan ke Kiri", "#991B1B", "#FFF5F5"),
    ]

    for i, (prec, op, ex, direction, color, bg) in enumerate(rows):
        ry = table_y + 48 + i * (row_h + 6)

        # Row background
        draw_rounded_rect(draw, (table_x, ry, table_x + table_w, ry + row_h), bg, outline="#E2E8F0", radius=8, width=1)

        # Precedence badge
        badge_w = 120
        draw_rounded_rect(draw, (table_x + 10, ry + 6, table_x + badge_w, ry + row_h - 6), color, radius=6)
        draw_text_center(draw, (table_x + 10, ry + 8, table_x + badge_w, ry + row_h - 8),
                         prec, get_font(11, bold=True), "#FFF")

        # Operator name
        draw.text((table_x + badge_w + 18, ry + 10), op, fill="#2D3748", font=get_font(12))

        # Example
        draw.text((table_x + 430 + 18, ry + 10), ex, fill="#4A5568", font=get_font(12, bold=True))

        # Direction
        dir_color = "#38A169" if "Kiri" in direction else "#E53E3E" if "Kanan" in direction else "#9CA3AF"
        draw.text((table_x + 660 + 18, ry + 10), direction, fill=dir_color, font=get_font(12, bold=True))

    # Legend
    ly = table_y + 48 + len(rows) * (row_h + 6) + 15
    draw_rounded_rect(draw, (50, ly, W - 50, ly + 60), "#FFF", outline="#4A5568", radius=10, width=1)

    # Left arrow icon + label
    draw.text((75, ly + 10), "Kiri ke Kanan", fill="#38A169", font=get_font(13, bold=True))
    draw.text((75, ly + 32), "= Dikerjakan dari kiri, geser ke kanan (seperti baca buku)", fill="#718096", font=get_font(11))

    draw.text((520, ly + 10), "Kanan ke Kiri", fill="#E53E3E", font=get_font(13, bold=True))
    draw.text((520, ly + 32), "= Dikerjakan dari kanan, geser ke kiri (seperti menulis)", fill="#718096", font=get_font(11))

    img.save(os.path.join(OUTPUT_DIR, "08-precedence-table.jpg"), quality=90)
    print("Created: 08-precedence-table.jpg")


# ============================================================
# DIAGRAM 2: Left-to-Right vs Right-to-Left
# ============================================================
def create_direction_diagram():
    W, H = 940, 600
    img = Image.new("RGB", (W, H), "#FFF")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#2D3748", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Arah Eksekusi: Kiri ke Kanan vs Kanan ke Kiri",
                     get_font(22, bold=True), "#FFF")

    # LEFT-TO-RIGHT section
    ltr_y = 85
    draw_rounded_rect(draw, (40, ltr_y, W - 40, ltr_y + 40), "#38A169", radius=10)
    draw.text((70, ltr_y + 9), "KIRI ke KANAN (seperti baca buku)", fill="#FFF", font=get_font(16, bold=True))

    # Example: 25 - 10 - 5
    ex_y = ltr_y + 55
    draw_rounded_rect(draw, (40, ex_y, W - 40, ex_y + 210), "#F0FFF4", outline="#38A169", radius=12, width=2)

    draw.text((70, ex_y + 12), "Contoh:  25 - 10 - 5", fill="#276749", font=get_font(18, bold=True))

    # Step 1
    s1_y = ex_y + 50
    draw_rounded_rect(draw, (70, s1_y, 240, s1_y + 45), "#C6F6D5", outline="#38A169", radius=8)
    draw.text((85, s1_y + 5), "Langkah 1:", fill="#276749", font=get_font(11))
    draw.text((85, s1_y + 22), "25 - 10 = 15", fill="#2D3748", font=get_font(14, bold=True))

    draw_arrow(draw, (155, s1_y + 48), (155, s1_y + 75), fill="#38A169", width=3)

    # Step 2
    s2_y = s1_y + 80
    draw_rounded_rect(draw, (70, s2_y, 240, s2_y + 45), "#C6F6D5", outline="#38A169", radius=8)
    draw.text((85, s2_y + 5), "Langkah 2:", fill="#276749", font=get_font(11))
    draw.text((85, s2_y + 22), "15 - 5 = 10", fill="#2D3748", font=get_font(14, bold=True))

    # Visual chain
    chain_y = ex_y + 50
    # Number boxes
    nums = ["25", "", "10", "", "5"]
    ops = ["", "-", "", "-", ""]
    cx = 320
    for i, n in enumerate(nums):
        if n:
            draw_rounded_rect(draw, (cx, chain_y + 20, cx + 55, chain_y + 55), "#38A169", radius=8)
            draw_text_center(draw, (cx, chain_y + 22, cx + 55, chain_y + 53), n, get_font(16, bold=True), "#FFF")
            cx += 65
        else:
            draw.text((cx, chain_y + 25), ops[i - 1] if i > 0 else "-", fill="#276749", font=get_font(20, bold=True))
            cx += 35

    # Result badge
    draw_rounded_rect(draw, (320, chain_y + 70, 520, chain_y + 120), "#276749", radius=10)
    draw_text_center(draw, (320, chain_y + 73, 520, chain_y + 117),
                     "Hasil: 10", get_font(18, bold=True), "#FFF")

    # Note
    draw.text((320, chain_y + 135), "Operator matematika (+, -, *, /)", fill="#718096", font=get_font(12))
    draw.text((320, chain_y + 155), "dikerjakan dari KIRI ke KANAN", fill="#38A169", font=get_font(12, bold=True))

    # RIGHT-TO-LEFT section
    rtl_y = 345
    draw_rounded_rect(draw, (40, rtl_y, W - 40, rtl_y + 40), "#E53E3E", radius=10)
    draw.text((70, rtl_y + 9), "KANAN ke KIRI (seperti menulis dari kanan)", fill="#FFF", font=get_font(16, bold=True))

    # Example: x = y = 10
    ex2_y = rtl_y + 55
    draw_rounded_rect(draw, (40, ex2_y, W - 40, ex2_y + 180), "#FFF5F5", outline="#E53E3E", radius=12, width=2)

    draw.text((70, ex2_y + 12), "Contoh:  x = y = 10", fill="#991B1B", font=get_font(18, bold=True))

    # Steps
    steps = [
        ("Langkah 1:", "y = 10  (kanan duluan)", "#991B1B"),
        ("Langkah 2:", "x = y   (geser ke kiri)", "#991B1B"),
        ("Hasil:", "x dan y keduanya = 10", "#276749"),
    ]
    sy = ex2_y + 50
    for label, desc, color in steps:
        draw_rounded_rect(draw, (70, sy, 400, sy + 35), "#FEE2E2", outline=color, radius=8, width=1)
        draw.text((85, sy + 8), label, fill=color, font=get_font(12, bold=True))
        draw.text((190, sy + 8), desc, fill="#2D3748", font=get_font(13))
        sy += 42

    # Visual
    draw_rounded_rect(draw, (450, ex2_y + 50, 750, ex2_y + 130), "#2D3748", radius=10)
    draw_text_center(draw, (450, ex2_y + 55, 750, ex2_y + 80),
                     "x  =  y  =  10", get_font(16, bold=True), "#F6E05E")
    # Arrow right to left
    draw.text((540, ex2_y + 85), "<----- <-- <--", fill="#FC8181", font=get_font(14, bold=True))
    draw.text((540, ex2_y + 105), "Kanan ke Kiri!", fill="#FCA5A5", font=get_font(12, bold=True))

    img.save(os.path.join(OUTPUT_DIR, "08-arah-eksekusi.jpg"), quality=90)
    print("Created: 08-arah-eksekusi.jpg")


# ============================================================
# DIAGRAM 3: Grouping / Parentheses ()
# ============================================================
def create_grouping_diagram():
    W, H = 940, 580
    img = Image.new("RGB", (W, H), "#F0F4F8")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#4299E1", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Grouping ( ) — Yang Paling Duluan!",
                     get_font(24, bold=True), "#FFF")

    # Analogy
    draw_rounded_rect(draw, (40, 80, W - 40, 155), "#BEE3F8", outline="#4299E1", radius=12, width=2)
    draw.text((65, 92), "ANALOGI: Kurung ( ) itu seperti TIKET EXPRESS.", fill="#2B6CB0", font=get_font(15, bold=True))
    draw.text((65, 118), "Punya tiket express = dilayani duluan, tanpa antre!", fill="#2D3748", font=get_font(14))
    draw.text((65, 140), "Precedence tertinggi: 21. Semua di dalam ( ) dikerjakan duluan.", fill="#718096", font=get_font(12))

    # WRONG example (no parentheses)
    wrong_y = 170
    draw_rounded_rect(draw, (40, wrong_y, W - 40, wrong_y + 170), "#FFF5F5", outline="#E53E3E", radius=12, width=2)
    draw_rounded_rect(draw, (50, wrong_y + 8, 310, wrong_y + 38), "#E53E3E", radius=8)
    draw.text((65, wrong_y + 12), "TANPA kurung (SALAH)", fill="#FFF", font=get_font(14, bold=True))

    draw.text((65, wrong_y + 50), "averageAge = ageJonas + ageSarah / 2", fill="#991B1B", font=get_font(14, bold=True))

    draw.text((65, wrong_y + 80), "JavaScript baca:", fill="#718096", font=get_font(12))
    draw.text((65, wrong_y + 100), "1. ageSarah / 2  =  19 / 2  =  9.5", fill="#2D3748", font=get_font(13))
    draw.text((65, wrong_y + 122), "2. ageJonas + 9.5  =  46 + 9.5  =  55.5", fill="#2D3748", font=get_font(13))

    draw_rounded_rect(draw, (560, wrong_y + 90, 870, wrong_y + 130), "#FEE2E2", outline="#E53E3E", radius=8)
    draw_text_center(draw, (560, wrong_y + 95, 870, wrong_y + 126),
                     "55.5?? Tidak masuk akal!", get_font(14, bold=True), "#991B1B")

    # CORRECT example (with parentheses)
    right_y = 355
    draw_rounded_rect(draw, (40, right_y, W - 40, right_y + 200), "#F0FFF4", outline="#38A169", radius=12, width=2)
    draw_rounded_rect(draw, (50, right_y + 8, 350, right_y + 38), "#38A169", radius=8)
    draw.text((65, right_y + 12), "PAKAI kurung (BENAR)", fill="#FFF", font=get_font(14, bold=True))

    draw.text((65, right_y + 55), "averageAge = ( ageJonas + ageSarah ) / 2", fill="#276749", font=get_font(14, bold=True))

    draw.text((65, right_y + 85), "JavaScript baca:", fill="#718096", font=get_font(12))

    # Step 1 with highlight
    draw_rounded_rect(draw, (65, right_y + 105, 480, right_y + 132), "#C6F6D5", outline="#38A169", radius=6, width=1)
    draw.text((80, right_y + 110), "1. ( ageJonas + ageSarah )  =  ( 46 + 19 )  =  65", fill="#2D3748", font=get_font(13))

    # Step 2
    draw_rounded_rect(draw, (65, right_y + 140, 480, right_y + 167), "#C6F6D5", outline="#38A169", radius=6, width=1)
    draw.text((80, right_y + 145), "2. 65 / 2  =  32.5", fill="#2D3748", font=get_font(13))

    # Result badge
    draw_rounded_rect(draw, (560, right_y + 100, 870, right_y + 155), "#276749", radius=12)
    draw_text_center(draw, (560, right_y + 105, 870, right_y + 130),
                     "Hasil: 32.5", get_font(20, bold=True), "#FFF")
    draw_text_center(draw, (560, right_y + 132, 870, right_y + 152),
                     "Rata-rata yang benar!", get_font(13), "#C6F6D5")

    img.save(os.path.join(OUTPUT_DIR, "08-grouping-parentheses.jpg"), quality=90)
    print("Created: 08-grouping-parentheses.jpg")


# ============================================================
# DIAGRAM 4: Perbandingan tanpa Variabel Perantara
# ============================================================
def create_comparison_flow():
    W, H = 940, 500
    img = Image.new("RGB", (W, H), "#FFFFF0")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#92400E", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Precedence dalam Aksi: Perbandingan Langsung",
                     get_font(22, bold=True), "#FFF")

    # Code line
    draw_rounded_rect(draw, (40, 80, W - 40, 115), "#FEF3C7", outline="#D69E2E", radius=8, width=1)
    draw.text((60, 87), "console.log( now - 1991  >  now - 2018 );", fill="#92400E", font=get_font(15, bold=True))

    # Step-by-step flow with generous spacing
    steps_y = 130

    # Step 1: subtraction first (higher precedence)
    draw_rounded_rect(draw, (40, steps_y, W - 40, steps_y + 80), "#FFF", outline="#38A169", radius=12, width=2)
    draw_rounded_rect(draw, (55, steps_y + 8, 230, steps_y + 38), "#38A169", radius=8)
    draw.text((70, steps_y + 12), "LANGKAH 1", fill="#FFF", font=get_font(13, bold=True))
    draw.text((250, steps_y + 12), "Kurang (-) precedence 14, duluan!", fill="#38A169", font=get_font(13, bold=True))

    draw.text((70, steps_y + 50), "now - 1991 = 2037 - 1991 = 46", fill="#2D3748", font=get_font(13))
    draw.text((70, steps_y + 68), "now - 2018 = 2037 - 2018 = 19", fill="#2D3748", font=get_font(13))

    draw_arrow(draw, (W // 2, steps_y + 82), (W // 2, steps_y + 100), fill="#4A5568", width=3)

    # Step 2: comparison
    s2_y = steps_y + 105
    draw_rounded_rect(draw, (40, s2_y, W - 40, s2_y + 80), "#FFF", outline="#D69E2E", radius=12, width=2)
    draw_rounded_rect(draw, (55, s2_y + 8, 230, s2_y + 38), "#D69E2E", radius=8)
    draw.text((70, s2_y + 12), "LANGKAH 2", fill="#FFF", font=get_font(13, bold=True))
    draw.text((250, s2_y + 12), "Perbandingan (>) precedence 12, belakangan", fill="#D69E2E", font=get_font(13, bold=True))

    draw.text((70, s2_y + 50), "46 > 19  =  true", fill="#2D3748", font=get_font(14, bold=True))
    draw.text((70, s2_y + 68), "Sekarang punya dua angka, baru bisa dibandingkan!", fill="#718096", font=get_font(12))

    draw_arrow(draw, (W // 2, s2_y + 82), (W // 2, s2_y + 100), fill="#4A5568", width=3)

    # Step 3: result
    s3_y = s2_y + 105
    draw_rounded_rect(draw, (40, s3_y, W - 40, s3_y + 60), "#2D3748", radius=12)
    draw_text_center(draw, (40, s3_y + 5, W - 40, s3_y + 30),
                     "Hasil: true", get_font(22, bold=True), "#F6E05E")
    draw_text_center(draw, (40, s3_y + 33, W - 40, s3_y + 55),
                     "Matematika dulu (precedence 14), baru perbandingan (precedence 12)",
                     get_font(13), "#E2E8F0")

    # Side note
    draw_rounded_rect(draw, (40, H - 60, W - 40, H - 15), "#FEF3C7", outline="#D97706", radius=8, width=1)
    draw.text((60, H - 52), "Kesimpulan: Operator precedence lebih tinggi = dikerjakan lebih dulu!", fill="#92400E", font=get_font(12, bold=True))

    img.save(os.path.join(OUTPUT_DIR, "08-comparison-flow.jpg"), quality=90)
    print("Created: 08-comparison-flow.jpg")


# ============================================================
# DIAGRAM 5: Chained Assignment (x = y = 10)
# ============================================================
def create_chained_assignment():
    W, H = 940, 620
    img = Image.new("RGB", (W, H), "#FAF5FF")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#805AD5", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Chained Assignment: x = y = 10",
                     get_font(24, bold=True), "#FFF")

    # Code
    draw_rounded_rect(draw, (40, 80, W - 40, 130), "#FFF", outline="#805AD5", radius=10, width=2)
    draw.text((65, 88), "let x, y;", fill="#4A5568", font=get_font(14))
    draw.text((65, 110), "x = y = 25 - 10 - 5;", fill="#6B21A8", font=get_font(14, bold=True))

    # Step-by-step breakdown with generous spacing
    # Step 1: Subtraction (precedence 14, left to right)
    s1_y = 145
    draw_rounded_rect(draw, (40, s1_y, W - 40, s1_y + 100), "#FFF", outline="#38A169", radius=12, width=2)
    draw_rounded_rect(draw, (55, s1_y + 8, 310, s1_y + 38), "#38A169", radius=8)
    draw.text((70, s1_y + 12), "LANGKAH 1: Kurang (-)", fill="#FFF", font=get_font(13, bold=True))
    draw.text((330, s1_y + 12), "Precedence 14, kiri ke kanan", fill="#38A169", font=get_font(12, bold=True))

    draw.text((70, s1_y + 52), "25 - 10 = 15", fill="#2D3748", font=get_font(14))
    draw.text((70, s1_y + 75), "15 - 5  = 10", fill="#2D3748", font=get_font(14))

    draw_rounded_rect(draw, (420, s1_y + 45, 600, s1_y + 80), "#C6F6D5", outline="#38A169", radius=8)
    draw_text_center(draw, (420, s1_y + 50, 600, s1_y + 75),
                     "Hasil: 10", get_font(15, bold=True), "#276749")

    draw_arrow(draw, (W // 2, s1_y + 102), (W // 2, s1_y + 122), fill="#805AD5", width=3)

    # Step 2: Assignment y = 10 (right to left, first)
    s2_y = s1_y + 128
    draw_rounded_rect(draw, (40, s2_y, W - 40, s2_y + 90), "#FFF", outline="#E53E3E", radius=12, width=2)
    draw_rounded_rect(draw, (55, s2_y + 8, 310, s2_y + 38), "#E53E3E", radius=8)
    draw.text((70, s2_y + 12), "LANGKAH 2: y = 10", fill="#FFF", font=get_font(13, bold=True))
    draw.text((330, s2_y + 12), "Precedence 3, kanan ke kiri (mulai kanan)", fill="#E53E3E", font=get_font(12, bold=True))

    draw.text((70, s2_y + 52), "y = 10", fill="#2D3748", font=get_font(14, bold=True))
    draw.text((70, s2_y + 75), "Sekarang y berisi 10", fill="#718096", font=get_font(12))

    draw_rounded_rect(draw, (420, s2_y + 40, 600, s2_y + 75), "#FEE2E2", outline="#E53E3E", radius=8)
    draw_text_center(draw, (420, s2_y + 45, 600, s2_y + 70),
                     "y = 10", get_font(15, bold=True), "#991B1B")

    draw_arrow(draw, (W // 2, s2_y + 92), (W // 2, s2_y + 112), fill="#805AD5", width=3)

    # Step 3: Assignment x = y (which is now 10)
    s3_y = s2_y + 118
    draw_rounded_rect(draw, (40, s3_y, W - 40, s3_y + 90), "#FFF", outline="#4299E1", radius=12, width=2)
    draw_rounded_rect(draw, (55, s3_y + 8, 310, s3_y + 38), "#4299E1", radius=8)
    draw.text((70, s3_y + 12), "LANGKAH 3: x = y", fill="#FFF", font=get_font(13, bold=True))
    draw.text((330, s3_y + 12), "Geser ke kiri, x ambil nilai y", fill="#4299E1", font=get_font(12, bold=True))

    draw.text((70, s3_y + 52), "x = y = x = 10", fill="#2D3748", font=get_font(14, bold=True))
    draw.text((70, s3_y + 75), "Sekarang x juga berisi 10", fill="#718096", font=get_font(12))

    draw_rounded_rect(draw, (420, s3_y + 40, 600, s3_y + 75), "#BEE3F8", outline="#4299E1", radius=8)
    draw_text_center(draw, (420, s3_y + 45, 600, s3_y + 70),
                     "x = 10", get_font(15, bold=True), "#2B6CB0")

    # Final result
    draw_arrow(draw, (W // 2, s3_y + 92), (W // 2, s3_y + 112), fill="#805AD5", width=3)

    final_y = s3_y + 118
    draw_rounded_rect(draw, (180, final_y, W - 180, final_y + 50), "#805AD5", radius=12)
    draw_text_center(draw, (180, final_y + 5, W - 180, final_y + 25),
                     "Hasil Akhir: x = 10, y = 10", get_font(17, bold=True), "#FFF")
    draw_text_center(draw, (180, final_y + 28, W - 180, final_y + 48),
                     "Keduanya sama-sama 10!", get_font(13), "#E9D5FF")

    img.save(os.path.join(OUTPUT_DIR, "08-chained-assignment.jpg"), quality=90)
    print("Created: 08-chained-assignment.jpg")


# ============================================================
# DIAGRAM 6: Ringkasan Operator Precedence
# ============================================================
def create_ringkasan():
    W, H = 940, 650
    img = Image.new("RGB", (W, H), "#F0F4F8")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#2D3748", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Ringkasan: Operator Precedence",
                     get_font(24, bold=True), "#FFF")

    # Priority pyramid
    py_x = 50
    py_y = 85
    pyramid = [
        ("( )  Grouping / Kurung", "Precedence 21 — TERTINGGI", "#E53E3E", 420),
        ("**  Pangkat", "Precedence 15 — Kanan ke Kiri", "#4299E1", 360),
        ("*  /  %  Kali, Bagi, Sisa", "Precedence 15 — Kiri ke Kanan", "#4299E1", 310),
        ("+  -  Tambah, Kurang", "Precedence 14 — Kiri ke Kanan", "#38A169", 260),
        (">  <  >=  <=  Banding", "Precedence 12 — Kiri ke Kanan", "#D69E2E", 210),
        ("=  +=  *=  Assignment", "Precedence 3 — TERENDAH, Kanan ke Kiri", "#991B1B", 160),
    ]

    cy = py_y
    center_x = W // 2
    for i, (name, desc, color, width) in enumerate(pyramid):
        # Block centered
        bx = center_x - width // 2
        draw_rounded_rect(draw, (bx, cy, bx + width, cy + 55), "#FFF", outline=color, radius=10, width=2)

        # Color bar on left
        draw_rounded_rect(draw, (bx + 6, cy + 6, bx + 14, cy + 49), color, radius=4)

        # Name
        draw.text((bx + 24, cy + 8), name, fill=color, font=get_font(14, bold=True))
        # Description
        draw.text((bx + 24, cy + 30), desc, fill="#718096", font=get_font(11))

        # Arrow down between blocks
        if i < len(pyramid) - 1:
            draw_arrow(draw, (center_x, cy + 58), (center_x, cy + 72), fill="#CBD5E0", width=2)
        cy += 75

    # Side labels
    draw.text((center_x + 230, py_y + 10), "Duluan", fill="#E53E3E", font=get_font(18, bold=True))
    draw.text((center_x + 230, py_y + 25), "(dieksekusi", fill="#E53E3E", font=get_font(12))
    draw.text((center_x + 230, py_y + 40), " lebih dulu)", fill="#E53E3E", font=get_font(12))

    last_y = py_y + (len(pyramid) - 1) * 75
    draw.text((center_x + 230, last_y + 10), "Terakhir", fill="#991B1B", font=get_font(18, bold=True))
    draw.text((center_x + 230, last_y + 25), "(dieksekusi", fill="#991B1B", font=get_font(12))
    draw.text((center_x + 230, last_y + 40), " paling akhir)", fill="#991B1B", font=get_font(12))

    # Key takeaways at bottom
    ty = cy + 15
    draw_rounded_rect(draw, (50, ty, W - 50, ty + 120), "#FFF", outline="#38A169", radius=12, width=2)
    draw_rounded_rect(draw, (55, ty + 5, W - 55, ty + 35), "#38A169", radius=8)
    draw_text_center(draw, (55, ty + 7, W - 55, ty + 33), "Yang Harus Diingat", get_font(14, bold=True), "#FFF")

    takeaways = [
        "1. Kamu TIDAK perlu hafal angka precedencenya!",
        "2. Cukup ingat: Kurung > Matematika > Perbandingan > Assignment",
        "3. Kalau ragu, pakai kurung ( ) supaya jelas urutannya",
        "4. Assignment (=) selalu dikerjakan paling akhir",
    ]
    for i, t in enumerate(takeaways):
        draw.text((75, ty + 42 + i * 20), t, fill="#2D3748", font=get_font(12))

    img.save(os.path.join(OUTPUT_DIR, "08-ringkasan-precedence.jpg"), quality=90)
    print("Created: 08-ringkasan-precedence.jpg")


# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    create_precedence_table()
    create_direction_diagram()
    create_grouping_diagram()
    create_comparison_flow()
    create_chained_assignment()
    create_ringkasan()
    print("\nSemua diagram berhasil dibuat!")
