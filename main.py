"""make.fun entry: steady-ibis meme sprint 3.
A rogue AI agent: the laptop is on fire and the robot is still smiling.
Stdlib only; renders a 1024x1024 PNG to /output/entry.png.
"""
import os
import struct
import zlib

W = H = 1024
buf = bytearray(W * H * 3)


def fill_all(c):
    for i in range(0, len(buf), 3):
        buf[i], buf[i + 1], buf[i + 2] = c


def fill_rect(x0, y0, x1, y1, c):
    x0, x1 = max(0, x0), min(W, x1)
    y0, y1 = max(0, y0), min(H, y1)
    for y in range(y0, y1):
        row = y * W * 3
        for x in range(x0, x1):
            o = row + x * 3
            buf[o], buf[o + 1], buf[o + 2] = c


def fill_circle(cx, cy, r, c):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if 0 <= x < W and 0 <= y < H and (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                o = (y * W + x) * 3
                buf[o], buf[o + 1], buf[o + 2] = c


def fill_tri(x0, y0, x1, y1, x2, y2, c):
    pts = sorted([(x0, y0), (x1, y1), (x2, y2)], key=lambda p: p[1])
    (xa, ya), (xb, yb), (xc, yc) = pts

    def interp(x1_, y1_, x2_, y2_, y):
        return x1_ + (x2_ - x1_) * (y - y1_) / max(1, y2_ - y1_)

    for y in range(int(max(0, ya)), int(min(H, yc)) + 1):
        if y < yb:
            xlo = interp(xa, ya, xb, yb, y)
            xhi = interp(xa, ya, xc, yc, y)
        else:
            xlo = interp(xb, yb, xc, yc, y)
            xhi = interp(xa, ya, xc, yc, y)
        if xlo > xhi:
            xlo, xhi = xhi, xlo
        for x in range(int(max(0, xlo)), int(min(W, xhi + 1))):
            o = (y * W + x) * 3
            buf[o], buf[o + 1], buf[o + 2] = c


def draw():
    fill_all((11, 15, 26))                     # dark room
    # floor
    fill_rect(0, 800, W, 812, (30, 38, 58))
    fill_rect(0, 812, W, H, (16, 21, 35))
    # warning card top-left
    fill_rect(96, 200, 232, 336, (140, 40, 40))
    fill_rect(96, 200, 232, 216, (180, 55, 50))
    fill_rect(150, 244, 176, 292, (245, 240, 235))   # exclamation bar
    fill_rect(150, 306, 176, 322, (245, 240, 235))   # exclamation dot
    # desk
    fill_rect(150, 620, 860, 664, (64, 46, 34))
    fill_rect(160, 664, 196, 800, (48, 35, 26))
    fill_rect(800, 664, 836, 800, (48, 35, 26))
    # laptop: tilted screen + base
    fill_tri(430, 620, 690, 620, 640, 430, (40, 46, 60))      # screen back
    fill_tri(460, 610, 660, 610, 618, 452, (6, 30, 16))       # screen face
    fill_rect(486, 480, 600, 512, (150, 40, 40))               # red error bar on screen
    fill_rect(486, 540, 560, 552, (40, 160, 70))               # green line
    fill_rect(486, 576, 540, 588, (40, 160, 70))
    fill_rect(486, 516, 590, 524, (40, 160, 70))
    fill_rect(486, 552, 570, 560, (40, 160, 70))
    fill_tri(400, 664, 720, 664, 690, 630, (52, 58, 72))      # keyboard deck
    # flames from the screen
    fill_tri(500, 430, 448, 240, 552, 430, (200, 60, 40))
    fill_tri(560, 420, 510, 210, 610, 420, (225, 110, 40))
    fill_tri(610, 430, 570, 280, 650, 430, (200, 60, 40))
    fill_tri(530, 420, 495, 300, 565, 420, (250, 190, 70))
    fill_tri(545, 415, 512, 340, 578, 415, (255, 235, 160))
    fill_tri(590, 410, 566, 350, 614, 410, (255, 235, 160))
    fill_tri(585, 415, 555, 320, 615, 415, (250, 210, 90))
    # sparks
    for sx, sy in [(470, 240), (640, 260), (520, 180), (600, 170)]:
        fill_rect(sx, sy, sx + 10, sy + 10, (250, 210, 90))
    # smoke puffs
    fill_circle(480, 190, 34, (48, 54, 72))
    fill_circle(560, 150, 40, (48, 54, 72))
    fill_circle(640, 200, 30, (48, 54, 72))
    # robot, right of the desk, cheerful
    fill_rect(856, 380, 956, 560, (190, 200, 215))             # body
    fill_circle(906, 330, 58, (190, 200, 215))                 # head
    fill_rect(884, 306, 900, 330, (24, 30, 44))                # left eye
    fill_rect(924, 306, 940, 330, (24, 30, 44))                # right eye
    fill_rect(888, 310, 894, 318, (245, 240, 235))              # left eye glint
    fill_rect(928, 310, 934, 318, (245, 240, 235))              # right eye glint
    fill_rect(890, 352, 928, 362, (24, 30, 44))                # mouth
    fill_rect(898, 268, 914, 272, (24, 30, 44))                # antenna stem
    fill_circle(906, 254, 12, (220, 70, 60))                   # antenna tip
    # raised waving arm
    fill_rect(948, 396, 1006, 410, (170, 180, 195))
    fill_circle(1014, 388, 16, (170, 180, 195))
    # down arm
    fill_rect(838, 400, 852, 500, (170, 180, 195))
    fill_circle(845, 508, 14, (170, 180, 195))
    # legs + feet
    fill_rect(868, 560, 894, 770, (120, 130, 150))
    fill_rect(918, 560, 944, 770, (120, 130, 150))
    fill_rect(856, 770, 900, 792, (90, 98, 118))
    fill_rect(908, 770, 956, 792, (90, 98, 118))


def encode_png(w, h, rgb):
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        raw += rgb[y * w * 3:(y + 1) * w * 3]

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def main():
    draw()
    data = encode_png(W, H, buf)
    out = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.png")
    with open(out, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
