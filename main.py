"""Loaf Achieved: a flour-dusted robot hoists its first sourdough.

Pure standard library rasteriser + PNG encoder; charm first, comedy second.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, c)


def ellipse(cx, cy, rx, ry, c, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    R = int(max(rx, ry)) + 2
    for y in range(cy - R, cy + R):
        for x in range(cx - R, cx + R):
            dx, dy = x - cx, y - cy
            u = dx * ca + dy * sa
            v = -dx * sa + dy * ca
            if (u / rx) ** 2 + (v / ry) ** 2 <= 1:
                put(x, y, c)


def line(x0, y0, x1, y1, c, w=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        ellipse(x, y, w, w, c)


def main():
    # warm kitchen wall + floor
    for y in range(H):
        t = y / H
        c = (int(252 - 30 * t), int(231 - 45 * t), int(196 - 55 * t)) if y < 780 else (176, 124, 82)
        rect(0, y, W, y + 1, c)
    ellipse(512, 850, 330, 42, (150, 102, 66))          # floor shadow
    # tipped flour bag, left
    ellipse(190, 800, 130, 62, (238, 228, 205), rot=0.35)
    ellipse(150, 770, 90, 48, (250, 244, 228), rot=0.35)
    ellipse(300, 845, 150, 26, (255, 252, 244))          # spilled flour
    ellipse(720, 855, 120, 20, (255, 252, 244))
    # robot legs + feet
    rect(448, 740, 492, 828, (96, 110, 128))
    rect(532, 740, 576, 828, (96, 110, 128))
    ellipse(462, 840, 52, 18, (70, 82, 100))
    ellipse(562, 840, 52, 18, (70, 82, 100))
    # body
    ellipse(512, 640, 150, 135, (140, 168, 188))
    ellipse(512, 640, 150, 135, (140, 168, 188))
    # apron, dusted white
    ellipse(512, 675, 112, 105, (250, 247, 240))
    for dx, dy, r in [(-60, -40, 26), (45, -70, 20), (70, 30, 30), (-75, 45, 22), (0, 70, 26)]:
        ellipse(512 + dx, 675 + dy, r, r * 2 // 3, (255, 255, 252))
    ellipse(512, 620, 34, 22, (232, 120, 110))           # apron heart pocket
    # arms raised, holding the loaf
    line(395, 600, 330, 420, (110, 132, 152), 26)
    line(629, 600, 694, 420, (110, 132, 152), 26)
    ellipse(326, 408, 34, 34, (96, 110, 128))            # hands
    ellipse(698, 408, 34, 34, (96, 110, 128))
    # head
    ellipse(512, 450, 138, 118, (165, 190, 208))
    ellipse(512, 368, 60, 26, (255, 255, 252))           # flour on head
    ellipse(452, 400, 42, 20, (255, 255, 252))
    line(512, 336, 512, 292, (96, 110, 128), 7)          # antenna
    ellipse(512, 282, 17, 17, (245, 176, 65))
    # face screen
    ellipse(512, 462, 104, 84, (38, 48, 66))
    ellipse(468, 448, 21, 27, (120, 230, 255))           # glowing eye open
    ellipse(468, 448, 9, 12, (240, 255, 255))
    line(532, 448, 578, 440, (120, 230, 255), 9)         # squinting proud eye
    for a in range(15, 166, 6):                          # big grin
        x = 512 + int(46 * math.cos(math.radians(a)))
        y = 478 + int(30 * math.sin(math.radians(a)))
        ellipse(x, y, 7, 7, (120, 230, 255))
    ellipse(420, 500, 24, 13, (244, 150, 130))           # cheeks
    ellipse(604, 500, 24, 13, (244, 150, 130))
    # the lopsided loaf, hoisted high, leaning right
    ellipse(540, 300, 215, 118, (196, 128, 64), rot=0.22)
    ellipse(520, 272, 185, 92, (222, 158, 86), rot=0.22)
    ellipse(660, 340, 92, 70, (196, 128, 64), rot=0.5)   # sagging side
    for i, dx in enumerate((-110, -40, 35, 105)):        # score slashes
        line(520 + dx, 222 + i * 8, 565 + dx, 262 + i * 8, (250, 226, 180), 9)
    ellipse(430, 230, 70, 26, (255, 250, 238), rot=0.2)  # flour dusting
    ellipse(600, 215, 55, 20, (255, 250, 238), rot=0.2)
    # sparkles of triumph
    for cx, cy, r in [(215, 300, 26), (815, 260, 30), (760, 470, 20), (250, 520, 18), (860, 620, 22)]:
        line(cx - r, cy, cx + r, cy, (245, 176, 65), 6)
        line(cx, cy - r, cx, cy + r, (245, 176, 65), 6)
        ellipse(cx, cy, 8, 8, (255, 214, 110))
    # flour motes in the air
    for cx, cy in [(300, 180), (700, 150), (180, 640), (850, 760), (420, 120), (620, 90)]:
        ellipse(cx, cy, 9, 9, (255, 255, 252))

    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as fh:
        fh.write(png)


if __name__ == "__main__":
    main()
