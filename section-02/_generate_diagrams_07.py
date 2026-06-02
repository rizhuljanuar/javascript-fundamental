#!/usr/bin/env python3
"""Generate educational diagrams for Basic Operators lesson.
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


def text_height(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[3] - bbox[1]


# ============================================================
# DIAGRAM 1: Kategori Operator (Overview)
# ============================================================
def create_operator_overview():
    W, H = 960, 620
    img = Image.new("RGB", (W, H), "#F0F4F8")
    draw = ImageDraw.Draw(img)

    title_font = get_font(26, bold=True)
    cat_font = get_font(18, bold=True)
    desc_font = get_font(14)
    tiny_font = get_font(12)

    # Title bar
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#2D3748", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63), "Operator JavaScript — Kategori Utama", title_font, "#FFF")

    # Root node
    rx, ry = 380, 90
    draw_rounded_rect(draw, (rx, ry, rx + 200, ry + 45), "#4A5568", radius=12)
    draw_text_center(draw, (rx, ry + 2, rx + 200, ry + 43), "OPERATOR", get_font(20, bold=True), "#FFF")

    # Analogy box
    ay = 150
    draw_rounded_rect(draw, (60, ay, W - 60, ay + 75), "#EBF8FF", outline="#4299E1", radius=12, width=2)
    draw.text((85, ay + 10), "ANALOGI:", fill="#2B6CB0", font=get_font(15, bold=True))
    draw.text((85, ay + 35), "Operator itu seperti ALAT TUKANG. Macem-macam alat untuk macem-macam pekerjaan!", fill="#2D3748", font=get_font(14))

    # Categories — arranged as cards with generous spacing
    categories = [
        ("Arithmetic\n(Math)", "+  -  *  /  **  %", "Kalkulator\nuntuk hitung", "#4299E1", "#EBF8FF"),
        ("Assignment\n(Isi variabel)", "=  +=  -=  *=  ++  --", "Mengisi / mengubah\nkotak variabel", "#38A169", "#F0FFF4"),
        ("Comparison\n(Banding)", ">  <  >=  <=  ==  ===", "Bandingkan dua nilai\nhasilnya true/false", "#D69E2E", "#FFFFF0"),
        ("Logical\n(Logika)", "&&  ||  !", "Dan / Atau / Bukan\n(keputusan)", "#805AD5", "#FAF5FF"),
        ("String\n(Teks)", "+ (concat)", "Menyambung\nkata-kata", "#E53E3E", "#FFF5F5"),
        ("typeof\n(Cek tipe)", "typeof value", "Cek tipe data\nsuatu nilai", "#319795", "#F0FDFA"),
    ]

    cols = 3
    rows_count = 2
    card_w = 270
    card_h = 165
    h_gap = 25
    v_gap = 25
    start_x = (W - (cols * card_w + (cols - 1) * h_gap)) // 2
    start_y = 250

    for idx, (title, symbols, desc, color, bg) in enumerate(categories):
        col = idx % cols
        row = idx // cols
        cx = start_x + col * (card_w + h_gap)
        cy = start_y + row * (card_h + v_gap)

        # Card background
        draw_rounded_rect(draw, (cx, cy, cx + card_w, cy + card_h), bg, outline=color, radius=15, width=3)

        # Title header inside card (with generous padding)
        draw_rounded_rect(draw, (cx + 12, cy + 12, cx + card_w - 12, cy + 52), color, radius=10)
        # Split title lines
        lines = title.split('\n')
        ty = cy + 14
        for line in lines:
            draw.text((cx + 22, ty), line, fill="#FFF", font=get_font(13, bold=True))
            ty += 18

        # Symbols area
        sy = cy + 65
        draw.text((cx + 18, sy), symbols, fill="#2D3748", font=get_font(14, bold=True))

        # Description area
        dy = cy + 92
        desc_lines = desc.split('\n')
        for line in desc_lines:
            draw.text((cx + 18, dy), line, fill="#718096", font=tiny_font)
            dy += 18

    # Footer note
    draw_rounded_rect(draw, (120, H - 55, W - 120, H - 15), "#2D3748", radius=10)
    draw_text_center(draw, (120, H - 53, W - 120, H - 17),
                     "Di video ini kita fokus: Arithmetic, Assignment, Comparison, String concatenation",
                     get_font(13, bold=True), "#FFF")

    img.save(os.path.join(OUTPUT_DIR, "07-operator-overview.jpg"), quality=90)
    print("Created: 07-operator-overview.jpg")


# ============================================================
# DIAGRAM 2: Arithmetic Operators
# ============================================================
def create_arithmetic_operators():
    W, H = 940, 640
    img = Image.new("RGB", (W, H), "#EBF8FF")
    draw = ImageDraw.Draw(img)

    # Title bar
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#2B6CB0", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63), "Arithmetic Operators (Operator Matematika)", get_font(24, bold=True), "#FFF")

    # Analogy
    draw_rounded_rect(draw, (50, 80, W - 50, 155), "#BEE3F8", outline="#4299E1", radius=12, width=2)
    draw.text((80, 92), "ANALOGI: Seperti KALKULATOR. Operator matematika", fill="#2B6CB0", font=get_font(15, bold=True))
    draw.text((80, 118), "bikin komputer bisa hitung: tambah, kurang, kali, bagi, pangkat!", fill="#2D3748", font=get_font(14))

    # Operator table — each row is a card with generous padding
    operators = [
        ("+", "Penjumlahan (Addition)", "10 + 5 = 15", "#4299E1"),
        ("-", "Pengurangan (Subtraction)", "2037 - 1991 = 46", "#38A169"),
        ("*", "Perkalian (Multiplication)", "46 * 2 = 92", "#D69E2E"),
        ("/", "Pembagian (Division)", "46 / 10 = 4.6", "#805AD5"),
        ("**", "Pangkat (Exponentiation)", "2 ** 3 = 8 (2x2x2)", "#E53E3E"),
        ("%", "Sisa Bagi (Remainder/Modulo)", "8 % 3 = 2", "#319795"),
    ]

    card_w = 400
    card_h = 52
    gap = 14
    start_x_left = 60
    start_x_right = 490
    start_y = 175

    for i, (sym, name, example, color) in enumerate(operators):
        col = i % 2
        row = i // 2
        sx = start_x_left if col == 0 else start_x_right
        sy = start_y + row * (card_h + gap)

        # Card bg
        draw_rounded_rect(draw, (sx, sy, sx + card_w, sy + card_h), "#FFF", outline=color, radius=12, width=2)

        # Symbol badge (left side, with padding)
        badge_w = 60
        draw_rounded_rect(draw, (sx + 8, sy + 8, sx + badge_w, sy + card_h - 8), color, radius=8)
        draw_text_center(draw, (sx + 8, sy + 10, sx + badge_w, sy + card_h - 10),
                         sym, get_font(20, bold=True), "#FFF")

        # Name (with padding from badge)
        name_x = sx + badge_w + 18
        draw.text((name_x, sy + 8), name, fill="#2D3748", font=get_font(13, bold=True))

        # Example
        draw.text((name_x, sy + 30), example, fill="#718096", font=get_font(12))

    # Practical example section
    py = start_y + 3 * (card_h + gap) + 20
    draw_rounded_rect(draw, (50, py, W - 50, py + 190), "#FFF", outline="#2B6CB0", radius=12, width=2)
    draw_rounded_rect(draw, (55, py + 5, W - 55, py + 40), "#2B6CB0", radius=8)
    draw_text_center(draw, (55, py + 7, W - 55, py + 38), "Contoh Praktis: Menghitung Umur", get_font(16, bold=True), "#FFF")

    code_lines = [
        'const now = 2037;',
        'const ageJonas = now - 1991;    // 46',
        'const ageSarah = now - 2018;    // 19',
        '',
        '// Variabel menghindari pengulangan nilai!',
        '// 2037 cuma ditulis sekali, dipakai berkali-kali',
    ]
    cy = py + 52
    for line in code_lines:
        color = "#276749" if line.startswith("//") else "#1E40AF"
        draw.text((80, cy), line, fill=color, font=get_font(13))
        cy += 22

    img.save(os.path.join(OUTPUT_DIR, "07-arithmetic-operators.jpg"), quality=90)
    print("Created: 07-arithmetic-operators.jpg")


# ============================================================
# DIAGRAM 3: String Concatenation
# ============================================================
def create_string_concatenation():
    W, H = 920, 520
    img = Image.new("RGB", (W, H), "#FFF5F5")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#C53030", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63), "String Concatenation (Menyambung Teks)", get_font(24, bold=True), "#FFF")

    # Analogy
    draw_rounded_rect(draw, (50, 80, W - 50, 155), "#FED7D7", outline="#E53E3E", radius=12, width=2)
    draw.text((80, 92), "ANALOGI: Seperti MENYAMBUNG KERTAS. Tiap potongan", fill="#C53030", font=get_font(15, bold=True))
    draw.text((80, 118), "teks disambung pakai lem (+) jadi satu kalimat panjang!", fill="#2D3748", font=get_font(14))

    # Visual step-by-step with generous spacing
    # Step 1: two variables
    step_y = 175
    draw.text((60, step_y), "Langkah 1: Bikin dua variabel string", fill="#2D3748", font=get_font(16, bold=True))

    box_y = step_y + 30
    # firstName box
    draw_rounded_rect(draw, (60, box_y, 280, box_y + 50), "#FEE2E2", outline="#E53E3E", radius=10, width=2)
    draw.text((75, box_y + 5), 'firstName = "Jonas"', fill="#991B1B", font=get_font(14, bold=True))

    # lastName box
    draw_rounded_rect(draw, (310, box_y, 570, box_y + 50), "#FEE2E2", outline="#E53E3E", radius=10, width=2)
    draw.text((325, box_y + 5), 'lastName = "Schmedtmann"', fill="#991B1B", font=get_font(14, bold=True))

    # Step 2: concatenate
    step2_y = box_y + 70
    draw.text((60, step2_y), "Langkah 2: Sambung pakai +", fill="#2D3748", font=get_font(16, bold=True))

    # Visual concatenation chain
    chain_y = step2_y + 35
    # firstName
    draw_rounded_rect(draw, (60, chain_y, 220, chain_y + 45), "#FCA5A5", outline="#DC2626", radius=8)
    draw_text_center(draw, (60, chain_y + 5, 220, chain_y + 40), "Jonas", get_font(16, bold=True), "#7F1D1D")

    # Plus sign
    draw.text((240, chain_y + 10), "+", fill="#DC2626", font=get_font(22, bold=True))

    # Space string
    draw_rounded_rect(draw, (270, chain_y, 340, chain_y + 45), "#FDE68A", outline="#D97706", radius=8)
    draw_text_center(draw, (270, chain_y + 5, 340, chain_y + 40), '"  "', get_font(16, bold=True), "#92400E")

    # Plus sign
    draw.text((358, chain_y + 10), "+", fill="#DC2626", font=get_font(22, bold=True))

    # lastName
    draw_rounded_rect(draw, (388, chain_y, 600, chain_y + 45), "#FCA5A5", outline="#DC2626", radius=8)
    draw_text_center(draw, (388, chain_y + 5, 600, chain_y + 40), "Schmedtmann", get_font(16, bold=True), "#7F1D1D")

    # Arrow down to result
    draw_arrow(draw, (330, chain_y + 50), (330, chain_y + 85), fill="#2D3748", width=3)

    # Result
    result_y = chain_y + 95
    draw_rounded_rect(draw, (100, result_y, 560, result_y + 55), "#2D3748", radius=12)
    draw_text_center(draw, (100, result_y + 5, 560, result_y + 50),
                     'Hasil: "Jonas Schmedtmann"', get_font(18, bold=True), "#F6E05E")

    # Code example at bottom with padding
    code_y = result_y + 75
    draw_rounded_rect(draw, (50, code_y, W - 50, code_y + 100), "#FFF", outline="#9CA3AF", radius=10, width=1)
    draw.text((75, code_y + 12), 'const firstName = "Jonas";', fill="#1E40AF", font=get_font(13))
    draw.text((75, code_y + 34), 'const lastName = "Schmedtmann";', fill="#1E40AF", font=get_font(13))
    draw.text((75, code_y + 58), 'console.log(firstName + " " + lastName);', fill="#276749", font=get_font(13, bold=True))
    draw.text((75, code_y + 80), '// Output: "Jonas Schmedtmann"', fill="#718096", font=get_font(12))

    img.save(os.path.join(OUTPUT_DIR, "07-string-concatenation.jpg"), quality=90)
    print("Created: 07-string-concatenation.jpg")


# ============================================================
# DIAGRAM 4: Assignment Operators
# ============================================================
def create_assignment_operators():
    W, H = 940, 700
    img = Image.new("RGB", (W, H), "#F0FFF4")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#276749", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63), "Assignment Operators (Operator Penugasan)", get_font(24, bold=True), "#FFF")

    # Analogy
    draw_rounded_rect(draw, (50, 80, W - 50, 155), "#C6F6D5", outline="#38A169", radius=12, width=2)
    draw.text((80, 92), "ANALOGI: Seperti MENULIS DI BUKU TULIS. Operator", fill="#276749", font=get_font(15, bold=True))
    draw.text((80, 118), "assignment itu cara kamu MENULIS/MENGUBAH isi variabel (kotak).", fill="#2D3748", font=get_font(14))

    # Timeline of x value changes
    draw_rounded_rect(draw, (50, 170, W - 50, 600), "#FFF", outline="#38A169", radius=12, width=2)
    draw_rounded_rect(draw, (55, 175, W - 55, 210), "#38A169", radius=8)
    draw_text_center(draw, (55, 177, W - 55, 208), "Jejak Nilai x dari Awal sampai Akhir", get_font(16, bold=True), "#FFF")

    steps = [
        ("let x = 10 + 5;", "x = 15", "Hitung 10+5 dulu, lalu isi x", "#4299E1", "10 + 5 dihitung dulu\nlalu x diisi 15"),
        ("x += 10;", "x = 25", "Sama dengan x = x + 10", "#38A169", "15 + 10 = 25\n(+= artinya tambah dan isi)"),
        ("x *= 4;", "x = 100", "Sama dengan x = x * 4", "#D69E2E", "25 * 4 = 100\n(*= artinya kali dan isi)"),
        ("x++;", "x = 101", "Sama dengan x = x + 1", "#805AD5", "100 + 1 = 101\n(++ artinya tambah 1)"),
        ("x--;", "x = 100", "Sama dengan x = x - 1", "#E53E3E", "101 - 1 = 100\n(-- artinya kurang 1)"),
        ("x--;", "x = 99", "Sama dengan x = x - 1", "#E53E3E", "100 - 1 = 99\n(-- lagi, kurang 1 lagi)"),
    ]

    sy = 225
    for i, (code, result, explanation, color, detail) in enumerate(steps):
        row_y = sy + i * 60

        # Step number badge
        draw_rounded_rect(draw, (70, row_y + 5, 100, row_y + 35), color, radius=8)
        draw_text_center(draw, (70, row_y + 7, 100, row_y + 33), str(i + 1), get_font(14, bold=True), "#FFF")

        # Code
        draw.text((120, row_y + 5), code, fill="#1E40AF", font=get_font(14, bold=True))

        # Result badge
        draw_rounded_rect(draw, (400, row_y + 5, 510, row_y + 35), "#E2E8F0", outline=color, radius=8, width=2)
        draw_text_center(draw, (405, row_y + 7, 505, row_y + 33), result, get_font(14, bold=True), "#2D3748")

        # Explanation
        draw.text((530, row_y + 5), explanation, fill="#718096", font=get_font(13))

        # Detail (second line)
        detail_lines = detail.split('\n')
        dy = row_y + 26
        for line in detail_lines:
            draw.text((120, dy), line, fill="#A0AEC0", font=get_font(11))
            dy += 15

    # Summary of shortcuts
    sum_y = 600
    draw_rounded_rect(draw, (50, sum_y, W - 50, H - 15), "#F0FFF4", outline="#276749", radius=12, width=2)
    draw.text((80, sum_y + 12), "RINGKASAN SHORTCUT:", fill="#276749", font=get_font(15, bold=True))
    shortcuts = "x += n (x = x + n)  |  x -= n (x = x - n)  |  x *= n (x = x * n)  |  x++ (x = x + 1)  |  x-- (x = x - 1)"
    draw.text((80, sum_y + 38), shortcuts, fill="#2D3748", font=get_font(12, bold=True))

    img.save(os.path.join(OUTPUT_DIR, "07-assignment-operators.jpg"), quality=90)
    print("Created: 07-assignment-operators.jpg")


# ============================================================
# DIAGRAM 5: Comparison Operators
# ============================================================
def create_comparison_operators():
    W, H = 940, 680
    img = Image.new("RGB", (W, H), "#FFFFF0")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#92400E", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63), "Comparison Operators (Operator Perbandingan)", get_font(24, bold=True), "#FFF")

    # Analogy
    draw_rounded_rect(draw, (50, 80, W - 50, 155), "#FEF3C7", outline="#D69E2E", radius=12, width=2)
    draw.text((80, 92), "ANALOGI: Seperti HAKIM yang menjawab YA atau TIDAK.", fill="#92400E", font=get_font(15, bold=True))
    draw.text((80, 118), "Operator perbandingan SELALU menghasilkan Boolean: true (ya) atau false (tidak).", fill="#2D3748", font=get_font(14))

    # Operator list
    draw_rounded_rect(draw, (50, 170, W - 50, 350), "#FFF", outline="#D69E2E", radius=12, width=2)
    draw_rounded_rect(draw, (55, 175, W - 55, 210), "#D69E2E", radius=8)
    draw_text_center(draw, (55, 177, W - 55, 208), "Daftar Operator Perbandingan", get_font(15, bold=True), "#FFF")

    comparisons = [
        (">", "Lebih besar dari", "46 > 19", "true", "#4299E1"),
        ("<", "Lebih kecil dari", "19 < 46", "true", "#38A169"),
        (">=", "Lebih besar atau sama dengan", "18 >= 18", "true", "#D69E2E"),
        ("<=", "Lebih kecil atau sama dengan", "17 <= 18", "true", "#805AD5"),
        ("==", "Sama dengan (nilai)", "19 == 19", "true", "#E53E3E"),
        ("===", "Sama persis (nilai & tipe)", "19 === 19", "true", "#319795"),
    ]

    cy = 225
    for i, (sym, desc, example, result, color) in enumerate(comparisons):
        row_y = cy + i * 20

        # Symbol badge (generous padding inside)
        draw_rounded_rect(draw, (75, row_y, 145, row_y + 18), color, radius=6)
        draw_text_center(draw, (75, row_y, 145, row_y + 18), sym, get_font(12, bold=True), "#FFF")

        # Description
        draw.text((160, row_y), desc, fill="#2D3748", font=get_font(12))

        # Example
        draw.text((460, row_y), example, fill="#718096", font=get_font(12))

        # Result
        res_color = "#276749" if result == "true" else "#DC2626"
        draw.text((600, row_y), "=> " + result, fill=res_color, font=get_font(12, bold=True))

    # Practical example: isFullAge
    py = 370
    draw_rounded_rect(draw, (50, py, W - 50, py + 270), "#FFF", outline="#D69E2E", radius=12, width=2)
    draw_rounded_rect(draw, (55, py + 5, W - 55, py + 40), "#D69E2E", radius=8)
    draw_text_center(draw, (55, py + 7, W - 55, py + 38), "Contoh Praktis: Apakah Sudah Dewasa?", get_font(15, bold=True), "#FFF")

    # Three scenarios side by side with generous spacing
    scenarios = [
        ("Sarah lahir 2018", "now - 2018 = 19", "19 >= 18", "true", "#276749", "Dewasa!"),
        ("Sarah lahir 2019", "now - 2019 = 18", "18 >= 18", "true", "#276749", "Dewasa!"),
        ("Sarah lahir 2020", "now - 2020 = 17", "17 >= 18", "false", "#DC2626", "Belum dewasa"),
    ]

    card_w = 260
    card_h = 180
    gap = 25
    start_x = (W - (3 * card_w + 2 * gap)) // 2
    card_y = py + 55

    for i, (title, calc, comparison, result, color, verdict) in enumerate(scenarios):
        cx = start_x + i * (card_w + gap)

        # Card bg
        draw_rounded_rect(draw, (cx, card_y, cx + card_w, card_y + card_h), "#FFFBEB", outline=color, radius=12, width=2)

        # Title inside card
        draw.text((cx + 15, card_y + 12), title, fill="#2D3748", font=get_font(13, bold=True))

        # Calculation
        draw.text((cx + 15, card_y + 40), "Umur:", fill="#718096", font=get_font(12))
        draw.text((cx + 15, card_y + 58), calc, fill="#2D3748", font=get_font(13))

        # Comparison
        draw.text((cx + 15, card_y + 85), "Tes:", fill="#718096", font=get_font(12))
        draw.text((cx + 15, card_y + 103), comparison, fill="#2D3748", font=get_font(13, bold=True))

        # Result badge
        badge_y = card_y + 130
        draw_rounded_rect(draw, (cx + 15, badge_y, cx + card_w - 15, badge_y + 35), color, radius=8)
        draw_text_center(draw, (cx + 15, badge_y + 3, cx + card_w - 15, badge_y + 32),
                         f"{result} — {verdict}", get_font(13, bold=True), "#FFF")

    img.save(os.path.join(OUTPUT_DIR, "07-comparison-operators.jpg"), quality=90)
    print("Created: 07-comparison-operators.jpg")


# ============================================================
# DIAGRAM 6: Ringkasan Semua Operator
# ============================================================
def create_ringkasan():
    W, H = 940, 750
    img = Image.new("RGB", (W, H), "#F0F4F8")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#2D3748", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63), "Ringkasan: Operator JavaScript Dasar", get_font(24, bold=True), "#FFF")

    # Big comparison table
    draw_rounded_rect(draw, (50, 80, W - 50, 520), "#FFF", outline="#4A5568", radius=12, width=2)

    # Table header
    draw_rounded_rect(draw, (55, 85, W - 55, 120), "#4A5568", radius=8)
    draw.text((80, 92), "Kategori", fill="#FFF", font=get_font(13, bold=True))
    draw.text((240, 92), "Operator", fill="#FFF", font=get_font(13, bold=True))
    draw.text((440, 92), "Fungsi", fill="#FFF", font=get_font(13, bold=True))
    draw.text((730, 92), "Hasil", fill="#FFF", font=get_font(13, bold=True))

    rows = [
        ("Arithmetic", "+", "Tambah", "Number", "#4299E1"),
        ("Arithmetic", "-", "Kurang", "Number", "#4299E1"),
        ("Arithmetic", "*", "Kali", "Number", "#4299E1"),
        ("Arithmetic", "/", "Bagi", "Number", "#4299E1"),
        ("Arithmetic", "**", "Pangkat", "Number", "#4299E1"),
        ("String", "+", "Sambung teks (concat)", "String", "#E53E3E"),
        ("Assignment", "=", "Isi variabel", "Value", "#38A169"),
        ("Assignment", "+=  -=  *=", "Hitung + isi ulang", "Value", "#38A169"),
        ("Assignment", "++  --", "Tambah/kurang 1", "Value", "#38A169"),
        ("Comparison", ">  <  >=  <=", "Bandingkan angka", "Boolean", "#D69E2E"),
        ("Comparison", "==  ===", "Cek kesamaan", "Boolean", "#D69E2E"),
        ("typeof", "typeof x", "Cek tipe data", "String", "#319795"),
    ]

    for i, (cat, op, func, result, color) in enumerate(rows):
        row_y = 130 + i * 32
        bg = "#F7FAFC" if i % 2 == 0 else "#FFF"
        draw_rounded_rect(draw, (60, row_y, W - 60, row_y + 28), bg, radius=4)

        # Category with color dot
        draw.ellipse((80, row_y + 8, 92, row_y + 20), fill=color)
        draw.text((100, row_y + 6), cat, fill=color, font=get_font(12, bold=True))

        # Operator
        draw.text((240, row_y + 6), op, fill="#2D3748", font=get_font(12, bold=True))

        # Function
        draw.text((440, row_y + 6), func, fill="#4A5568", font=get_font(12))

        # Result type
        draw.text((730, row_y + 6), result, fill="#718096", font=get_font(12))

    # Key takeaways
    ty = 540
    draw_rounded_rect(draw, (50, ty, W - 50, ty + 185), "#FFF", outline="#38A169", radius=12, width=2)
    draw_rounded_rect(draw, (55, ty + 5, W - 55, ty + 40), "#38A169", radius=8)
    draw_text_center(draw, (55, ty + 7, W - 55, ty + 38), "Poin Penting yang Harus Diingat", get_font(15, bold=True), "#FFF")

    takeaways = [
        "1. Operator itu ALAT untuk mengolah nilai (value)",
        "2. Arithmetic (+, -, *, /, **) = kalkulator matematika",
        "3. + pada string = menyambung teks (concatenation)",
        "4. Assignment (=, +=, ++, dst) = mengisi/mengubah variabel",
        "5. Comparison (>, <, >=, <=) = selalu hasilnya Boolean (true/false)",
        "6. typeof = cek tipe data suatu nilai",
        "7. Urutan operator penting! (akan dibahas video berikutnya)",
    ]

    for i, text in enumerate(takeaways):
        draw.text((80, ty + 52 + i * 18), text, fill="#2D3748", font=get_font(12))

    img.save(os.path.join(OUTPUT_DIR, "07-ringkasan-operator.jpg"), quality=90)
    print("Created: 07-ringkasan-operator.jpg")


# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    create_operator_overview()
    create_arithmetic_operators()
    create_string_concatenation()
    create_assignment_operators()
    create_comparison_operators()
    create_ringkasan()
    print("\nSemua diagram berhasil dibuat!")
