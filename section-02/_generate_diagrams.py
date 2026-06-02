#!/usr/bin/env python3
"""Generate educational diagrams for JavaScript learning notes."""

from PIL import Image, ImageDraw, ImageFont
import os

OUTPUT_DIR = "/home/jackrizh/Documents/belajar-coding/javascript/fundamental/section-02"

def get_font(size=20, bold=False):
    paths = [
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/TTF/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_rounded_rect(draw, xy, fill, outline=None, radius=15):
    x0, y0, x1, y1 = xy
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=2)

def draw_arrow(draw, start, end, fill="black", width=3):
    draw.line([start, end], fill=fill, width=width)
    # arrowhead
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
# DIAGRAM 1: Hubungan HTML dan JavaScript
# ============================================================
def create_html_js_hubungan():
    W, H = 900, 500
    img = Image.new("RGB", (W, H), "#F0F4F8")
    draw = ImageDraw.Draw(img)
    title_font = get_font(26, bold=True)
    label_font = get_font(20)
    small_font = get_font(16)
    emoji_font = get_font(40)
    
    # Title
    draw_text_center(draw, (0, 10, W, 50), "Hubungan HTML dan JavaScript", title_font, "#2D3748")
    
    # HTML box (body)
    draw_rounded_rect(draw, (50, 80, 420, 420), "#FED7D7", outline="#E53E3E", radius=20)
    draw_text_center(draw, (50, 90, 420, 130), "HTML", title_font, "#E53E3E")
    draw_text_center(draw, (50, 135, 420, 165), "= TUBUH (Tampilan)", small_font, "#E53E3E")
    
    # HTML content
    draw_rounded_rect(draw, (80, 180, 390, 400), "#FFF5F5", outline="#FEB2B2", radius=10)
    items = ["Judul halaman", "Paragraf teks", "Gambar", "Tombol", "Form input", "Link navigasi"]
    for i, item in enumerate(items):
        draw_rounded_rect(draw, (100, 190 + i*33, 370, 218 + i*33), "#FFF", outline="#FEB2B2", radius=5)
        draw_text_center(draw, (100, 190 + i*33, 370, 218 + i*33), item, small_font, "#C53030")
    
    # JS box (brain)
    draw_rounded_rect(draw, (480, 80, 850, 420), "#C6F6D5", outline="#38A169", radius=20)
    draw_text_center(draw, (480, 90, 850, 130), "JavaScript", title_font, "#38A169")
    draw_text_center(draw, (480, 135, 850, 165), "= OTAK (Logika)", small_font, "#38A169")
    
    # JS content
    draw_rounded_rect(draw, (510, 180, 820, 400), "#F0FFF4", outline="#9AE6B4", radius=10)
    js_items = ["Hitung matematika", "Validasi form", "Animasi halaman", "Ambil data server", "Respon klik tombol", "Buat popup alert"]
    for i, item in enumerate(js_items):
        draw_rounded_rect(draw, (530, 190 + i*33, 800, 218 + i*33), "#FFF", outline="#9AE6B4", radius=5)
        draw_text_center(draw, (530, 190 + i*33, 800, 218 + i*33), item, small_font, "#276749")
    
    # Arrow between
    draw_arrow(draw, (415, 250), (485, 250), fill="#4A5568", width=4)
    draw_arrow(draw, (485, 280), (415, 280), fill="#4A5568", width=4)
    draw.text((422, 240), "Bekerja", fill="#4A5568", font=small_font)
    draw.text((420, 260), "Bersama", fill="#4A5568", font=small_font)
    
    # Bottom note
    draw_rounded_rect(draw, (150, 440, 750, 485), "#EBF8FF", outline="#4299E1", radius=10)
    draw_text_center(draw, (150, 445, 750, 485), "HTML + JavaScript = Website yang Interaktif!", label_font, "#2B6CB0")
    
    img.save(os.path.join(OUTPUT_DIR, "03-html-js-hubungan.jpg"), quality=90)
    print("Created: 03-html-js-hubungan.jpg")


# ============================================================
# DIAGRAM 2: Inline Script di HTML
# ============================================================
def create_inline_script():
    W, H = 900, 550
    img = Image.new("RGB", (W, H), "#FAF5FF")
    draw = ImageDraw.Draw(img)
    title_font = get_font(26, bold=True)
    label_font = get_font(20)
    code_font = get_font(17)
    small_font = get_font(15)
    
    # Title
    draw_text_center(draw, (0, 10, W, 50), "Inline Script: JavaScript di Dalam HTML", title_font, "#553C9A")
    
    # HTML file representation
    draw_rounded_rect(draw, (40, 65, 860, 530), "#E9D8FD", outline="#805AD5", radius=15)
    draw_text_center(draw, (40, 70, 860, 100), "index.html", label_font, "#553C9A")
    
    # Code lines
    lines = [
        ("<!DOCTYPE html>", "#718096"),
        ("<html>", "#718096"),
        ("  <head>", "#718096"),
        ("    <title>My Page</title>", "#718096"),
        ("  </head>", "#718096"),
        ("  <body>", "#718096"),
        ("    <h1>Hello World</h1>", "#2D3748"),
        ("", "#000"),
        ("    <script>                    <-- Mulai JS", "#D69E2E"),
        ("      let js = 'amazing';", "#38A169"),
        ("      if (js === 'amazing') {", "#38A169"),
        ("        alert('JavaScript is fun');", "#E53E3E"),
        ("      }", "#38A169"),
        ("    </script>                   <-- Akhir JS", "#D69E2E"),
        ("", "#000"),
        ("  </body>", "#718096"),
        ("</html>", "#718096"),
    ]
    
    y_start = 110
    for i, (line, color) in enumerate(lines):
        draw.text((70, y_start + i * 24), line, fill=color, font=code_font)
    
    # Annotation: pros & cons
    draw_rounded_rect(draw, (500, 430, 840, 520), "#FFF", outline="#805AD5", radius=10)
    draw.text((515, 435), "Kelebihan:", fill="#38A169", font=get_font(17, bold=True))
    draw.text((515, 458), "+ Tidak perlu file terpisah", fill="#38A169", font=small_font)
    draw.text((515, 480), "Kekurangan:", fill="#E53E3E", font=get_font(17, bold=True))
    draw.text((515, 503), "- Kode bercampur, sulit di-maintain", fill="#E53E3E", font=small_font)
    
    # Arrow pointing to script area
    draw_rounded_rect(draw, (500, 200, 840, 310), "#FFF5F5", outline="#E53E3E", radius=10)
    draw.text((510, 205), "Kode JS ditulis", fill="#C53030", font=label_font)
    draw.text((510, 232), "LANGSUNG di HTML", fill="#C53030", font=get_font(22, bold=True))
    draw.text((510, 262), "= Inline Script", fill="#C53030", font=label_font)
    draw_arrow(draw, (500, 255), (465, 255), fill="#E53E3E", width=3)
    
    img.save(os.path.join(OUTPUT_DIR, "03-inline-script.jpg"), quality=90)
    print("Created: 03-inline-script.jpg")


# ============================================================
# DIAGRAM 3: console.log sebagai Jembatan
# ============================================================
def create_console_log_jembatan():
    W, H = 900, 500
    img = Image.new("RGB", (W, H), "#F0FFF4")
    draw = ImageDraw.Draw(img)
    title_font = get_font(26, bold=True)
    label_font = get_font(20)
    small_font = get_font(16)
    big_font = get_font(24, bold=True)
    
    # Title
    draw_text_center(draw, (0, 10, W, 50), "console.log() = Jembatan ke Console", title_font, "#2D3748")
    
    # VS Code side
    draw_rounded_rect(draw, (30, 70, 350, 350), "#E2E8F0", outline="#4A5568", radius=15)
    draw_text_center(draw, (30, 80, 350, 110), "VS Code", label_font, "#2D3748")
    draw_text_center(draw, (30, 115, 350, 140), "(File script.js)", small_font, "#718096")
    
    # Code block
    draw_rounded_rect(draw, (50, 150, 330, 310), "#1A202C", radius=10)
    draw.text((65, 160), "let js = 'amazing';", fill="#68D391", font=get_font(15))
    draw.text((65, 185), "if (js === 'amazing') {", fill="#68D391", font=get_font(15))
    draw.text((65, 210), "  alert('JS is fun');", fill="#F6AD55", font=get_font(15))
    draw.text((65, 235), "}", fill="#68D391", font=get_font(15))
    draw.text((65, 268), "console.log(", fill="#63B3ED", font=get_font(15))
    draw.text((65, 290), "  40 + 8 + 23 - 10", fill="#FC8181", font=get_font(15))
    draw.text((65, 310), ");", fill="#63B3ED", font=get_font(15))
    
    # Bridge / connection
    draw_rounded_rect(draw, (355, 130, 545, 280), "#FEFCBF", outline="#D69E2E", radius=15)
    draw_text_center(draw, (355, 140, 545, 170), "JEMBATAN", big_font, "#D69E2E")
    draw_text_center(draw, (355, 180, 545, 220), "console.log()", get_font(22, bold=True), "#744210")
    draw_text_center(draw, (355, 230, 545, 260), "\"Teriakkan hasilnya", small_font, "#744210")
    draw_text_center(draw, (355, 250, 545, 280), "ke console!\"", small_font, "#744210")
    
    draw_arrow(draw, (345, 205), (375, 205), fill="#D69E2E", width=4)
    draw_arrow(draw, (525, 205), (555, 205), fill="#D69E2E", width=4)
    
    # Browser side
    draw_rounded_rect(draw, (550, 70, 870, 350), "#C6F6D5", outline="#38A169", radius=15)
    draw_text_center(draw, (550, 80, 870, 110), "Browser Console", label_font, "#276749")
    draw_text_center(draw, (550, 115, 870, 140), "(F12 > Console)", small_font, "#4A5568")
    
    # Console output
    draw_rounded_rect(draw, (570, 150, 850, 310), "#1A202C", radius=10)
    draw.text((585, 158), ">", fill="#48BB78", font=get_font(16, bold=True))
    draw.text((600, 158), "index.html:31", fill="#A0AEC0", font=get_font(14))
    draw.text((585, 185), "61", fill="#68D391", font=get_font(30, bold=True))
    draw.text((585, 240), "// Hasil dari:", fill="#A0AEC0", font=get_font(14))
    draw.text((585, 262), "// 40 + 8 + 23 - 10 = 61", fill="#A0AEC0", font=get_font(14))
    draw.text((585, 288), "// muncul di console!", fill="#A0AEC0", font=get_font(14))
    
    # Bottom comparison box
    draw_rounded_rect(draw, (30, 370, 870, 485), "#EBF8FF", outline="#4299E1", radius=15)
    
    # Without console.log
    draw_rounded_rect(draw, (50, 385, 430, 475), "#FFF5F5", outline="#FEB2B2", radius=10)
    draw_text_center(draw, (50, 390, 430, 415), "TANPA console.log()", small_font, "#E53E3E")
    draw_text_center(draw, (50, 420, 430, 470), "Hasil KODE HILANG\nTidak kelihatan!", small_font, "#C53030")
    
    # With console.log
    draw_rounded_rect(draw, (470, 385, 850, 475), "#F0FFF4", outline="#9AE6B4", radius=10)
    draw_text_center(draw, (470, 390, 850, 415), "PAKAI console.log()", small_font, "#38A169")
    draw_text_center(draw, (470, 420, 850, 470), "Hasil KODE MUNCUL\nTerlihat di console!", small_font, "#276749")
    
    img.save(os.path.join(OUTPUT_DIR, "03-console-log-jembatan.jpg"), quality=90)
    print("Created: 03-console-log-jembatan.jpg")


# ============================================================
# DIAGRAM 4: External Script vs Inline Script
# ============================================================
def create_external_script():
    W, H = 950, 550
    img = Image.new("RGB", (W, H), "#FFF5F7")
    draw = ImageDraw.Draw(img)
    title_font = get_font(24, bold=True)
    label_font = get_font(18)
    code_font = get_font(15)
    small_font = get_font(14)
    big_font = get_font(20, bold=True)
    
    # Title
    draw_text_center(draw, (0, 10, W, 45), "Inline Script vs External Script", title_font, "#97266D")
    
    # === LEFT: Inline (BAD) ===
    draw_rounded_rect(draw, (20, 55, 460, 535), "#FFF5F5", outline="#E53E3E", radius=15)
    draw_text_center(draw, (20, 60, 460, 90), "INLINE SCRIPT", label_font, "#E53E3E")
    draw_text_center(draw, (20, 88, 460, 108), "(Bercampur aduk)", small_font, "#E53E3E")
    
    # Mixed file
    draw_rounded_rect(draw, (35, 115, 445, 430), "#FFF", outline="#FEB2B2", radius=10)
    draw_text_center(draw, (35, 118, 445, 142), "index.html (CAMPUR)", code_font, "#C53030")
    
    inline_lines = [
        "<!DOCTYPE html>",
        "<html>",
        "<body>",
        "  <h1>Hello</h1>",
        "  <p>Some text</p>",
        "",
        "  <script>",
        "    let x = 10;",
        "    let y = 20;",
        "    if (x < y) {",
        "      alert('yes!');",
        "    }",
        "    console.log(x+y);",
        "  </script>",
        "",
        "  <p>More text</p>",
        "</body>",
        "</html>",
    ]
    for i, line in enumerate(inline_lines):
        color = "#38A169" if "let " in line or "if " in line or "alert" in line or "console" in line or "}" in line or "script" in line else "#4A5568"
        if line == "":
            continue
        draw.text((50, 145 + i*16), line, fill=color, font=get_font(13))
    
    # Red X mark
    draw_rounded_rect(draw, (130, 440, 350, 480), "#FED7D7", outline="#E53E3E", radius=10)
    draw_text_center(draw, (130, 445, 350, 475), "Kurang Rapi!", label_font, "#C53030")
    
    draw_rounded_rect(draw, (100, 488, 380, 525), "#FFF5F5", outline="#E53E3E", radius=10)
    draw.text((110, 493), "Sulit maintain", fill="#C53030", font=small_font)
    
    # === RIGHT: External (GOOD) ===
    draw_rounded_rect(draw, (490, 55, 930, 535), "#F0FFF4", outline="#38A169", radius=15)
    draw_text_center(draw, (490, 60, 930, 90), "EXTERNAL SCRIPT", label_font, "#38A169")
    draw_text_center(draw, (490, 88, 930, 108), "(Terpisah & Rapi)", small_font, "#38A169")
    
    # HTML file
    draw_rounded_rect(draw, (505, 115, 715, 290), "#FFF", outline="#9AE6B4", radius=10)
    draw_text_center(draw, (505, 118, 715, 142), "index.html", code_font, "#276749")
    
    html_lines = [
        "<!DOCTYPE html>",
        "<html>",
        "<body>",
        "  <h1>Hello</h1>",
        "  <p>Some text</p>",
        "  <p>More text</p>",
        "",
        "  <script src=\"script.js\">",
        "  </script>",
        "</body>",
        "</html>",
    ]
    for i, line in enumerate(html_lines):
        draw.text((518, 148 + i*14), line, fill="#2D3748", font=get_font(12))
    
    # JS file
    draw_rounded_rect(draw, (720, 115, 920, 290), "#FFF", outline="#9AE6B4", radius=10)
    draw_text_center(draw, (720, 118, 920, 142), "script.js", code_font, "#276749")
    
    js_lines = [
        "let x = 10;",
        "let y = 20;",
        "",
        "if (x < y) {",
        "  alert('yes!');",
        "}",
        "console.log(x+y);",
    ]
    for i, line in enumerate(js_lines):
        draw.text((733, 148 + i*18), line, fill="#38A169", font=get_font(13))
    
    # Link arrow
    draw_arrow(draw, (715, 200), (720, 200), fill="#D69E2E", width=3)
    
    # Green check
    draw_rounded_rect(draw, (600, 440, 830, 480), "#C6F6D5", outline="#38A169", radius=10)
    draw_text_center(draw, (600, 445, 830, 475), "Best Practice!", label_font, "#276749")
    
    draw_rounded_rect(draw, (555, 488, 870, 525), "#F0FFF4", outline="#38A169", radius=10)
    draw.text((565, 493), "Mudah maintain, rapi, terorganisir", fill="#276749", font=small_font)
    
    # VS icon in middle
    draw_rounded_rect(draw, (400, 300, 550, 420), "#FEFCBF", outline="#D69E2E", radius=15)
    draw_text_center(draw, (400, 310, 550, 345), "Separation", big_font, "#744210")
    draw_text_center(draw, (400, 345, 550, 375), "of", label_font, "#744210")
    draw_text_center(draw, (400, 370, 550, 410), "Concerns", big_font, "#744210")
    
    img.save(os.path.join(OUTPUT_DIR, "03-external-script.jpg"), quality=90)
    print("Created: 03-external-script.jpg")


# ============================================================
# DIAGRAM 5: Struktur File yang Benar
# ============================================================
def create_struktur_file():
    W, H = 900, 600
    img = Image.new("RGB", (W, H), "#EBF8FF")
    draw = ImageDraw.Draw(img)
    title_font = get_font(24, bold=True)
    label_font = get_font(18)
    small_font = get_font(14)
    code_font = get_font(15)
    
    # Title
    draw_text_center(draw, (0, 10, W, 50), "Struktur File yang Benar", title_font, "#2B6CB0")
    
    # Folder tree
    draw_rounded_rect(draw, (50, 60, 500, 400), "#FFF", outline="#4299E1", radius=15)
    draw_text_center(draw, (50, 65, 500, 95), "File Explorer", label_font, "#2B6CB0")
    
    tree = [
        ("starter/", True, "#2D3748", 0),
        ("index.html", False, "#4299E1", 1),
        ("script.js", False, "#38A169", 1),
        ("style.css", False, "#D69E2E", 1),
    ]
    
    y = 110
    for name, is_folder, color, indent in tree:
        prefix = "  " * indent
        icon = "[Folder] " if is_folder else "  [File]   "
        draw.text((80, y), prefix + icon + name, fill=color, font=get_font(18 if is_folder else 16, is_folder))
        y += 35
    
    # Green check area
    draw_rounded_rect(draw, (80, 260, 470, 390), "#F0FFF4", outline="#38A169", radius=10)
    draw.text((95, 270), "PENTING:", fill="#276749", font=get_font(16, bold=True))
    
    checks = [
        "1. script.js dan index.html",
        "   harus di FOLDER YANG SAMA",
        "",
        "2. Nama file harus TEPAT sama:",
        "   src=\"script.js\" = file script.js",
        "",
        "3. Jangan lupa tag penutup:",
        "   </script>",
    ]
    for i, line in enumerate(checks):
        draw.text((95, 295 + i * 14), line, fill="#2D3748", font=get_font(13))
    
    # Connection code
    draw_rounded_rect(draw, (520, 60, 870, 260), "#FFF", outline="#4299E1", radius=15)
    draw_text_center(draw, (520, 65, 870, 95), "index.html", label_font, "#2B6CB0")
    
    draw_rounded_rect(draw, (540, 105, 850, 245), "#1A202C", radius=10)
    connect_lines = [
        "<!DOCTYPE html>",
        "<html>",
        "<head>",
        "  <title>My Page</title>",
        "</head>",
        "<body>",
        "  <h1>Hello World</h1>",
        "",
        "  <!-- Hubungkan JS -->",
        "  <script src=\"script.js\">",
        "  </script>",
        "</body>",
        "</html>",
    ]
    for i, line in enumerate(connect_lines):
        color = "#F6AD55" if "script" in line.lower() else "#68D391"
        draw.text((555, 110 + i*10), line, fill=color, font=get_font(11))
    
    # Arrow showing connection
    draw_arrow(draw, (730, 260), (730, 280), fill="#E53E3E", width=3)
    draw.text((740, 265), "src=\"script.js\"", fill="#E53E3E", font=get_font(12, bold=True))
    
    draw_rounded_rect(draw, (520, 290, 870, 400), "#FFF", outline="#38A169", radius=15)
    draw_text_center(draw, (520, 295, 870, 320), "script.js", label_font, "#276749")
    
    draw_rounded_rect(draw, (540, 325, 850, 385), "#1A202C", radius=10)
    js_lines = ["let js = 'amazing';", "", "if (js === 'amazing') {", "  alert('JS is fun');", "}"]
    for i, line in enumerate(js_lines):
        draw.text((555, 328 + i*11), line, fill="#68D391", font=get_font(11))
    
    # Flow at bottom
    draw_rounded_rect(draw, (50, 420, 850, 585), "#F0FFF4", outline="#38A169", radius=15)
    draw_text_center(draw, (50, 425, 850, 455), "Alur Eksekusi (Cara Kerjanya)", get_font(20, bold=True), "#276749")
    
    steps = [
        ("1. Browser membuka", "index.html", "#4299E1"),
        ("2. Browser menemukan", "<script src=\"script.js\">", "#D69E2E"),
        ("3. Browser memuat file", "script.js", "#38A169"),
        ("4. JavaScript berjalan!", "Popup + Console muncul", "#E53E3E"),
    ]
    
    x_positions = [80, 280, 530, 730]
    for i, (desc, highlight, color) in enumerate(steps):
        x = x_positions[i]
        draw_rounded_rect(draw, (x, 465, x + 170, 570), "#FFF", outline=color, radius=10)
        draw_text_center(draw, (x, 470, x + 170, 498), desc, get_font(12), "#4A5568")
        draw_text_center(draw, (x, 500, x + 170, 535), highlight, get_font(13, True), color)
        
        if i < 3:
            draw_arrow(draw, (x + 170, 518), (x_positions[i+1], 518), fill="#4A5568", width=2)
    
    img.save(os.path.join(OUTPUT_DIR, "03-struktur-file.jpg"), quality=90)
    print("Created: 03-struktur-file.jpg")


# ============================================================
# Run all
# ============================================================
if __name__ == "__main__":
    create_html_js_hubungan()
    create_inline_script()
    create_console_log_jembatan()
    create_external_script()
    create_struktur_file()
    print("\nAll diagrams created successfully!")
