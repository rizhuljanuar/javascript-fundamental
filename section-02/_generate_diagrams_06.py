#!/usr/bin/env python3
"""Generate educational diagrams for Variable Declarations (let, const, var) lesson."""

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

def draw_text_wrapped(draw, xy, text, font, fill="black", max_width=300):
    x, y = xy
    words = text.split(' ')
    lines = []
    current = ''
    for w in words:
        test = current + (' ' if current else '') + w
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] - bbox[0] > max_width:
            if current:
                lines.append(current)
            current = w
        else:
            current = test
    if current:
        lines.append(current)
    for line in lines:
        draw.text((x, y), line, fill=fill, font=font)
        bbox = draw.textbbox((0, 0), line, font=font)
        y += bbox[3] - bbox[1] + 4
    return y


# ============================================================
# DIAGRAM 1: Tiga Cara Deklarasi Variabel (Overview)
# ============================================================
def create_tiga_cara():
    W, H = 950, 520
    img = Image.new("RGB", (W, H), "#F0F4F8")
    draw = ImageDraw.Draw(img)
    title_font = get_font(26, bold=True)
    label_font = get_font(18, bold=True)
    desc_font = get_font(14)
    small_font = get_font(13)

    draw_text_center(draw, (0, 10, W, 50), "3 Cara Deklarasi Variabel di JavaScript", title_font, "#2D3748")

    # Three columns
    cols = [
        ("let", "#4299E1", "#EBF8FF", "Bisa diubah nanti", "Modern (ES6)", "Umur: 30 -> 31"),
        ("const", "#38A169", "#F0FFF4", "TIDAK bisa diubah", "Modern (ES6)", "Tahun lahir: 1991"),
        ("var", "#E53E3E", "#FFF5F5", "Bisa diubah (tp lama)", "Lama (sebelum ES6)", "JANGAN dipakai!"),
    ]

    col_w = 270
    gap = 20
    start_x = (W - (3 * col_w + 2 * gap)) // 2

    for i, (name, color, bg, desc, era, example) in enumerate(cols):
        x = start_x + i * (col_w + gap)
        y = 70

        # Card background
        draw_rounded_rect(draw, (x, y, x + col_w, y + 420), bg, outline=color, radius=15, width=3)

        # Keyword header
        draw_rounded_rect(draw, (x + 10, y + 10, x + col_w - 10, y + 55), color, radius=10)
        draw_text_center(draw, (x + 10, y + 13, x + col_w - 10, y + 53), name, get_font(24, bold=True), "#FFF")

        # Era badge
        draw_rounded_rect(draw, (x + 30, y + 70, x + col_w - 30, y + 100), color, radius=8)
        draw_text_center(draw, (x + 30, y + 73, x + col_w - 30, y + 98), era, get_font(13, bold=True), "#FFF")

        # Description
        draw_text_wrapped(draw, (x + 20, y + 120), desc, desc_font, "#2D3748", max_width=col_w - 40)

        # Divider
        draw.line([(x + 20, y + 160), (x + col_w - 20, y + 160)], fill=color, width=2)

        # Visual icon area
        if name == "let":
            # Box with arrow showing change
            bx, by = x + 50, y + 180
            draw_rounded_rect(draw, (bx, by, bx + 170, by + 50), "#BEE3F8", outline="#4299E1", radius=10, width=2)
            draw_text_center(draw, (bx, by + 5, bx + 170, by + 25), "30", get_font(18, bold=True), "#2B6CB0")
            draw_arrow(draw, (bx + 85, by + 50), (bx + 85, by + 80), fill="#4299E1", width=3)
            draw_rounded_rect(draw, (bx, by + 85, bx + 170, by + 135), "#BEE3F8", outline="#4299E1", radius=10, width=2)
            draw_text_center(draw, (bx, by + 90, bx + 170, by + 130), "31", get_font(18, bold=True), "#2B6CB0")

            # Label
            draw.text((bx + 50, by + 145), "Bisa berubah!", fill="#4299E1", font=get_font(13, bold=True))

        elif name == "const":
            # Box with lock
            bx, by = x + 50, y + 180
            draw_rounded_rect(draw, (bx, by, bx + 170, by + 50), "#C6F6D5", outline="#38A169", radius=10, width=2)
            draw_text_center(draw, (bx, by + 5, bx + 170, by + 25), "1991", get_font(18, bold=True), "#276749")

            # Lock icon
            lx, ly = bx + 145, by + 45
            draw.rounded_rectangle((lx, ly + 8, lx + 20, ly + 22), radius=3, fill="#38A169")
            draw.arc((lx + 3, ly - 2, lx + 17, ly + 12), 0, 180, fill="#38A169", width=3)

            # X mark for change attempt
            draw.text((bx + 15, by + 70), "1990? ", fill="#E53E3E", font=get_font(15, bold=True))
            # X symbol
            cx, cy = bx + 85, by + 75
            draw.line([(cx, cy), (cx + 15, cy + 15)], fill="#E53E3E", width=4)
            draw.line([(cx + 15, cy), (cx, cy + 15)], fill="#E53E3E", width=4)
            draw.text((bx + 105, by + 70), "ERROR!", fill="#E53E3E", font=get_font(13, bold=True))

            draw.text((bx + 35, by + 100), "Tidak bisa diubah!", fill="#38A169", font=get_font(13, bold=True))

        elif name == "var":
            # Box with warning
            bx, by = x + 50, y + 180
            draw_rounded_rect(draw, (bx, by, bx + 170, by + 50), "#FED7D7", outline="#E53E3E", radius=10, width=2)
            draw_text_center(draw, (bx, by + 5, bx + 170, by + 25), "programmer", get_font(16, bold=True), "#9B2C2C")

            # Warning triangle
            wx, wy = bx + 75, by + 70
            draw.polygon([(wx, wy), (wx - 20, wy + 35), (wx + 20, wy + 35)], fill="#E53E3E")
            draw_text_center(draw, (wx - 8, wy + 8, wx + 8, wy + 28), "!", get_font(16, bold=True), "#FFF")

            draw.text((bx + 15, by + 115), "Jangan dipakai!", fill="#E53E3E", font=get_font(13, bold=True))
            draw.text((bx + 5, by + 135), "Masalah di bawah", fill="#E53E3E", font=get_font(12))
            draw.text((bx + 5, by + 150), "permukaan!", fill="#E53E3E", font=get_font(12))

        # Example code
        draw.line([(x + 20, y + 360), (x + col_w - 20, y + 360)], fill=color, width=1)
        draw.text((x + 20, y + 370), "Contoh:", fill="#718096", font=get_font(12, bold=True))
        draw.text((x + 20, y + 390), example, fill="#4A5568", font=get_font(13))

    # Bottom recommendation
    draw_rounded_rect(draw, (100, H - 50, W - 100, H - 10), "#2D3748", radius=10)
    draw_text_center(draw, (100, H - 48, W - 100, H - 12), "REKOMENDASI: Gunakan const secara default, let hanya jika perlu diubah", get_font(15, bold=True), "#FFF")

    img.save(os.path.join(OUTPUT_DIR, "06-tiga-cara-deklarasi.jpg"), quality=90)
    print("Created: 06-tiga-cara-deklarasi.jpg")


# ============================================================
# DIAGRAM 2: let - Variabel yang Bisa Diubah (Mutable)
# ============================================================
def create_let_mutable():
    W, H = 900, 580
    img = Image.new("RGB", (W, H), "#EBF8FF")
    draw = ImageDraw.Draw(img)
    title_font = get_font(26, bold=True)
    header_font = get_font(18, bold=True)
    code_font = get_font(14)
    label_font = get_font(16)
    small_font = get_font(13)

    draw_rounded_rect(draw, (20, 15, W - 20, 55), "#2B6CB0", radius=12)
    draw_text_center(draw, (20, 18, W - 20, 52), "let = Variabel yang BISA Diubah (Mutable)", title_font, "#FFF")

    # Analogi section
    draw_rounded_rect(draw, (40, 70, W - 40, 170), "#BEE3F8", outline="#4299E1", radius=12, width=2)
    draw.text((60, 78), "ANALOGI:", fill="#2B6CB0", font=get_font(16, bold=True))
    draw.text((60, 100), "Bayangkan 'let' itu seperti PAPAN TULIS.", fill="#2D3748", font=get_font(15))
    draw.text((60, 122), "Kamu bisa tulis sesuatu, lalu hapus dan tulis lagi.", fill="#2D3748", font=get_font(15))
    draw.text((60, 144), "Isinya bisa BERUBAH kapan saja selama program jalan.", fill="#2D3748", font=get_font(15))

    # Timeline: age changes
    draw_rounded_rect(draw, (40, 185, W - 40, 370), "#FFF", outline="#4299E1", radius=12, width=2)
    draw.text((60, 195), "Contoh: Umur Seseorang", fill="#2B6CB0", font=header_font)

    # Step 1
    bx1, by1 = 70, 230
    draw_rounded_rect(draw, (bx1, by1, bx1 + 200, by1 + 70), "#DBEAFE", outline="#3B82F6", radius=10, width=2)
    draw.text((bx1 + 10, by1 + 5), "let age = 30;", fill="#1E40AF", font=get_font(14, bold=True))
    draw.text((bx1 + 10, by1 + 30), "Umur = 30 tahun", fill="#3B82F6", font=small_font)
    draw.text((bx1 + 10, by1 + 48), "Awal program", fill="#6B7280", font=get_font(11))

    # Arrow
    draw_arrow(draw, (270, by1 + 35), (350, by1 + 35), fill="#4299E1", width=3)
    draw.text((290, by1 + 15), "Setahun", fill="#4299E1", font=get_font(11, bold=True))
    draw.text((290, by1 + 40), "kemudian", fill="#4299E1", font=get_font(11))

    # Step 2
    bx2 = 370
    draw_rounded_rect(draw, (bx2, by1, bx2 + 200, by1 + 70), "#DBEAFE", outline="#3B82F6", radius=10, width=2)
    draw.text((bx2 + 10, by1 + 5), "age = 31;", fill="#1E40AF", font=get_font(14, bold=True))
    draw.text((bx2 + 10, by1 + 30), "Umur = 31 tahun", fill="#3B82F6", font=small_font)
    draw.text((bx2 + 10, by1 + 48), "Variabel berubah!", fill="#16A34A", font=get_font(11, bold=True))

    # Reassign / mutate label
    draw_rounded_rect(draw, (610, 240, 840, 295), "#FEF3C7", outline="#D97706", radius=8)
    draw_text_center(draw, (610, 245, 840, 268), "Istilah: REASSIGN", get_font(13, bold=True), "#92400E")
    draw_text_center(draw, (610, 270, 840, 293), "atau MUTATE", get_font(13, bold=True), "#92400E")

    # Empty variable case
    draw_rounded_rect(draw, (60, 320, W - 60, 365), "#EFF6FF", outline="#93C5FD", radius=8, width=1)
    draw.text((80, 330), "Kasus khusus: ", fill="#2B6CB0", font=get_font(13, bold=True))
    draw.text((210, 330), "let year;  // Kotak kosong dulu, diisi nanti", fill="#4B5563", font=get_font(13))

    # Key points
    draw_rounded_rect(draw, (40, 385, W - 40, 560), "#FFF", outline="#38A169", radius=12, width=2)
    draw.text((60, 395), "POIN PENTING tentang let:", fill="#276749", font=header_font)

    points = [
        "1. Bisa di-REASSIGN (isi ulang) kapan saja",
        "2. Bisa deklarasi kosong dulu, diisi nanti",
        "3. Gunakan let hanya kalau yakin nilainya perlu berubah",
        "4. Istilah 'mutate' = mengubah isi variabel",
    ]
    for i, pt in enumerate(points):
        draw.text((80, 425 + i * 30), pt, fill="#2D3748", font=label_font)

    img.save(os.path.join(OUTPUT_DIR, "06-let-mutable.jpg"), quality=90)
    print("Created: 06-let-mutable.jpg")


# ============================================================
# DIAGRAM 3: const - Variabel yang Tidak Bisa Diubah (Immutable)
# ============================================================
def create_const_immutable():
    W, H = 900, 620
    img = Image.new("RGB", (W, H), "#F0FFF4")
    draw = ImageDraw.Draw(img)
    title_font = get_font(26, bold=True)
    header_font = get_font(18, bold=True)
    label_font = get_font(16)
    small_font = get_font(13)

    draw_rounded_rect(draw, (20, 15, W - 20, 55), "#276749", radius=12)
    draw_text_center(draw, (20, 18, W - 20, 52), "const = Variabel yang TIDAK BISA Diubah (Immutable)", title_font, "#FFF")

    # Analogi section
    draw_rounded_rect(draw, (40, 70, W - 40, 170), "#C6F6D5", outline="#38A169", radius=12, width=2)
    draw.text((60, 78), "ANALOGI:", fill="#276749", font=get_font(16, bold=True))
    draw.text((60, 100), "Bayangkan 'const' itu seperti BATU PRASASTI.", fill="#2D3748", font=get_font(15))
    draw.text((60, 122), "Sekali diukir, TIDAK BISA dihapus atau diubah lagi.", fill="#2D3748", font=get_font(15))
    draw.text((60, 144), "Aman dan terjamin - nilainya tetap selamanya.", fill="#2D3748", font=get_font(15))

    # Example: birthYear
    draw_rounded_rect(draw, (40, 185, W - 40, 350), "#FFF", outline="#38A169", radius=12, width=2)
    draw.text((60, 195), "Contoh: Tahun Lahir", fill="#276749", font=header_font)

    # Birth year box with lock
    bx, by = 70, 230
    draw_rounded_rect(draw, (bx, by, bx + 250, by + 80), "#D1FAE5", outline="#059669", radius=10, width=3)
    draw.text((bx + 15, by + 10), "const birthYear = 1991;", fill="#065F46", font=get_font(15, bold=True))
    draw.text((bx + 15, by + 35), "Tahun lahir = 1991", fill="#059669", font=get_font(13))

    # Lock icon on box
    lx, ly = bx + 215, by + 8
    draw.rounded_rectangle((lx, ly + 10, lx + 22, ly + 26), radius=4, fill="#059669")
    draw.arc((lx + 4, ly, lx + 18, ly + 14), 0, 180, fill="#059669", width=3)

    # Attempt to change - ERROR
    draw_arrow(draw, (bx + 125, by + 80), (bx + 125, by + 120), fill="#DC2626", width=2)

    # Error box
    ex, ey = bx, by + 125
    draw_rounded_rect(draw, (ex, ey, ex + 380, ey + 75), "#FEE2E2", outline="#DC2626", radius=10, width=2)
    draw.text((ex + 15, ey + 8), "birthYear = 1990;", fill="#991B1B", font=get_font(14, bold=True))
    draw.text((ex + 15, ey + 30), "TypeError: Assignment to constant variable", fill="#DC2626", font=get_font(12, bold=True))
    draw.text((ex + 15, ey + 50), "ERROR! Tidak boleh diubah!", fill="#DC2626", font=get_font(12))

    # X marks the spot
    cx, cy = ex + 340, ey + 25
    draw.line([(cx, cy), (cx + 18, cy + 18)], fill="#DC2626", width=4)
    draw.line([(cx + 18, cy), (cx, cy + 18)], fill="#DC2626", width=4)

    # Empty const error
    draw_rounded_rect(draw, (40, 365, W - 40, 440), "#FFF", outline="#D97706", radius=12, width=2)
    draw.text((60, 375), "Juga TIDAK BOLEH kosong:", fill="#92400E", font=get_font(15, bold=True))

    draw_rounded_rect(draw, (60, 400, 420, 432), "#FEF3C7", outline="#D97706", radius=6, width=1)
    draw.text((70, 407), "const year;  // ERROR!", fill="#92400E", font=get_font(13, bold=True))

    draw_rounded_rect(draw, (440, 400, 850, 432), "#FEF3C7", outline="#D97706", radius=6, width=1)
    draw.text((450, 407), "Harus ada nilai awal: const year = 1991;", fill="#92400E", font=get_font(13))

    # Key points
    draw_rounded_rect(draw, (40, 455, W - 40, 600), "#FFF", outline="#38A169", radius=12, width=2)
    draw.text((60, 465), "POIN PENTING tentang const:", fill="#276749", font=header_font)

    points = [
        "1. TIDAK BISA di-reassign (diisi ulang) - ERROR kalau dipaksakan",
        "2. TIDAK BOLEH kosong - harus ada nilai awal saat dibuat",
        "3. Istilah: 'immutable' = tidak bisa diubah",
        "4. BEST PRACTICE: Pakai const SEBAGAI DEFAULT!",
    ]
    for i, pt in enumerate(points):
        color = "#276749" if i < 3 else "#2B6CB0"
        draw.text((80, 498 + i * 25), pt, fill=color, font=label_font)

    img.save(os.path.join(OUTPUT_DIR, "06-const-immutable.jpg"), quality=90)
    print("Created: 06-const-immutable.jpg")


# ============================================================
# DIAGRAM 4: var - Cara Lama (Jangan Dipakai!)
# ============================================================
def create_var_legacy():
    W, H = 900, 550
    img = Image.new("RGB", (W, H), "#FFF5F5")
    draw = ImageDraw.Draw(img)
    title_font = get_font(26, bold=True)
    header_font = get_font(18, bold=True)
    label_font = get_font(16)
    small_font = get_font(13)

    draw_rounded_rect(draw, (20, 15, W - 20, 55), "#991B1B", radius=12)
    draw_text_center(draw, (20, 18, W - 20, 52), "var = Cara LAMA (Sebaiknya JANGAN Dipakai!)", title_font, "#FFF")

    # Warning banner
    draw_rounded_rect(draw, (40, 70, W - 40, 140), "#FEE2E2", outline="#DC2626", radius=12, width=3)
    # Warning triangle
    wx, wy = 70, 85
    draw.polygon([(wx, wy), (wx - 20, wy + 35), (wx + 20, wy + 35)], fill="#DC2626")
    draw_text_center(draw, (wx - 8, wy + 8, wx + 8, wy + 28), "!", get_font(16, bold=True), "#FFF")

    draw.text((110, 82), "var itu cara LAMA (sebelum ES6 tahun 2015)", fill="#991B1B", font=get_font(15, bold=True))
    draw.text((110, 105), "Di luar tampak mirip let, tapi di dalam sangat BERBEDA!", fill="#991B1B", font=get_font(14))

    # Surface vs Below surface comparison
    draw_rounded_rect(draw, (40, 155, 440, 340), "#FFF", outline="#9CA3AF", radius=12, width=2)
    draw_rounded_rect(draw, (45, 160, 435, 195), "#6B7280", radius=8)
    draw_text_center(draw, (45, 162, 435, 193), "DI PERMUKAAN (Tampak Sama)", get_font(14, bold=True), "#FFF")

    draw.text((60, 210), "var job = 'programmer';", fill="#4B5563", font=get_font(14, bold=True))
    draw.text((60, 235), "job = 'teacher';", fill="#4B5563", font=get_font(14, bold=True))
    draw.text((60, 265), "Bisa diubah seperti let!", fill="#16A34A", font=get_font(13, bold=True))
    draw.text((60, 290), "Tidak error saat dijalankan", fill="#6B7280", font=get_font(12))

    draw_rounded_rect(draw, (460, 155, W - 40, 340), "#FFF", outline="#DC2626", radius=12, width=3)
    draw_rounded_rect(draw, (465, 160, W - 45, 195), "#DC2626", radius=8)
    draw_text_center(draw, (465, 162, W - 45, 193), "DI DALAM (Sangat Berbeda!)", get_font(14, bold=True), "#FFF")

    draw.text((480, 210), "var = function-scoped", fill="#991B1B", font=get_font(14, bold=True))
    draw.text((480, 235), "let = block-scoped", fill="#2B6CB0", font=get_font(14, bold=True))
    draw.text((480, 265), "Perbedaan ini SANGAT PENTING!", fill="#DC2626", font=get_font(13, bold=True))
    draw.text((480, 290), "Dibahas detail di Section 7", fill="#6B7280", font=get_font(12))

    # Analogy
    draw_rounded_rect(draw, (40, 355, W - 40, 435), "#FEF3C7", outline="#D97706", radius=12, width=2)
    draw.text((60, 365), "ANALOGI:", fill="#92400E", font=get_font(16, bold=True))
    draw.text((60, 390), "Bayangkan 'var' itu seperti handphone jadul. Memang bisa dipakai", fill="#2D3748", font=get_font(14))
    draw.text((60, 412), "telepon dan SMS, tapi tidak ada fitur keamanan modern.", fill="#2D3748", font=get_font(14))

    # Verdict
    draw_rounded_rect(draw, (150, 455, W - 150, 530), "#991B1B", radius=15)
    draw_text_center(draw, (150, 465, W - 150, 495), "KESIMPULAN", get_font(18, bold=True), "#FFF")
    draw_text_center(draw, (150, 498, W - 150, 525), "JANGAN PERNAH pakai var!", get_font(16, bold=True), "#FEE2E2")

    img.save(os.path.join(OUTPUT_DIR, "06-var-legacy.jpg"), quality=90)
    print("Created: 06-var-legacy.jpg")


# ============================================================
# DIAGRAM 5: Undeclared Variables (Tanpa Keyword)
# ============================================================
def create_undeclared():
    W, H = 900, 480
    img = Image.new("RGB", (W, H), "#FFF7ED")
    draw = ImageDraw.Draw(img)
    title_font = get_font(24, bold=True)
    header_font = get_font(18, bold=True)
    label_font = get_font(15)
    small_font = get_font(13)

    draw_rounded_rect(draw, (20, 15, W - 20, 55), "#9A3412", radius=12)
    draw_text_center(draw, (20, 18, W - 20, 52), "Variabel Tanpa Keyword = IDE BURUK!", title_font, "#FFF")

    # The bad code
    draw_rounded_rect(draw, (40, 70, W - 40, 200), "#FFF", outline="#9A3412", radius=12, width=2)
    draw.text((60, 80), "Kode yang BERISIKO:", fill="#9A3412", font=get_font(15, bold=True))

    draw_rounded_rect(draw, (70, 110, W - 70, 155), "#FEF3C7", outline="#D97706", radius=8, width=1)
    draw.text((90, 118), "lastName = 'Schmedtmann';", fill="#92400E", font=get_font(16, bold=True))
    draw.text((90, 140), "// Tanpa let, const, atau var!", fill="#D97706", font=get_font(12))

    draw.text((60, 170), "Memang bisa jalan... tapi JANGAN!", fill="#DC2626", font=get_font(14, bold=True))

    # Why it's bad
    draw_rounded_rect(draw, (40, 215, W - 40, 380), "#FFF", outline="#DC2626", radius=12, width=2)
    draw.text((60, 225), "Kenapa Buruk?", fill="#DC2626", font=header_font)

    reasons = [
        ("Tidak bikin variabel di scope saat ini", "#9A3412"),
        ("Malah bikin property di GLOBAL OBJECT", "#DC2626"),
        ("Bisa bikin bug yang susah dicari", "#DC2626"),
        ("Bisa bentrok dengan variabel lain", "#DC2626"),
    ]
    for i, (reason, color) in enumerate(reasons):
        y = 260 + i * 28
        draw.text((80, y), f"  {i + 1}. {reason}", fill=color, font=label_font)

    # Analogy
    draw_rounded_rect(draw, (40, 395, W - 40, 470), "#FEF3C7", outline="#D97706", radius=12, width=2)
    draw.text((60, 405), "ANALOGI:", fill="#92400E", font=get_font(15, bold=True))
    draw.text((60, 430), "Seperti menaruh barang di halaman rumah ORANG LAIN", fill="#2D3748", font=get_font(14))
    draw.text((60, 452), "tanpa izin. Memang bisa, tapi bisa bikin masalah besar!", fill="#2D3748", font=get_font(14))

    img.save(os.path.join(OUTPUT_DIR, "06-undeclared-variable.jpg"), quality=90)
    print("Created: 06-undeclared-variable.jpg")


# ============================================================
# DIAGRAM 6: Ringkasan & Best Practice
# ============================================================
def create_ringkasan():
    W, H = 900, 650
    img = Image.new("RGB", (W, H), "#F0F4F8")
    draw = ImageDraw.Draw(img)
    title_font = get_font(26, bold=True)
    header_font = get_font(18, bold=True)
    label_font = get_font(15)
    small_font = get_font(13)

    draw_rounded_rect(draw, (20, 15, W - 20, 55), "#2D3748", radius=12)
    draw_text_center(draw, (20, 18, W - 20, 52), "Ringkasan: let vs const vs var", title_font, "#FFF")

    # Comparison table
    draw_rounded_rect(draw, (40, 70, W - 40, 370), "#FFF", outline="#4A5568", radius=12, width=2)

    # Table header
    draw_rounded_rect(draw, (45, 75, W - 45, 110), "#4A5568", radius=8)
    headers = [("Fitur", 60), ("let", 300), ("const", 500), ("var", 720)]
    for name, x in headers:
        draw.text((x, 82), name, fill="#FFF", font=get_font(14, bold=True))

    rows = [
        ("Bisa di-reassign?", "YA", "TIDAK", "YA"),
        ("Bisa kosong?", "YA", "TIDAK", "YA"),
        ("Tahun muncul", "ES6 (2015)", "ES6 (2015)", "Sejak awal"),
        ("Scope", "Block-scoped", "Block-scoped", "Function-scoped"),
        ("Status", "AMAN dipakai", "AMAN dipakai", "JANGAN dipakai!"),
    ]

    for i, (fitur, let_val, const_val, var_val) in enumerate(rows):
        y = 120 + i * 48
        bg = "#F7FAFC" if i % 2 == 0 else "#FFF"
        draw_rounded_rect(draw, (50, y, W - 50, y + 44), bg, radius=6)
        draw.text((60, y + 12), fitur, fill="#2D3748", font=get_font(13, bold=True))

        # let value
        let_color = "#2B6CB0"
        draw.text((300, y + 12), let_val, fill=let_color, font=get_font(13, bold=True))

        # const value
        const_color = "#276749"
        draw.text((500, y + 12), const_val, fill=const_color, font=get_font(13, bold=True))

        # var value
        var_color = "#DC2626" if "JANGAN" in var_val else "#991B1B"
        draw.text((720, y + 12), var_val, fill=var_color, font=get_font(13, bold=True))

    # Decision flowchart
    draw_rounded_rect(draw, (40, 385, W - 40, 570), "#FFF", outline="#38A169", radius=12, width=2)
    draw.text((60, 395), "Cara Memilih (Decision Guide):", fill="#276749", font=header_font)

    # Start
    draw_rounded_rect(draw, (200, 425, 700, 455), "#2D3748", radius=10)
    draw_text_center(draw, (200, 428, 700, 453), "Perlu bikin variabel baru?", get_font(14, bold=True), "#FFF")

    # Question 1
    draw_arrow(draw, (350, 455), (350, 475), fill="#4A5568", width=2)
    draw_rounded_rect(draw, (220, 477, 480, 505), "#FEF3C7", outline="#D97706", radius=8, width=2)
    draw_text_center(draw, (220, 480, 480, 503), "Nilainya perlu berubah?", get_font(13, bold=True), "#92400E")

    # Yes branch
    draw_arrow(draw, (480, 491), (560, 491), fill="#4299E1", width=2)
    draw.text((510, 478), "YA", fill="#4299E1", font=get_font(12, bold=True))
    draw_rounded_rect(draw, (560, 475, 710, 507), "#BEE3F8", outline="#4299E1", radius=8, width=2)
    draw_text_center(draw, (560, 478, 710, 505), "Gunakan let", get_font(14, bold=True), "#2B6CB0")

    # No branch
    draw_arrow(draw, (350, 505), (350, 530), fill="#38A169", width=2)
    draw.text((330, 510), "TIDAK", fill="#38A169", font=get_font(12, bold=True))
    draw_rounded_rect(draw, (220, 530, 480, 562), "#C6F6D5", outline="#38A169", radius=8, width=2)
    draw_text_center(draw, (220, 533, 480, 560), "Gunakan const", get_font(14, bold=True), "#276749")

    # NEVER var
    draw_rounded_rect(draw, (600, 530, 840, 562), "#FEE2E2", outline="#DC2626", radius=8, width=2)
    draw_text_center(draw, (600, 533, 840, 560), "JANGAN pernah var!", get_font(14, bold=True), "#DC2626")

    # Golden rule
    draw_rounded_rect(draw, (80, 580, W - 80, 635), "#2D3748", radius=12)
    draw_text_center(draw, (80, 585, W - 80, 610), "ATURAN EMAS", get_font(16, bold=True), "#F6E05E")
    draw_text_center(draw, (80, 610, W - 80, 632), "const secara DEFAULT, let hanya kalau yakin perlu berubah", get_font(14, bold=True), "#FFF")

    img.save(os.path.join(OUTPUT_DIR, "06-ringkasan-variabel.jpg"), quality=90)
    print("Created: 06-ringkasan-variabel.jpg")


# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    create_tiga_cara()
    create_let_mutable()
    create_const_immutable()
    create_var_legacy()
    create_undeclared()
    create_ringkasan()
    print("\nSemua diagram berhasil dibuat!")
