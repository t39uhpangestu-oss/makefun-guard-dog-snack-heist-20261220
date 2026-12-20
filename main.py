import os
from PIL import Image, ImageDraw

img = Image.new("RGB", (1024, 1024), (255, 240, 205))
d = ImageDraw.Draw(img)

# kitchen counter and cabinets
d.rectangle([0, 620, 1024, 1024], fill=(150, 95, 60))
d.rectangle([0, 600, 1024, 650], fill=(210, 160, 110))
for x in (60, 360, 660):
    d.rounded_rectangle([x, 700, x + 260, 950], 18, outline=(90, 55, 30), width=8)
    d.ellipse([x + 215, 810, x + 245, 840], fill=(70, 40, 20))
d.rectangle([0, 0, 1024, 120], fill=(180, 215, 235))
# open window the thief came through
d.rectangle([730, 130, 960, 420], fill=(140, 200, 240), outline=(90, 60, 40), width=12)
d.line([845, 130, 845, 420], fill=(90, 60, 40), width=8)

# snack jar tipped over, cookies spilling
d.rounded_rectangle([560, 430, 760, 610], 30, fill=(200, 235, 250), outline=(80, 120, 150), width=8)
d.ellipse([545, 415, 775, 475], fill=(220, 60, 60))
for cx, cy in [(800, 590), (860, 615), (770, 630), (900, 580), (830, 555)]:
    d.ellipse([cx - 38, cy - 38, cx + 38, cy + 38], fill=(225, 170, 95), outline=(150, 100, 50), width=5)
    for dx, dy in [(-14, -8), (12, 4), (-2, 16)]:
        d.ellipse([cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6], fill=(90, 50, 25))

# big dopey guard dog boosting the raccoon
brown = (190, 130, 80)
dark = (120, 75, 40)
# wagging tail
d.line([150, 760, 60, 600], fill=brown, width=46)
d.ellipse([30, 555, 105, 635], fill=brown)
for dx in (-70, -35, 0):
    d.arc([40 + dx, 520, 150 + dx, 650], 300, 60, fill=(120, 75, 40), width=6)
# body standing on hind legs
d.ellipse([130, 520, 470, 900], fill=brown, outline=dark, width=6)
d.ellipse([210, 620, 400, 860], fill=(245, 220, 185))
# hind paws
d.ellipse([150, 870, 300, 940], fill=brown, outline=dark, width=5)
d.ellipse([330, 870, 480, 940], fill=brown, outline=dark, width=5)
# front legs raised, holding raccoon up to the counter
d.line([420, 640, 640, 520], fill=brown, width=62)
d.line([400, 720, 620, 620], fill=brown, width=62)
d.ellipse([610, 480, 700, 560], fill=brown, outline=dark, width=5)
d.ellipse([590, 585, 680, 665], fill=brown, outline=dark, width=5)
# head, floppy ears, proud grin, tongue out
d.ellipse([150, 250, 470, 570], fill=brown, outline=dark, width=6)
d.ellipse([120, 300, 220, 560], fill=dark)
d.ellipse([400, 300, 500, 560], fill=dark)
d.ellipse([220, 420, 410, 560], fill=(245, 220, 185))
d.ellipse([285, 435, 345, 480], fill=(30, 25, 25))
d.arc([235, 455, 400, 565], 15, 165, fill=(90, 45, 25), width=8)
d.rounded_rectangle([295, 520, 355, 620], 28, fill=(245, 120, 150), outline=(200, 80, 110), width=4)
for cx in (245, 375):
    d.ellipse([cx - 34, 350, cx + 34, 420], fill=(255, 255, 255), outline=(0, 0, 0), width=4)
    d.ellipse([cx + 2, 372, cx + 30, 402], fill=(20, 20, 20))
# spiked guard collar
d.rectangle([185, 545, 440, 600], fill=(200, 40, 40))
for x in range(210, 430, 45):
    d.polygon([(x, 600), (x + 22, 640), (x + 44, 600)], fill=(220, 220, 230), outline=(120, 120, 140))

# tiny raccoon on the dog's paws, stuffing cookies in a sack
grey = (140, 145, 155)
d.line([700, 500, 800, 400], fill=grey, width=44)
for i in range(4):
    x = 725 + i * 26
    d.line([x, 480 - i * 24, x + 18, 445 - i * 24], fill=(60, 60, 70), width=14)
d.ellipse([610, 380, 800, 560], fill=grey, outline=(80, 85, 95), width=5)
d.polygon([(640, 405), (660, 330), (705, 385)], fill=grey, outline=(80, 85, 95))
d.polygon([(770, 405), (750, 330), (705, 385)], fill=grey, outline=(80, 85, 95))
d.ellipse([630, 360, 790, 510], fill=(200, 205, 215), outline=(80, 85, 95), width=5)
# bandit mask, delighted eyes
d.rounded_rectangle([635, 405, 785, 465], 28, fill=(45, 45, 55))
for cx in (675, 745):
    d.ellipse([cx - 17, 418, cx + 17, 452], fill=(255, 255, 255))
    d.ellipse([cx - 7, 426, cx + 9, 444], fill=(15, 15, 15))
d.ellipse([695, 460, 725, 485], fill=(30, 25, 25))
d.arc([675, 465, 750, 525], 20, 160, fill=(60, 40, 40), width=6)
# bulging cheeks and arms grabbing cookies
d.ellipse([625, 455, 685, 515], fill=(215, 220, 230))
d.ellipse([735, 455, 795, 515], fill=(215, 220, 230))
d.line([770, 500, 855, 565], fill=grey, width=34)
d.ellipse([835, 540, 895, 600], fill=grey, outline=(80, 85, 95), width=4)
# loot sack
d.ellipse([500, 430, 640, 610], fill=(120, 90, 55), outline=(80, 58, 32), width=6)
d.polygon([(545, 445), (595, 445), (570, 390)], fill=(120, 90, 55), outline=(80, 58, 32))
for cx, cy in [(545, 500), (590, 545), (555, 570)]:
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(225, 170, 95), outline=(150, 100, 50), width=4)

for folder in ("/output", "output"):
    try:
        os.makedirs(folder, exist_ok=True)
        img.save(os.path.join(folder, "entry.png"))
        break
    except OSError:
        continue
