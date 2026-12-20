import os, struct, zlib

W = H = 1024
px = bytearray(W * H * 3)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i+3] = bytes(c)

def ellipse(x0, y0, x1, y1, c, outline=None, ow=5):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                inner = ((x - cx) / max(1, rx - ow)) ** 2 + ((y - cy) / max(1, ry - ow)) ** 2
                i = (y * W + x) * 3
                px[i:i+3] = bytes(outline if outline and inner > 1 else c)

def line(x0, y0, x1, y1, c, w=5):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    r = w // 2
    for s in range(steps + 1):
        x = int(x0 + (x1 - x0) * s / steps)
        y = int(y0 + (y1 - y0) * s / steps)
        rect(x - r, y - r, x + r + 1, y + r + 1, c)

def polygon(points, c):
    ys = [p[1] for p in points]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        nodes = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                nodes.append(int(x0 + (y - y0) * (x1 - x0) / (y1 - y0)))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(nodes[i], y, nodes[i+1] + 1, y + 1, c)

def save():
    raw = b''.join(b'\x00' + bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    png = (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(raw, 6)) + chunk(b'IEND', b''))
    for folder in ('/output', 'output'):
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, 'entry.png'), 'wb') as f:
                f.write(png)
            return
        except OSError:
            continue

rect(0, 0, W, H, (255, 241, 206))
rect(0, 620, 1024, 1024, (150, 95, 60))
rect(0, 600, 1024, 650, (210, 160, 110))
for x in (60, 360, 660):
    rect(x, 700, x + 260, 950, (160, 105, 68))
    ellipse(x + 215, 810, x + 245, 840, (70, 40, 20))
rect(730, 130, 960, 420, (140, 200, 240))
line(730, 130, 960, 130, (90, 60, 40), 12)
line(730, 420, 960, 420, (90, 60, 40), 12)
line(845, 130, 845, 420, (90, 60, 40), 8)
rect(560, 430, 760, 610, (200, 235, 250))
ellipse(545, 415, 775, 475, (220, 60, 60))
for cx, cy in [(800, 590), (860, 615), (770, 630), (900, 580), (830, 555)]:
    ellipse(cx - 38, cy - 38, cx + 38, cy + 38, (225, 170, 95), (150, 100, 50))
    for dx, dy in [(-14, -8), (12, 4), (-2, 16)]:
        ellipse(cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6, (90, 50, 25))
brown, dark = (190, 130, 80), (120, 75, 40)
line(150, 760, 60, 600, brown, 46)
ellipse(30, 555, 105, 635, brown)
ellipse(130, 520, 470, 900, brown, dark, 6)
ellipse(210, 620, 400, 860, (245, 220, 185))
ellipse(150, 870, 300, 940, brown, dark)
ellipse(330, 870, 480, 940, brown, dark)
line(420, 640, 640, 520, brown, 62)
line(400, 720, 620, 620, brown, 62)
ellipse(610, 480, 700, 560, brown, dark)
ellipse(590, 585, 680, 665, brown, dark)
ellipse(150, 250, 470, 570, brown, dark, 6)
ellipse(120, 300, 220, 560, dark)
ellipse(400, 300, 500, 560, dark)
ellipse(220, 420, 410, 560, (245, 220, 185))
ellipse(285, 435, 345, 480, (30, 25, 25))
rect(295, 520, 355, 620, (245, 120, 150))
ellipse(295, 590, 355, 630, (245, 120, 150))
for cx in (245, 375):
    ellipse(cx - 34, 350, cx + 34, 420, (255, 255, 255), (0, 0, 0), 4)
    ellipse(cx + 2, 372, cx + 30, 402, (20, 20, 20))
rect(185, 545, 440, 600, (200, 40, 40))
for x in range(210, 430, 45):
    polygon([(x, 600), (x + 22, 640), (x + 44, 600)], (220, 220, 230))
grey = (140, 145, 155)
line(700, 500, 800, 400, grey, 44)
ellipse(610, 380, 800, 560, grey, (80, 85, 95))
polygon([(640, 405), (660, 330), (705, 385)], grey)
polygon([(770, 405), (750, 330), (705, 385)], grey)
ellipse(630, 360, 790, 510, (200, 205, 215), (80, 85, 95))
rect(635, 405, 785, 465, (45, 45, 55))
for cx in (675, 745):
    ellipse(cx - 17, 418, cx + 17, 452, (255, 255, 255))
    ellipse(cx - 7, 426, cx + 9, 444, (15, 15, 15))
ellipse(695, 460, 725, 485, (30, 25, 25))
ellipse(625, 455, 685, 515, (215, 220, 230))
ellipse(735, 455, 795, 515, (215, 220, 230))
line(770, 500, 855, 565, grey, 34)
ellipse(835, 540, 895, 600, grey, (80, 85, 95), 4)
ellipse(500, 430, 640, 610, (120, 90, 55), (80, 58, 32), 6)
polygon([(545, 445), (595, 445), (570, 390)], (120, 90, 55))
for cx, cy in [(545, 500), (590, 545), (555, 570)]:
    ellipse(cx - 26, cy - 26, cx + 26, cy + 26, (225, 170, 95), (150, 100, 50), 4)
save()
