from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
F = "/workspace/fonts/"
ink = (11, 18, 32)
deep = (11, 93, 87)
teal = (15, 118, 110)
soft = (213, 239, 234)
cream = (246, 250, 249)


def font(size, weight=700):
    return ImageFont.truetype(F + "NotoSansKR-%s.ttf" % weight, size)


img = Image.new("RGB", (W, H), teal)
d = ImageDraw.Draw(img)

for y in range(H):
    t = y / H
    r = int(15 + (11 - 15) * t)
    g = int(118 + (93 - 118) * t)
    b = int(110 + (87 - 110) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

d.text((82, 108), "한 끼 3,000원부터 축의금 10만 원까지", font=font(32, 500), fill=soft)
d.text((78, 158), "돈·더치페이 논쟁", font=font(88, 700), fill=(255, 255, 255))
d.text((84, 292), "음료 안 마셨으니 3천 원 빼고 송금", font=font(34, 500), fill=(232, 246, 243))
d.text((84, 340), "여행 기름값 N빵 · 술 안 마신 사람 술값", font=font(34, 500), fill=(232, 246, 243))
d.text((84, 388), "축의금 5만 원 vs 10만 원", font=font(34, 500), fill=(232, 246, 243))
d.text((84, 480), "사연 90개 · 찬반 투표 · 폰 하나로", font=font(38, 700), fill=(255, 255, 255))
d.text((84, 542), "money-debate.pages.dev", font=font(28, 500), fill=(190, 231, 224))

# 오른쪽 카드
x0, y0, x1, y1 = 800, 90, 1140, 600
d.rounded_rectangle([x0 + 6, y0 + 10, x1 + 6, y1 + 10], radius=26, fill=(8, 74, 70))
d.rounded_rectangle([x0, y0, x1, y1], radius=26, fill=cream)

pad = 26
d.text((x0 + pad, y0 + 24), "오늘의 정산", font=font(22, 500), fill=(107, 114, 128))
d.text((x0 + pad, y0 + 50), "63,000원", font=font(44, 700), fill=ink)
d.text((x0 + pad, y0 + 116), "3명이서 먹은 점심", font=font(20, 500), fill=(107, 114, 128))

rows = [("내가 먹은 것", "18,000"), ("음료", "3,000"), ("남이 먹은 것", "42,000")]
y = y0 + 152
for label, val in rows:
    d.text((x0 + pad, y), label, font=font(21, 500), fill=(75, 85, 99))
    tw = d.textlength(val, font=font(21, 700))
    d.text((x1 - pad - tw, y), val, font=font(21, 700), fill=(75, 85, 99))
    y += 34

d.line([(x0 + pad, y + 8), (x1 - pad, y + 8)], fill=(215, 222, 229), width=2)
d.text((x0 + pad, y + 22), "이 사람이 보낼 돈", font=font(20, 500), fill=(107, 114, 128))
d.text((x0 + pad, y + 46), "21,000원", font=font(38, 700), fill=deep)

py = y0 + 360
d.rounded_rectangle([x0 + pad, py, x1 - pad, py + 46], radius=999, fill=teal)
d.text((x0 + pad + 22, py + 11), "A: 빼주는 게 맞다", font=font(21, 700), fill=(255, 255, 255))
py2 = y0 + 418
d.rounded_rectangle([x0 + pad, py2, x1 - pad, py2 + 46], radius=999, fill=(180, 83, 9))
d.text((x0 + pad + 22, py2 + 11), "B: 반반이 맞다", font=font(21, 700), fill=(255, 255, 255))

img.save("/workspace/apps/money-debate/og.png", "PNG", optimize=True)
print("saved", img.size)
