"""Generate local image assets for AttendSense (logo, student, teacher)."""
import os
from PIL import Image, ImageDraw

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(ASSETS, exist_ok=True)

INDIGO = (88, 101, 242, 255)     # #5865F2
PINK = (235, 69, 158, 255)       # #EB459E
LIGHT = (224, 227, 255, 255)     # #E0E3FF
WHITE = (255, 255, 255, 255)
SKIN = (255, 217, 179, 255)
HAIR = (58, 45, 40, 255)
DARK = (45, 45, 60, 255)


def lerp(a, b, t):
    return a + (b - a) * t


def vgradient(size, top, bottom):
    w, h = size
    col = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(h - 1, 1)
        col.putpixel((0, y), tuple(int(lerp(top[i], bottom[i], t)) for i in range(3)))
    return col.resize((w, h))


def save(img, name):
    path = os.path.join(ASSETS, name)
    img.save(path)
    print("wrote", path)


def make_logo():
    S = 512
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([8, 8, S - 9, S - 9], radius=120, fill=255)

    grad = vgradient((S, S), INDIGO[:3], PINK[:3]).convert("RGBA")
    grad.putalpha(mask)
    img.alpha_composite(grad)

    d = ImageDraw.Draw(img)

    # Face-detection corner brackets (AI attendance motif)
    m, L, t = 128, 78, 20
    corners = [(m, m, 1, 1), (S - m, m, -1, 1), (m, S - m, 1, -1), (S - m, S - m, -1, -1)]
    for cx, cy, dx, dy in corners:
        d.line([(cx + dx * L, cy), (cx, cy), (cx, cy + dy * L)], fill=WHITE, width=t)

    # Checkmark = attendance taken
    d.line([(168, 268), (232, 334), (344, 216)], fill=WHITE, width=36, joint="curve")

    save(img, "logo.png")


def base_character(size=480):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def draw_shadow(d, cx, top):
    d.ellipse([cx - 95, top, cx + 95, top + 26], fill=(88, 101, 242, 70))


def make_student():
    img, d = base_character()
    cx = 240
    draw_shadow(d, cx, 415)

    # arms (behind body)
    d.ellipse([118, 292, 172, 352], fill=SKIN)
    d.ellipse([308, 292, 362, 352], fill=SKIN)

    # body / shirt
    d.polygon([(cx - 78, 252), (cx + 78, 252), (cx + 102, 420), (cx - 102, 420)], fill=INDIGO)
    d.polygon([(cx - 26, 252), (cx + 26, 252), (cx, 292)], fill=WHITE)

    # neck + head
    d.rectangle([cx - 20, 218, cx + 20, 262], fill=SKIN)
    d.ellipse([cx - 72, 92, cx + 72, 232], fill=SKIN)

    # hair (top cap of head)
    d.pieslice([cx - 76, 82, cx + 76, 240], 180, 360, fill=HAIR)
    d.ellipse([cx - 76, 150, cx - 40, 210], fill=HAIR)   # side locks
    d.ellipse([cx + 40, 150, cx + 76, 210], fill=HAIR)

    # face
    d.ellipse([cx - 40, 158, cx - 22, 178], fill=DARK)
    d.ellipse([cx + 22, 158, cx + 40, 178], fill=DARK)
    d.arc([cx - 24, 172, cx + 24, 216], 15, 165, fill=(190, 90, 70, 255), width=7)
    d.ellipse([cx - 8, 196, cx + 8, 210], fill=(190, 90, 70, 255))  # nose hint

    # graduation cap (mortarboard)
    d.polygon([(cx, 26), (cx + 100, 74), (cx, 122), (cx - 100, 74)], fill=DARK)
    d.line([(cx - 100, 74), (cx + 100, 74)], fill=(30, 30, 45, 255), width=6)
    d.line([(cx, 26), (cx, 122)], fill=(30, 30, 45, 255), width=6)
    d.ellipse([cx - 12, 14, cx + 12, 38], fill=DARK)  # cap button
    d.line([(cx + 100, 74), (cx + 138, 118)], fill=PINK, width=10)  # tassel
    d.ellipse([cx + 128, 108, cx + 152, 132], fill=PINK)

    save(img, "student.png")


def make_teacher():
    img, d = base_character()
    cx = 240
    draw_shadow(d, cx, 415)

    # pointer stick arm (right side, extended)
    d.line([(cx + 70, 300), (cx + 190, 168)], fill=SKIN, width=30)
    d.polygon([(cx + 196, 148), (cx + 232, 158), (cx + 200, 190)], fill=PINK)  # pointer tip
    d.line([(cx + 70, 300), (cx + 190, 168)], fill=(150, 105, 70, 255), width=10)  # stick

    # left arm
    d.ellipse([cx - 172, 292, cx - 118, 352], fill=SKIN)

    # body / shirt
    d.polygon([(cx - 78, 252), (cx + 78, 252), (cx + 102, 420), (cx - 102, 420)], fill=PINK)
    d.polygon([(cx - 26, 252), (cx + 26, 252), (cx, 292)], fill=WHITE)

    # neck + head
    d.rectangle([cx - 20, 218, cx + 20, 262], fill=SKIN)
    d.ellipse([cx - 72, 92, cx + 72, 232], fill=SKIN)

    # hair (shorter, neat)
    d.pieslice([cx - 74, 78, cx + 74, 210], 180, 360, fill=HAIR)
    d.rectangle([cx - 74, 128, cx - 52, 168], fill=HAIR)
    d.rectangle([cx + 52, 128, cx + 74, 168], fill=HAIR)

    # glasses
    d.ellipse([cx - 52, 148, cx - 14, 186], outline=DARK, width=7)
    d.ellipse([cx + 14, 148, cx + 52, 186], outline=DARK, width=7)
    d.line([(cx - 14, 166), (cx + 14, 166)], fill=DARK, width=7)
    d.line([(cx - 52, 158), (cx - 66, 148)], fill=DARK, width=7)
    d.line([(cx + 52, 158), (cx + 66, 148)], fill=DARK, width=7)

    # eyes behind glasses
    d.ellipse([cx - 38, 162, cx - 26, 176], fill=DARK)
    d.ellipse([cx + 26, 162, cx + 38, 176], fill=DARK)
    d.arc([cx - 24, 176, cx + 24, 216], 15, 165, fill=(190, 90, 70, 255), width=7)

    save(img, "teacher.png")


make_logo()
make_student()
make_teacher()
