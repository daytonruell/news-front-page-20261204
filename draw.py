#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (original flat art, PIL).

Stories (all reported 3-4 Dec 2026, see README.md for sources):
  1. US Senate grills Nvidia CEO Jensen Huang over AI chips reaching China
  2. India Parliament passes 33% women's quota + delimitation bills
  3. Russian strike on Kyiv shopping mall kills four
  4. Eisenkot's bid to oust Netanyahu back on track in Israel
  5. Kim Jong Un's state visit to China; Xi-Trump G20 meeting ahead
  6. Chess: Sindarov leads Gukesh 5-3, Game 9 today in Geneva
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (26, 26, 46)
WHITE = (255, 255, 255)
GREY = (90, 90, 105)
RED = (192, 57, 43)
BLUE = (36, 86, 166)
TEAL = (14, 122, 134)
AMBER = (217, 144, 20)
PURPLE = (101, 67, 160)
GREEN = (46, 125, 50)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def panel(draw, box, tag, tag_color, headline, sub, icon_fn):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=14, fill=WHITE, outline=(200, 195, 180), width=2)
    # region tag strip
    tw = draw.textlength(tag, font=font(FB, 19)) + 22
    draw.rounded_rectangle([x0 + 14, y0 + 12, x0 + 14 + tw, y0 + 42], radius=8, fill=tag_color)
    draw.text((x0 + 25, y0 + 16), tag, font=font(FB, 19), fill=WHITE)
    icon_fn(draw, x0 + 18, y0 + 56, 92, 92, tag_color)
    tx = x0 + 126
    max_w = x1 - tx - 16
    hy = y0 + 52
    for line in wrap(draw, headline, font(FB, 28), max_w)[:3]:
        draw.text((tx, hy), line, font=font(FB, 28), fill=INK)
        hy += 33
    sy = hy + 4
    for line in wrap(draw, sub, font(FR, 20), max_w)[:2]:
        draw.text((tx, sy), line, font=font(FR, 20), fill=GREY)
        sy += 24


def icon_chip(d, x, y, w, h, c):
    d.rounded_rectangle([x + 14, y + 14, x + w - 14, y + h - 14], radius=10, fill=c)
    d.rounded_rectangle([x + 30, y + 30, x + w - 30, y + h - 30], radius=6, fill=WHITE)
    for i in range(4):
        px = x + 20 + i * 18
        d.line([px, y + 2, px, y + 14], fill=c, width=5)
        d.line([px, y + h - 14, px, y + h - 2], fill=c, width=5)
        py = y + 20 + i * 18
        d.line([x + 2, py, x + 14, py], fill=c, width=5)
        d.line([x + w - 14, py, x + w - 2, py], fill=c, width=5)
    d.text((x + w / 2, y + h / 2), "AI", font=font(FB, 24), fill=c, anchor="mm")


def icon_dome(d, x, y, w, h, c):
    d.pieslice([x + 8, y + 4, x + w - 8, y + 58], start=180, end=360, fill=c)
    d.rectangle([x + w / 2 - 3, y - 2, x + w / 2 + 3, y + 10], fill=c)
    d.rectangle([x + 4, y + 30, x + w - 4, y + 38], fill=c)
    for i in range(5):
        cx = x + 12 + i * 17
        d.rectangle([cx, y + 42, cx + 8, y + h - 14], fill=c)
    d.rectangle([x + 2, y + h - 12, x + w - 2, y + h - 4], fill=c)


def icon_building_hit(d, x, y, w, h, c):
    d.rectangle([x + 10, y + 22, x + w - 10, y + h - 6], fill=c)
    # jagged broken roofline
    d.polygon([(x + 10, y + 22), (x + 34, y + 8), (x + 48, y + 24),
               (x + 62, y + 10), (x + w - 10, y + 22)], fill=c)
    # burst
    cx, cy = x + w / 2, y + 30
    for dx, dy in [(-26, -14), (0, -24), (26, -14), (-30, 6), (30, 6)]:
        d.line([cx, cy, cx + dx, cy + dy], fill=AMBER, width=5)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=AMBER)
    for r in range(2):
        for col in range(3):
            wx = x + 20 + col * 22
            wy = y + 44 + r * 22
            d.rectangle([wx, wy, wx + 12, wy + 14], fill=WHITE)


def icon_ballot(d, x, y, w, h, c):
    d.rectangle([x + 12, y + 34, x + w - 12, y + h - 8], fill=c)
    d.rectangle([x + 8, y + 28, x + w - 8, y + 40], fill=c)
    d.rectangle([x + 30, y + 4, x + w - 30, y + 34], fill=WHITE, outline=c, width=3)
    d.line([x + 38, y + 16, x + w - 38, y + 16], fill=c, width=4)
    d.line([x + 38, y + 24, x + w - 44, y + 24], fill=c, width=4)
    d.polygon([(x + w / 2 - 12, y + 52), (x + w / 2 + 12, y + 52),
               (x + w / 2, y + 70)], fill=WHITE)


def icon_two_circles(d, x, y, w, h, c):
    d.ellipse([x + 2, y + 14, x + 58, y + 70], outline=c, width=7)
    d.ellipse([x + w - 58, y + 14, x + w - 2, y + 70], outline=RED, width=7)
    d.ellipse([x + 22, y + 34, x + 38, y + 50], fill=c)
    d.ellipse([x + w - 38, y + 34, x + w - 22, y + 50], fill=RED)
    d.line([x + 16, y + h - 8, x + w - 16, y + h - 8], fill=c, width=5)


def icon_chess(d, x, y, w, h, c):
    # pawn
    d.ellipse([x + 30, y + 2, x + 62, y + 34], fill=c)
    d.polygon([(x + 36, y + 32), (x + 56, y + 32), (x + 64, y + 58), (x + 28, y + 58)], fill=c)
    d.rectangle([x + 24, y + 58, x + 68, y + 68], fill=c)
    # board strip
    sq = 11
    for r in range(2):
        for col in range(8):
            bx = x + 2 + col * sq
            by = y + 72 + r * sq
            d.rectangle([bx, by, bx + sq, by + sq],
                        fill=c if (r + col) % 2 == 0 else WHITE, outline=c, width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 128], fill=INK)
    d.text((36, 18), "THE WORLD TODAY", font=font(FB, 52), fill=WHITE)
    d.text((38, 82), "FRIDAY · 4 DECEMBER 2026", font=font(FB, 34), fill=(255, 209, 102))
    d.text((W - 36, 30), "ONE DAY,", font=font(FB, 26), fill=WHITE, anchor="ra")
    d.text((W - 36, 62), "ONE PAGE", font=font(FB, 26), fill=WHITE, anchor="ra")

    # lead story, full width
    panel(d, (24, 144, W - 24, 356), "UNITED STATES · TECH", RED,
          "SENATE GRILLS NVIDIA CEO OVER CHIPS REACHING CHINA",
          "Jensen Huang pressed for three hours; admits computers with Nvidia chips were smuggled into China",
          icon_chip)

    # 2x2 grid
    panel(d, (24, 372, 504, 584), "INDIA", AMBER,
          "PARLIAMENT PASSES WOMEN'S QUOTA BILLS",
          "33% of seats for women; parliament to grow 50%",
          icon_dome)
    panel(d, (520, 372, W - 24, 584), "UKRAINE", BLUE,
          "KYIV MALL HIT, 4 KILLED",
          "Russian strike on shopping centre; 3rd day of attacks",
          icon_building_hit)
    panel(d, (24, 600, 504, 812), "ISRAEL", TEAL,
          "EISENKOT BID TO OUST NETANYAHU",
          "Coalition talks put challenger's push against the prime minister back on track",
          icon_ballot)
    panel(d, (520, 600, W - 24, 812), "ASIA DIPLOMACY", PURPLE,
          "KIM JONG UN VISITS CHINA",
          "First such state visit since 1982; G20 ahead 14–15 Dec",
          icon_two_circles)

    # sport, full width
    panel(d, (24, 828, W - 24, 972), "SPORT · CHESS", GREEN,
          "SINDAROV LEADS GUKESH 5–3",
          "World Championship in Geneva: Game 8 drawn, Game 9 played today",
          icon_chess)

    # footer
    d.text((36, 984), "Sources: Reuters · AP · USA Today · The Hindu BusinessLine · Chess.com",
           font=font(FR, 19), fill=GREY)

    img.save("entry.png", "PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
