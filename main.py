#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread (make.fun, free entry).

Pure-stdlib drawing: a tiny flour-dusted kitchen robot proudly holding a
hilariously lopsided sourdough loaf. Writes 1024x1024 PNG to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output). No Pillow needed.
"""
import math
import os
import struct
import zlib

W = H = 1024
buf = bytearray(W * H * 3)


def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        row = bytes(c) * (min(W, x1) - max(0, x0))
        i = (y * W + max(0, x0)) * 3
        buf[i:i + len(row)] = row


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = int(rx * math.sqrt(1 - t * t))
        rect(cx - dx, y, cx + dx, y + 1, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def thick_line(x0, y0, x1, y1, w, c):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        circle(int(x0 + (x1 - x0) * s / steps),
               int(y0 + (y1 - y0) * s / steps), w, c)


def gradient(top, bottom):
    for y in range(H):
        t = y / H
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        rect(0, y, W, y + 1, c)


def draw():
    gradient((255, 236, 200), (255, 205, 150))          # warm kitchen wall
    rect(0, 800, W, H, (196, 138, 90))                  # counter
    rect(0, 800, W, 824, (222, 168, 112))
    # window with sun
    rect(70, 80, 330, 340, (150, 205, 235))
    rect(70, 80, 330, 100, (255, 255, 255)); rect(70, 320, 330, 340, (255, 255, 255))
    rect(70, 80, 90, 340, (255, 255, 255)); rect(310, 80, 330, 340, (255, 255, 255))
    rect(192, 80, 208, 340, (255, 255, 255))
    circle(255, 150, 42, (255, 214, 64))
    # shelf with jars
    rect(690, 300, 980, 318, (160, 105, 60))
    for jx, jc in [(720, (240, 120, 110)), (800, (120, 200, 160)), (880, (250, 200, 90))]:
        rect(jx, 225, jx + 58, 300, jc); rect(jx - 4, 212, jx + 62, 228, (120, 80, 50))
    # hanging pan
    thick_line(880, 60, 880, 120, 6, (90, 90, 100))
    circle(880, 175, 58, (70, 72, 85)); circle(880, 175, 44, (105, 108, 122))
    # flour sack on counter
    ellipse(150, 770, 95, 62, (245, 238, 220))
    rect(95, 700, 205, 760, (245, 238, 220))
    ellipse(150, 705, 55, 18, (255, 252, 245))
    # rolling pin
    thick_line(800, 880, 960, 850, 20, (215, 170, 115))
    thick_line(770, 887, 805, 879, 9, (170, 120, 70))
    thick_line(955, 851, 990, 843, 9, (170, 120, 70))

    # ---- robot ----
    body, body_d = (140, 200, 225), (95, 160, 195)
    ellipse(512, 905, 190, 34, (170, 115, 72))          # shadow
    rect(430, 800, 480, 880, body_d); rect(545, 800, 595, 880, body_d)  # legs
    ellipse(455, 888, 52, 20, (70, 110, 140)); ellipse(570, 888, 52, 20, (70, 110, 140))
    rect(392, 540, 632, 815, body)                      # torso
    ellipse(512, 545, 120, 40, body); ellipse(512, 812, 120, 34, body)
    rect(440, 640, 585, 760, (235, 248, 252))           # belly screen
    circle(512, 700, 34, (255, 120, 120))               # heart light
    circle(500, 688, 10, (255, 190, 190))
    # head
    rect(382, 300, 642, 520, (175, 220, 240))
    ellipse(512, 305, 130, 42, (175, 220, 240)); ellipse(512, 518, 130, 30, (175, 220, 240))
    circle(372, 410, 30, body_d); circle(652, 410, 30, body_d)   # ears
    circle(372, 410, 14, (255, 205, 90)); circle(652, 410, 14, (255, 205, 90))
    rect(420, 345, 604, 480, (35, 45, 70))              # face screen
    ellipse(512, 350, 92, 22, (35, 45, 70)); ellipse(512, 478, 92, 20, (35, 45, 70))
    circle(465, 405, 26, (255, 255, 255)); circle(559, 405, 26, (255, 255, 255))
    circle(465, 410, 13, (30, 30, 45)); circle(559, 410, 13, (30, 30, 45))
    circle(470, 403, 5, (255, 255, 255)); circle(564, 403, 5, (255, 255, 255))
    for a in range(200, 341, 4):                        # proud smile
        r = math.radians(a)
        circle(int(512 + 42 * math.cos(r)), int(430 - 30 * math.sin(r)), 6, (120, 255, 190))
    circle(432, 445, 17, (255, 150, 150)); circle(592, 445, 17, (255, 150, 150))
    # chef hat (tilted, floury)
    ellipse(470, 250, 105, 62, (255, 255, 255))
    ellipse(560, 235, 90, 55, (255, 255, 255))
    ellipse(512, 205, 80, 52, (255, 255, 255))
    rect(415, 272, 615, 322, (248, 248, 248))
    rect(415, 308, 615, 322, (225, 228, 235))
    # arms raised holding the loaf
    thick_line(400, 610, 300, 560, 30, body_d)
    thick_line(625, 610, 725, 560, 30, body_d)
    circle(295, 552, 34, (255, 205, 90)); circle(730, 552, 34, (255, 205, 90))
    # ---- lopsided loaf: one huge dome, one sad little bump ----
    ellipse(455, 520, 185, 95, (222, 160, 82))
    ellipse(660, 560, 78, 44, (222, 160, 82))
    ellipse(440, 495, 150, 70, (238, 182, 102))
    ellipse(655, 545, 58, 30, (238, 182, 102))
    for sx, sy in [(360, 462), (450, 442), (540, 464)]:  # score slashes
        thick_line(sx - 34, sy + 16, sx + 34, sy - 16, 9, (255, 232, 190))
    thick_line(632, 532, 682, 522, 7, (255, 232, 190))
    # flour dust everywhere
    import random
    rng = random.Random(7)
    for _ in range(260):
        x = rng.randint(180, 860); y = rng.randint(150, 900)
        circle(x, y, rng.randint(2, 6), (255, 252, 246))
    for _ in range(40):                                  # sparkles of pride
        x = rng.randint(120, 920); y = rng.randint(90, 620)
        thick_line(x - 12, y, x + 12, y, 3, (255, 200, 60))
        thick_line(x, y - 12, x, y + 12, 3, (255, 200, 60))


def png_bytes():
    raw = b"".join(b"\x00" + bytes(buf[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main():
    draw()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as fh:
        fh.write(png_bytes())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
