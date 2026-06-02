#!/usr/bin/env python3
"""Generate educational diagrams for if-else statement lesson.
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


def text_h(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[3] - bbox[1]


# ============================================================
# DIAGRAM 1: Decision Making - Analogi Kehidupan Sehari-hari
# ============================================================
def create_decision_analogy():
    W, H = 940, 580
    img = Image.new("RGB", (W, H), "#F0F9FF")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#1E3A5F", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Mengambil Keputusan dengan Kode", get_font(24, bold=True), "#FFF")

    # Analogy box
    ay = 80
    draw_rounded_rect(draw, (40, ay, W - 40, ay + 90), "#DBEAFE", outline="#3B82F6", radius=12, width=2)
    draw.text((65, ay + 12), "ANALOGI: Seperti pos satpam di gerbang.", fill="#1E3A5F", font=get_font(16, bold=True))
    draw.text((65, ay + 38), "Sebelum masuk, satpam nanya: 'Umurmu sudah 18 belum?'", fill="#1E3A5F", font=get_font(14))
    draw.text((65, ay + 60), "Kalau SUDAH = silakan masuk!   Kalau BELUM = tunggu dulu ya!", fill="#3B82F6", font=get_font(14, bold=True))

    # Scenario box
    sy = ay + 105
    draw_rounded_rect(draw, (40, sy, W - 40, sy + 100), "#FEF3C7", outline="#F59E0B", radius=12, width=2)
    draw.text((65, sy + 12), "Skenario: Sarah mau ambil SIM", fill="#92400E", font=get_font(16, bold=True))
    draw.text((65, sy + 40), "Umur Sarah: 19 tahun", fill="#1E3A5F", font=get_font(14))
    draw.text((65, sy + 62), "Syarat ambil SIM: umur >= 18 tahun", fill="#1E3A5F", font=get_font(14))

    # Two outcome boxes
    by = sy + 120
    # TRUE outcome
    draw_rounded_rect(draw, (50, by, 450, by + 110), "#D1FAE5", outline="#10B981", radius=12, width=2)
    draw.text((75, by + 12), "Kondisi: age >= 18", fill="#065F46", font=get_font(15, bold=True))
    draw.text((75, by + 38), "Hasil: TRUE (benar, 19 >= 18)", fill="#065F46", font=get_font(14))
    draw.text((75, by + 62), "Sarah boleh ambil SIM!", fill="#10B981", font=get_font(16, bold=True))
    draw.text((75, by + 85), "Output: 'Sarah can start driving license'", fill="#374151", font=get_font(12))

    # FALSE outcome
    draw_rounded_rect(draw, (490, by, W - 50, by + 110), "#FEE2E2", outline="#EF4444", radius=12, width=2)
    draw.text((515, by + 12), "Kondisi: age >= 18", fill="#991B1B", font=get_font(15, bold=True))
    draw.text((515, by + 38), "Hasil: FALSE (salah, 15 < 18)", fill="#991B1B", font=get_font(14))
    draw.text((515, by + 62), "Sarah belum boleh ambil SIM!", fill="#EF4444", font=get_font(16, bold=True))
    draw.text((515, by + 85), "Output: 'Wait another 3 years'", fill="#374151", font=get_font(12))

    # Key insight
    ky = by + 125
    draw_rounded_rect(draw, (40, ky, W - 40, ky + 55), "#EDE9FE", outline="#7C3AED", radius=12, width=2)
    draw.text((65, ky + 8), "POIN KUNCI: Komputer bisa 'berpikir' dan mengambil keputusan!", fill="#5B21B6", font=get_font(15, bold=True))
    draw.text((65, ky + 32), "Caranya: pakai if/else statement — kalau kondisi BENAR lakukan A, kalau SALAH lakukan B.", fill="#5B21B6", font=get_font(13))

    img.save(os.path.join(OUTPUT_DIR, "10-analogi-keputusan.jpg"), quality=92)
    print("Created: 10-analogi-keputusan.jpg")


# ============================================================
# DIAGRAM 2: Operator Perbandingan >=
# ============================================================
def create_comparison_operator():
    W, H = 940, 520
    img = Image.new("RGB", (W, H), "#FFFBEB")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#92400E", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Operator Perbandingan: >= (Greater or Equal)", get_font(24, bold=True), "#FFF")

    # Analogy
    ay = 80
    draw_rounded_rect(draw, (40, ay, W - 40, ay + 70), "#FEF3C7", outline="#F59E0B", radius=12, width=2)
    draw.text((65, ay + 10), "ANALOGI: Seperti timbangan di pasar.", fill="#92400E", font=get_font(15, bold=True))
    draw.text((65, ay + 35), "Apakah berat barang >= 18 kg? Kalau ya = TRUE, kalau tidak = FALSE.", fill="#92400E", font=get_font(14))

    # Code example
    cy = ay + 85
    draw_rounded_rect(draw, (40, cy, W - 40, cy + 75), "#ECFDF5", outline="#059669", radius=12, width=2)
    f_code = get_font(16)
    draw.text((65, cy + 10), "// Code:", fill="#065F46", font=get_font(14, bold=True))
    draw.text((65, cy + 32), "const age = 19;", fill="#1E3A5F", font=f_code)
    draw.text((65, cy + 52), "const isOldEnough = age >= 18;   // isOldEnough = true", fill="#059669", font=f_code)

    # Table of results
    ty = cy + 90
    draw_rounded_rect(draw, (40, ty, W - 40, ty + 30), "#3B82F6", radius=10)
    draw_text_center(draw, (40, ty, W - 40, ty + 28), "Tabel Hasil Perbandingan age >= 18", get_font(15, bold=True), "#FFF")

    headers = ["Nilai age", "Pertanyaan", "Hasil", "Arti"]
    col_x = [55, 190, 480, 650]
    rows = [
        ["19", "19 >= 18 ?", "true", "Boleh ambil SIM"],
        ["18", "18 >= 18 ?", "true", "Boleh ambil SIM"],
        ["17", "17 >= 18 ?", "false", "Belum boleh"],
        ["15", "15 >= 18 ?", "false", "Belum boleh"],
        ["10", "10 >= 18 ?", "false", "Belum boleh"],
    ]

    # Header row
    hy = ty + 38
    draw_rounded_rect(draw, (45, hy, W - 45, hy + 28), "#DBEAFE", radius=6)
    for i, h in enumerate(headers):
        draw.text((col_x[i], hy + 4), h, fill="#1E3A5F", font=get_font(13, bold=True))

    # Data rows
    for ri, row in enumerate(rows):
        ry = hy + 35 + ri * 30
        bg = "#F9FAFB" if ri % 2 == 0 else "#FFFFFF"
        draw_rounded_rect(draw, (45, ry, W - 45, ry + 28), bg, outline="#E5E7EB", radius=6, width=1)
        for ci, val in enumerate(row):
            color = "#059669" if val == "true" else "#DC2626" if val == "false" else "#374151"
            draw.text((col_x[ci], ry + 5), val, fill=color, font=get_font(13))

    # Note
    ny = hy + 35 + 5 * 30 + 15
    draw_rounded_rect(draw, (40, ny, W - 40, ny + 50), "#EDE9FE", outline="#7C3AED", radius=12, width=2)
    draw.text((65, ny + 8), "INGAT: >= berarti 'lebih besar ATAU sama dengan'", fill="#5B21B6", font=get_font(14, bold=True))
    draw.text((65, ny + 30), "Jadi umur 18 itu SUDAH memenuhi syarat! Bukan harus di atas 18.", fill="#5B21B6", font=get_font(13))

    img.save(os.path.join(OUTPUT_DIR, "10-operator-perbandingan.jpg"), quality=92)
    print("Created: 10-operator-perbandingan.jpg")


# ============================================================
# DIAGRAM 3: If Statement - Alur Kerja (Flowchart)
# ============================================================
def create_if_flowchart():
    W, H = 940, 680
    img = Image.new("RGB", (W, H), "#F0FDF4")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#065F46", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "if Statement: Alur Kerja (Flowchart)", get_font(24, bold=True), "#FFF")

    # Flowchart elements
    cx = W // 2

    # START box
    sy = 85
    bw, bh = 200, 40
    draw_rounded_rect(draw, (cx - bw // 2, sy, cx + bw // 2, sy + bh), "#3B82F6", radius=20)
    draw_text_center(draw, (cx - bw // 2, sy, cx + bw // 2, sy + bh), "Mulai", get_font(16, bold=True), "#FFF")

    # Arrow down
    draw_arrow(draw, (cx, sy + bh), (cx, sy + bh + 25), fill="#374151", width=3)

    # Code box: const age = 19
    cy1 = sy + bh + 30
    draw_rounded_rect(draw, (cx - 180, cy1, cx + 180, cy1 + 40), "#DBEAFE", outline="#3B82F6", radius=10, width=2)
    draw_text_center(draw, (cx - 175, cy1, cx + 175, cy1 + 38), "const age = 19", get_font(15), "#1E3A5F")

    # Arrow down
    draw_arrow(draw, (cx, cy1 + 40), (cx, cy1 + 65), fill="#374151", width=3)

    # DIAMOND: age >= 18 ?
    dy = cy1 + 70
    dx, ddy = 120, 55
    diamond_pts = [(cx, dy), (cx + dx, dy + ddy), (cx, dy + ddy * 2), (cx - dx, dy + ddy)]
    draw.polygon(diamond_pts, fill="#FEF3C7", outline="#F59E0B")
    draw_text_center(draw, (cx - 100, dy + 20, cx + 100, dy + ddy * 2 - 15), "age >= 18 ?", get_font(16, bold=True), "#92400E")

    # TRUE branch (left)
    true_y = dy + ddy + 20
    draw_arrow(draw, (cx - dx, dy + ddy), (cx - dx - 100, true_y + 15), fill="#059669", width=3)
    draw.text((cx - dx - 145, true_y - 5), "TRUE", fill="#059669", font=get_font(14, bold=True))

    true_box_y = true_y + 20
    draw_rounded_rect(draw, (cx - dx - 210, true_box_y, cx - dx + 10, true_box_y + 55),
                      "#D1FAE5", outline="#059669", radius=12, width=2)
    draw_text_center(draw, (cx - dx - 205, true_box_y + 3, cx - dx + 5, true_box_y + 25),
                     "console.log(", get_font(13), "#065F46")
    draw_text_center(draw, (cx - dx - 205, true_box_y + 22, cx - dx + 5, true_box_y + 50),
                     "'Sarah boleh SIM!')", get_font(13), "#065F46")

    # FALSE label (right side) - for visual only
    draw.text((cx + dx + 15, dy + ddy - 20), "FALSE", fill="#DC2626", font=get_font(14, bold=True))
    draw.text((cx + dx + 15, dy + ddy + 5), "(tidak ada output)", fill="#9CA3AF", font=get_font(12))

    # Code version box on the right
    code_x = cx + dx + 40
    code_y = dy - 10
    draw_rounded_rect(draw, (code_x, code_y, W - 40, code_y + 140), "#F8FAFC", outline="#94A3B8", radius=12, width=2)
    draw.text((code_x + 15, code_y + 10), "Versi Kode:", fill="#1E3A5F", font=get_font(13, bold=True))
    draw.text((code_x + 15, code_y + 32), "if (age >= 18) {", fill="#059669", font=get_font(14))
    draw.text((code_x + 30, code_y + 52), "console.log(", fill="#1E3A5F", font=get_font(13))
    draw.text((code_x + 45, code_y + 72), "'Sarah boleh SIM!'", fill="#DC2626", font=get_font(13))
    draw.text((code_x + 30, code_y + 92), ");", fill="#1E3A5F", font=get_font(13))
    draw.text((code_x + 15, code_y + 112), "}", fill="#059669", font=get_font(14))

    # Bottom note
    ny = true_box_y + 75
    draw_rounded_rect(draw, (40, ny, W - 40, ny + 55), "#EDE9FE", outline="#7C3AED", radius=12, width=2)
    draw.text((65, ny + 8), "KALAU FALSE: Tidak ada yang dieksekusi, program lanjut ke baris berikutnya.", fill="#5B21B6", font=get_font(14, bold=True))
    draw.text((65, ny + 32), "Karena tidak ada 'else', kalau kondisi salah JavaScript cuma diam dan lanjut.", fill="#5B21B6", font=get_font(13))

    img.save(os.path.join(OUTPUT_DIR, "10-if-flowchart.jpg"), quality=92)
    print("Created: 10-if-flowchart.jpg")


# ============================================================
# DIAGRAM 4: If-Else Statement - Alur Lengkap
# ============================================================
def create_if_else_flowchart():
    W, H = 940, 720
    img = Image.new("RGB", (W, H), "#FFF7ED")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#C2410C", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "if-else Statement: Alur Lengkap", get_font(24, bold=True), "#FFF")

    cx = W // 2

    # START
    sy = 85
    bw, bh = 180, 38
    draw_rounded_rect(draw, (cx - bw // 2, sy, cx + bw // 2, sy + bh), "#3B82F6", radius=20)
    draw_text_center(draw, (cx - bw // 2, sy, cx + bw // 2, sy + bh), "const age = 15", get_font(14, bold=True), "#FFF")

    # Arrow
    draw_arrow(draw, (cx, sy + bh), (cx, sy + bh + 25), fill="#374151", width=3)

    # DIAMOND
    dy = sy + bh + 30
    dx, ddy = 120, 55
    diamond_pts = [(cx, dy), (cx + dx, dy + ddy), (cx, dy + ddy * 2), (cx - dx, dy + ddy)]
    draw.polygon(diamond_pts, fill="#FEF3C7", outline="#F59E0B")
    draw_text_center(draw, (cx - 90, dy + 22, cx + 90, dy + ddy * 2 - 12), "age >= 18 ?", get_font(16, bold=True), "#92400E")

    # TRUE branch (left)
    ty_label = dy + ddy - 15
    draw.text((cx - dx - 70, ty_label), "TRUE", fill="#059669", font=get_font(16, bold=True))
    draw_arrow(draw, (cx - dx, dy + ddy), (cx - dx - 60, dy + ddy + 35), fill="#059669", width=3)

    tby = dy + ddy + 40
    draw_rounded_rect(draw, (50, tby, 400, tby + 80), "#D1FAE5", outline="#059669", radius=12, width=2)
    draw.text((70, tby + 10), "if block:", fill="#059669", font=get_font(14, bold=True))
    draw.text((70, tby + 32), "console.log(", fill="#1E3A5F", font=get_font(13))
    draw.text((85, tby + 52), "'Sarah boleh ambil SIM!'", fill="#DC2626", font=get_font(13))

    # FALSE branch (right)
    draw.text((cx + dx + 20, ty_label), "FALSE", fill="#DC2626", font=get_font(16, bold=True))
    draw_arrow(draw, (cx + dx, dy + ddy), (cx + dx + 60, dy + ddy + 35), fill="#DC2626", width=3)

    draw_rounded_rect(draw, (540, tby, W - 50, tby + 80), "#FEE2E2", outline="#DC2626", radius=12, width=2)
    draw.text((560, tby + 10), "else block:", fill="#DC2626", font=get_font(14, bold=True))
    draw.text((560, tby + 32), "const yearsLeft = 18 - age;", fill="#1E3A5F", font=get_font(13))
    draw.text((560, tby + 52), "console.log(`Wait ${yearsLeft} years`);", fill="#1E3A5F", font=get_font(13))

    # Code box at bottom
    code_y = tby + 100
    draw_rounded_rect(draw, (50, code_y, W - 50, code_y + 190), "#F8FAFC", outline="#94A3B8", radius=12, width=2)
    draw.text((75, code_y + 10), "Kode Lengkap:", fill="#1E3A5F", font=get_font(15, bold=True))
    
    lines = [
        ("const age = 15;", "#1E3A5F"),
        ("", ""),
        ("if (age >= 18) {", "#059669"),
        ("  console.log('Sarah boleh ambil SIM!');", "#1E3A5F"),
        ("} else {", "#DC2626"),
        ("  const yearsLeft = 18 - age;", "#1E3A5F"),
        ("  console.log(`Wait another ${yearsLeft} years`);", "#1E3A5F"),
        ("}", "#374151"),
    ]
    for i, (line, color) in enumerate(lines):
        if line:
            draw.text((90, code_y + 35 + i * 19), line, fill=color, font=get_font(13))

    # Result box
    ry = code_y + 195
    draw_rounded_rect(draw, (50, ry, W - 50, ry + 50), "#FEF3C7", outline="#F59E0B", radius=12, width=2)
    draw.text((75, ry + 8), "Hasil: 'Wait another 3 years'  (karena 18 - 15 = 3)", fill="#92400E", font=get_font(15, bold=True))
    draw.text((75, ry + 30), "age = 15, jadi 15 >= 18 itu FALSE, masuk ke else block", fill="#92400E", font=get_font(12))

    img.save(os.path.join(OUTPUT_DIR, "10-if-else-flowchart.jpg"), quality=92)
    print("Created: 10-if-else-flowchart.jpg")


# ============================================================
# DIAGRAM 5: Control Structure - Apa Itu?
# ============================================================
def create_control_structure():
    W, H = 940, 600
    img = Image.new("RGB", (W, H), "#F5F3FF")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#5B21B6", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Control Structure: Mengontrol Alur Kode", get_font(24, bold=True), "#FFF")

    # Analogy
    ay = 80
    draw_rounded_rect(draw, (40, ay, W - 40, ay + 80), "#EDE9FE", outline="#7C3AED", radius=12, width=2)
    draw.text((65, ay + 10), "ANALOGI: Seperti rambu lalu lintas di jalan.", fill="#5B21B6", font=get_font(15, bold=True))
    draw.text((65, ay + 35), "Tanpa rambu: mobil jalan terus lurus (kode dieksekusi baris per baris).", fill="#5B21B6", font=get_font(13))
    draw.text((65, ay + 55), "Dengan rambu: bisa belok kiri, belok kanan, atau berhenti (kode bisa bercabang)!", fill="#5B21B6", font=get_font(13))

    # Linear execution (LEFT)
    lx = 50
    ly = ay + 100
    draw_rounded_rect(draw, (lx, ly, lx + 400, ly + 230), "#FEE2E2", outline="#EF4444", radius=12, width=2)
    draw.text((lx + 15, ly + 10), "TANPA Control Structure:", fill="#DC2626", font=get_font(15, bold=True))
    draw.text((lx + 15, ly + 35), "(Linear - Jalan Lurus)", fill="#9CA3AF", font=get_font(12))

    steps = ["Baris 1: eksekusi", "Baris 2: eksekusi", "Baris 3: eksekusi", "Baris 4: eksekusi", "Baris 5: eksekusi"]
    for i, s in enumerate(steps):
        sy = ly + 60 + i * 32
        draw_rounded_rect(draw, (lx + 25, sy, lx + 375, sy + 25), "#FFF", outline="#E5E7EB", radius=8, width=1)
        draw.text((lx + 40, sy + 3), s, fill="#374151", font=get_font(13))
        if i < len(steps) - 1:
            draw_arrow(draw, (lx + 200, sy + 25), (lx + 200, sy + 32), fill="#9CA3AF", width=2)

    # Branching execution (RIGHT)
    rx = 490
    draw_rounded_rect(draw, (rx, ly, rx + 400, ly + 230), "#D1FAE5", outline="#059669", radius=12, width=2)
    draw.text((rx + 15, ly + 10), "DENGAN if-else (Bercabang):", fill="#059669", font=get_font(15, bold=True))
    draw.text((rx + 15, ly + 35), "(Bisa pilih jalan!)", fill="#9CA3AF", font=get_font(12))

    # Start
    draw_rounded_rect(draw, (rx + 100, ly + 60, rx + 300, ly + 82), "#3B82F6", radius=10)
    draw_text_center(draw, (rx + 100, ly + 60, rx + 300, ly + 80), "Baris 1: eksekusi", get_font(12), "#FFF")

    # Arrow down
    draw_arrow(draw, (rx + 200, ly + 82), (rx + 200, ly + 95), fill="#374151", width=2)

    # Diamond (simplified)
    dy2 = ly + 100
    draw_rounded_rect(draw, (rx + 100, dy2, rx + 300, dy2 + 25), "#FEF3C7", outline="#F59E0B", radius=6, width=2)
    draw_text_center(draw, (rx + 100, dy2, rx + 300, dy2 + 23), "Kondisi?", get_font(12, bold=True), "#92400E")

    # TRUE left
    draw.text((rx + 30, dy2 + 32), "TRUE", fill="#059669", font=get_font(11, bold=True))
    draw_rounded_rect(draw, (rx + 15, dy2 + 45, rx + 185, dy2 + 67), "#D1FAE5", outline="#059669", radius=8, width=1)
    draw_text_center(draw, (rx + 15, dy2 + 46, rx + 185, dy2 + 65), "if block", get_font(11), "#059669")

    # FALSE right
    draw.text((rx + 210, dy2 + 32), "FALSE", fill="#DC2626", font=get_font(11, bold=True))
    draw_rounded_rect(draw, (rx + 200, dy2 + 45, rx + 380, dy2 + 67), "#FEE2E2", outline="#DC2626", radius=8, width=1)
    draw_text_center(draw, (rx + 200, dy2 + 46, rx + 380, dy2 + 65), "else block", get_font(11), "#DC2626")

    # Summary
    sy2 = ly + 250
    draw_rounded_rect(draw, (40, sy2, W - 40, sy2 + 75), "#DBEAFE", outline="#3B82F6", radius=12, width=2)
    draw.text((65, sy2 + 10), "KESIMPULAN:", fill="#1E3A5F", font=get_font(16, bold=True))
    draw.text((65, sy2 + 35), "Control Structure membuat kode bisa BERCABANG — tidak cuma jalan lurus!", fill="#1E3A5F", font=get_font(14))
    draw.text((65, sy2 + 55), "if-else = salah satu control structure. Nanti akan belajar yang lain seperti loop, switch, dll.", fill="#3B82F6", font=get_font(13))

    img.save(os.path.join(OUTPUT_DIR, "10-control-structure.jpg"), quality=92)
    print("Created: 10-control-structure.jpg")


# ============================================================
# DIAGRAM 6: Contoh Century - Variabel Kondisional
# ============================================================
def create_century_example():
    W, H = 940, 700
    img = Image.new("RGB", (W, H), "#ECFDF5")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#065F46", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Contoh: Membuat Variabel Secara Kondisional", get_font(24, bold=True), "#FFF")

    # Problem
    py = 80
    draw_rounded_rect(draw, (40, py, W - 40, py + 65), "#FEF3C7", outline="#F59E0B", radius=12, width=2)
    draw.text((65, py + 8), "MASALAH: Tentukan abad kelahiran seseorang.", fill="#92400E", font=get_font(15, bold=True))
    draw.text((65, py + 30), "Lahir <= tahun 2000 = abad 20.  Lahir > tahun 2000 = abad 21.", fill="#92400E", font=get_font(14))
    draw.text((65, py + 50), "ANALOGI: Seperti tentukan anak SD atau SMP berdasarkan umur.", fill="#B45309", font=get_font(12))

    # Wrong approach
    wy = py + 80
    draw_rounded_rect(draw, (40, wy, 460, wy + 160), "#FEE2E2", outline="#EF4444", radius=12, width=2)
    draw.text((60, wy + 10), "SALAH (Error!):", fill="#DC2626", font=get_font(14, bold=True))
    lines_wrong = [
        "if (birthYear <= 2000) {",
        "  let century = 20;",
        "} else {",
        "  let century = 21;",
        "}",
        "console.log(century); // ERROR!",
    ]
    for i, l in enumerate(lines_wrong):
        color = "#DC2626" if "ERROR" in l else "#374151"
        draw.text((70, wy + 32 + i * 20), l, fill=color, font=get_font(13))

    # Right approach
    draw_rounded_rect(draw, (480, wy, W - 40, wy + 160), "#D1FAE5", outline="#059669", radius=12, width=2)
    draw.text((500, wy + 10), "BENAR:", fill="#059669", font=get_font(14, bold=True))
    lines_right = [
        "let century;  // deklarasi luar!",
        "",
        "if (birthYear <= 2000) {",
        "  century = 20;  // reassign",
        "} else {",
        "  century = 21;  // reassign",
        "}",
        "console.log(century); // OK!",
    ]
    for i, l in enumerate(lines_right):
        color = "#059669" if "OK" in l else "#065F46" if "deklarasi luar" in l else "#374151"
        draw.text((510, wy + 28 + i * 16), l, fill=color, font=get_font(12))

    # Scope explanation
    sy = wy + 175
    draw_rounded_rect(draw, (40, sy, W - 40, sy + 130), "#EDE9FE", outline="#7C3AED", radius=12, width=2)
    draw.text((65, sy + 8), "KENAPA HARUS DI LUAR? (Konsep Scope)", fill="#5B21B6", font=get_font(15, bold=True))
    draw.text((65, sy + 32), "Variabel yang dibuat di DALAM kurung kurawal { } hanya hidup di dalamnya.", fill="#5B21B6", font=get_font(13))
    draw.text((65, sy + 52), "Keluar dari kurung kurawal = variabelnya hilang (seperti hantu!).", fill="#5B21B6", font=get_font(13))
    draw.text((65, sy + 72), "ANALOGI: Seperti kamu bikin pesan di botol di dalam kamar.", fill="#7C3AED", font=get_font(13))
    draw.text((65, sy + 90), "Kalau kamar dikunci, orang di luar tidak bisa baca pesanmu!", fill="#7C3AED", font=get_font(13))

    # Test results
    ty2 = sy + 145
    draw_rounded_rect(draw, (40, ty2, W - 40, ty2 + 30), "#3B82F6", radius=10)
    draw_text_center(draw, (40, ty2, W - 40, ty2 + 28), "Hasil Pengujian", get_font(15, bold=True), "#FFF")

    tests = [
        ("birthYear = 1991", "1991 <= 2000 = true", "century = 20 (Abad 20)"),
        ("birthYear = 2012", "2012 <= 2000 = false", "century = 21 (Abad 21)"),
    ]
    for i, (inp, cond, result) in enumerate(tests):
        ry2 = ty2 + 38 + i * 35
        bg = "#D1FAE5" if i == 0 else "#DBEAFE"
        draw_rounded_rect(draw, (45, ry2, W - 45, ry2 + 30), bg, outline="#E5E7EB", radius=8, width=1)
        draw.text((65, ry2 + 6), inp, fill="#1E3A5F", font=get_font(13))
        draw.text((280, ry2 + 6), cond, fill="#92400E", font=get_font(13))
        draw.text((530, ry2 + 6), result, fill="#059669", font=get_font(13, bold=True))

    img.save(os.path.join(OUTPUT_DIR, "10-century-example.jpg"), quality=92)
    print("Created: 10-century-example.jpg")


# ============================================================
# DIAGRAM 7: Ringkasan Lengkap if-else
# ============================================================
def create_ringkasan():
    W, H = 940, 780
    img = Image.new("RGB", (W, H), "#F8FAFC")
    draw = ImageDraw.Draw(img)

    # Title
    draw_rounded_rect(draw, (30, 20, W - 30, 65), "#1E3A5F", radius=12)
    draw_text_center(draw, (30, 22, W - 30, 63),
                     "Ringkasan: if-else Statement", get_font(24, bold=True), "#FFF")

    y = 80

    # Step 1
    draw_rounded_rect(draw, (40, y, W - 40, y + 70), "#DBEAFE", outline="#3B82F6", radius=12, width=2)
    draw.text((65, y + 8), "1. TULIS 'if' dan kondisi di dalam kurung ()", fill="#1E3A5F", font=get_font(15, bold=True))
    draw.text((65, y + 30), "if (kondisi) { ... }", fill="#059669", font=get_font(14))
    draw.text((65, y + 50), "Kondisi = kode yang menghasilkan true atau false", fill="#3B82F6", font=get_font(13))

    y += 80
    # Step 2
    draw_rounded_rect(draw, (40, y, W - 40, y + 70), "#D1FAE5", outline="#059669", radius=12, width=2)
    draw.text((65, y + 8), "2. Kalau TRUE, kode di dalam { } dijalankan", fill="#059669", font=get_font(15, bold=True))
    draw.text((65, y + 30), "Bisa 1 baris atau banyak baris — semua akan dieksekusi!", fill="#065F46", font=get_font(13))
    draw.text((65, y + 50), "ANALOGI: Seperti pintu yang terbuka kalau kuncinya cocok.", fill="#059669", font=get_font(13))

    y += 80
    # Step 3
    draw_rounded_rect(draw, (40, y, W - 40, y + 70), "#FEE2E2", outline="#EF4444", radius=12, width=2)
    draw.text((65, y + 8), "3. Kalau FALSE, kode di else { } yang dijalankan", fill="#DC2626", font=get_font(15, bold=True))
    draw.text((65, y + 30), "else block = jalan alternatif kalau kondisi salah.", fill="#991B1B", font=get_font(13))
    draw.text((65, y + 50), "ANALOGI: Seperti jalur detour kalau jalan utama ditutup.", fill="#DC2626", font=get_font(13))

    y += 80
    # Step 4
    draw_rounded_rect(draw, (40, y, W - 40, y + 50), "#FEF3C7", outline="#F59E0B", radius=12, width=2)
    draw.text((65, y + 8), "4. else block itu OPSIONAL (boleh ada, boleh tidak)", fill="#92400E", font=get_font(15, bold=True))
    draw.text((65, y + 30), "Kalau tidak ada else dan kondisi false, JavaScript cuma lanjut ke baris berikutnya.", fill="#B45309", font=get_font(13))

    y += 60
    # Template
    draw_rounded_rect(draw, (40, y, W - 40, y + 170), "#F0FDF4", outline="#059669", radius=12, width=2)
    draw.text((65, y + 10), "Template if-else:", fill="#059669", font=get_font(15, bold=True))

    template_lines = [
        ("if (kondisi) {", "#059669"),
        ("    // kode yang jalan kalau TRUE", "#9CA3AF"),
        ("} else {", "#DC2626"),
        ("    // kode yang jalan kalau FALSE", "#9CA3AF"),
        ("}", "#374151"),
        ("", ""),
        ("// Contoh:", "#1E3A5F"),
        ("if (age >= 18) {", "#059669"),
        ("    console.log('Boleh SIM!');", "#1E3A5F"),
        ("} else {", "#DC2626"),
        ("    const yearsLeft = 18 - age;", "#1E3A5F"),
        ("    console.log(`Tunggu ${yearsLeft} tahun`);", "#1E3A5F"),
        ("}", "#374151"),
    ]
    for i, (line, color) in enumerate(template_lines):
        if line:
            draw.text((90, y + 33 + i * 10), line, fill=color, font=get_font(10))

    y += 180
    # Important
    draw_rounded_rect(draw, (40, y, W - 40, y + 55), "#EDE9FE", outline="#7C3AED", radius=12, width=2)
    draw.text((65, y + 8), "PENTING: if-else adalah salah satu konsep TERPENTING dalam programming!", fill="#5B21B6", font=get_font(15, bold=True))
    draw.text((65, y + 32), " Hampir semua program butuh keputusan. Ini baru awal — nanti ada lagi else-if, switch, dll.", fill="#5B21B6", font=get_font(13))

    img.save(os.path.join(OUTPUT_DIR, "10-ringkasan-if-else.jpg"), quality=92)
    print("Created: 10-ringkasan-if-else.jpg")


# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    create_decision_analogy()
    create_comparison_operator()
    create_if_flowchart()
    create_if_else_flowchart()
    create_control_structure()
    create_century_example()
    create_ringkasan()
    print("\nAll diagrams generated!")
