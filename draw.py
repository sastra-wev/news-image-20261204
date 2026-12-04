"""Draw entry.png: a newspaper front page summing up Friday 4 December 2026.

Build-time only. This script uses Pillow, which the grader does not have;
the graded program is main.py, which copies the PNG this script renders.
Run:  python3 draw.py   ->   writes entry.png beside this file.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
PANEL = (255, 253, 247)
INK = (26, 26, 28)
FAINT = (120, 115, 100)
RED = (165, 32, 40)
BLUE = (38, 64, 110)
GREEN = (34, 102, 58)
OCHRE = (133, 88, 16)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(draw, text, fnt, width):
    """Greedy word wrap to lines that fit `width` pixels."""
    lines, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_block(draw, xy, text, fnt, fill, width, leading):
    """Draw wrapped text from xy; return the y just below it."""
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centered(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- icons
def icon_candle(d, x, y):
    d.rectangle([x + 16, y + 20, x + 30, y + 46], fill=(240, 236, 224), outline=INK, width=2)
    d.ellipse([x + 18, y + 2, x + 28, y + 20], fill=(240, 150, 40))
    d.ellipse([x + 21, y + 8, x + 25, y + 18], fill=(250, 210, 90))


def icon_scales(d, x, y):
    d.line([x + 23, y + 4, x + 23, y + 40], fill=INK, width=3)
    d.line([x + 4, y + 10, x + 42, y + 10], fill=INK, width=3)
    for cx in (8, 38):
        d.line([x + cx - 4, y + 10, x + cx, y + 26], fill=INK, width=2)
        d.line([x + cx + 4, y + 10, x + cx, y + 26], fill=INK, width=2)
        d.arc([x + cx - 8, y + 18, x + cx + 8, y + 34], 0, 180, fill=INK, width=2)
    d.rectangle([x + 12, y + 40, x + 34, y + 45], fill=INK)


def icon_train(d, x, y):
    d.rounded_rectangle([x + 6, y + 2, x + 40, y + 36], 6, fill=(70, 80, 95), outline=INK, width=2)
    d.rectangle([x + 11, y + 7, x + 35, y + 20], fill=(198, 220, 238))
    d.ellipse([x + 11, y + 26, x + 17, y + 32], fill=(250, 210, 90))
    d.ellipse([x + 29, y + 26, x + 35, y + 32], fill=(250, 210, 90))
    d.line([x + 2, y + 44, x + 20, y + 37], fill=INK, width=2)
    d.line([x + 44, y + 44, x + 26, y + 37], fill=INK, width=2)


def icon_thermo(d, x, y):
    d.ellipse([x + 26, y + 0, x + 44, y + 18], outline=(240, 150, 40), width=3)
    for dx, dy in ((-6, 8), (52, 8), (35, -6)):
        d.line([x + dx, y + dy, x + dx + (6 if dx < 20 else -6), y + dy], fill=(240, 150, 40), width=3)
    d.rounded_rectangle([x + 8, y + 6, x + 20, y + 34], 6, outline=INK, width=2)
    d.rectangle([x + 11, y + 12, x + 17, y + 34], fill=RED)
    d.ellipse([x + 4, y + 30, x + 24, y + 48], fill=RED)


def icon_picket(d, x, y):
    d.rectangle([x + 20, y + 18, x + 25, y + 46], fill=(120, 84, 40))
    d.rectangle([x + 4, y + 2, x + 42, y + 20], fill=PANEL, outline=INK, width=2)
    d.line([x + 9, y + 11, x + 37, y + 11], fill=RED, width=4)


def icon_chart(d, x, y):
    d.line([x + 4, y + 4, x + 4, y + 42], fill=INK, width=2)
    d.line([x + 4, y + 42, x + 44, y + 42], fill=INK, width=2)
    pts = [(8, 14), (18, 22), (26, 18), (34, 30), (42, 34)]
    d.line(pts, fill=RED, width=3)
    d.polygon([(42, 34), (34, 33), (40, 27)], fill=RED)


ICONS = {
    "candle": icon_candle,
    "scales": icon_scales,
    "train": icon_train,
    "thermo": icon_thermo,
    "picket": icon_picket,
    "chart": icon_chart,
}


# ---------------------------------------------------------------- panels
def story_panel(d, box, kicker, color, headline, summary, icon):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=PANEL, outline=FAINT, width=1)
    ICONS[icon](d, x1 - 56, y0 + 10)
    d.text((x0 + 16, y0 + 12), kicker, font=font(SANS_B, 19), fill=color)
    y = text_block(d, (x0 + 16, y0 + 42), headline, font(SANS_B, 26), INK, x1 - x0 - 32, 33)
    text_block(d, (x0 + 16, y + 4), summary, font(SANS, 19), (52, 52, 55), x1 - x0 - 32, 25)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Frame
    d.rectangle([16, 16, W - 16, H - 16], outline=INK, width=3)
    d.rectangle([24, 24, W - 24, H - 24], outline=INK, width=1)

    # Masthead
    centered(d, 40, "THE WORLD IN A DAY", font(SERIF_B, 60), INK)
    d.line([36, 118, W - 36, 118], fill=INK, width=2)
    d.line([36, 124, W - 36, 124], fill=INK, width=1)

    # Date band -- the day this page sums up, unmissable
    d.rectangle([36, 134, W - 36, 190], fill=INK)
    band = font(SANS_B, 38)
    label = "FRIDAY · 4 DECEMBER 2026"
    tw = d.textlength(label, font=band)
    d.text(((W - tw) / 2, 143), label, font=band, fill=(255, 255, 255))

    # ---- Lead story: Venezuela
    d.text((36, 208), "VENEZUELA — THE AMERICAS", font=font(SANS_B, 21), fill=RED)
    y = text_block(d, (36, 240), "GONZÁLEZ RETURNS HOME TO VENEZUELA",
                   font(SERIF_B, 46), INK, 640, 56)
    text_block(
        d, (36, y + 8),
        "Exiled opposition leader Edmundo González lands in Caracas after two "
        "years in Spain, following Maduro's removal from power. Crowds chanting "
        "'elections now' greet him, alongside Nobel laureate María Corina Machado.",
        font(SANS, 22), (52, 52, 55), 640, 29)

    # Lead illustration: plane coming in over a crowd
    ix0, iy0, ix1, iy1 = 700, 208, 988, 452
    d.rectangle([ix0, iy0, ix1, iy1], fill=(198, 220, 238), outline=FAINT, width=1)
    d.ellipse([ix1 - 74, iy0 + 16, ix1 - 30, iy0 + 60], fill=(240, 190, 60))
    # plane silhouette
    px, py = ix0 + 46, iy0 + 74
    d.polygon([(px, py + 26), (px + 128, py + 26), (px + 158, py + 40),
               (px + 128, py + 46), (px + 10, py + 46)], fill=(52, 60, 74))
    d.polygon([(px + 52, py + 26), (px + 84, py - 6), (px + 104, py - 6),
               (px + 92, py + 26)], fill=(52, 60, 74))
    d.polygon([(px + 6, py + 26), (px - 14, py + 2), (px + 4, py + 2),
               (px + 22, py + 26)], fill=(52, 60, 74))
    for wx in range(px + 22, px + 118, 16):
        d.ellipse([wx, py + 31, wx + 7, py + 38], fill=(198, 220, 238))
    # crowd
    for row, cy in enumerate((iy1 - 62, iy1 - 38)):
        for i, cx in enumerate(range(ix0 + 22, ix1 - 22, 26)):
            head = (165, 32, 40) if (i + row) % 4 == 0 else (52, 60, 74)
            d.ellipse([cx, cy, cx + 13, cy + 13], fill=head)
            d.rectangle([cx - 1, cy + 13, cx + 14, cy + 22], fill=head)
    d.rectangle([ix0, iy1 - 14, ix1, iy1], fill=(52, 60, 74))
    d.text((ix0 + 10, iy1 - 40), "CARACAS", font=font(SANS_B, 17), fill=(52, 60, 74))

    d.line([36, 470, W - 36, 470], fill=INK, width=2)

    # ---- Grid of four
    story_panel(d, (36, 486, 500, 648), "UKRAINE · WAR IN EUROPE", RED,
                "KYIV MOURNS AFTER DEADLY STRIKES",
                "Day of mourning for 13 killed in three days of Russian strikes. "
                "Berlin pledges air-defence missiles after a drone hits its Kyiv embassy.",
                "candle")
    story_panel(d, (524, 486, 988, 648), "SOUTH KOREA · ASIA", BLUE,
                "YOON'S JAIL TERM CUT TO 23 YEARS",
                "An appeals court reduces the ex-president's sentence in the North "
                "Korea drone case tied to his failed martial-law bid.",
                "scales")
    story_panel(d, (36, 664, 500, 826), "NORTH KOREA · ASIA", BLUE,
                "KIM RETURNS FROM CHINA VISIT",
                "Kim Jong Un crosses home by armoured train at dawn after talks "
                "with Xi Jinping in Beijing on deepening ties.",
                "train")
    story_panel(d, (524, 664, 988, 826), "CLIMATE · THE WORLD", GREEN,
                "SUPER EL NIÑO TO LAST INTO 2027",
                "The WMO warns the supersized El Niño will persist into 2027, "
                "prolonging extreme-weather risks around the world.",
                "thermo")

    # ---- Mini band: Italy + markets
    story_panel(d, (36, 842, 500, 928), "ITALY · EUROPE", (96, 52, 120),
                "GENERAL STRIKE STOPS ITALY",
                "Trains, ports and schools halt in a nationwide walkout.", "picket")
    story_panel(d, (524, 842, 988, 928), "MARKETS · THE WORLD", OCHRE,
                "OIL SLIDES, BITCOIN STEADIES",
                "Brent falls $2 to $92.94; bitcoin holds near $93k as US jobs data looms.", "chart")

    # ---- Footer ticker
    d.rectangle([36, 942, W - 36, 990], fill=INK)
    text_block(d, (52, 952),
               "ALSO TODAY — India passes the 33% women's reservation bill · "
               "Serbia's ruling party to boycott its presidential election · "
               "Iran claims a tanker hit a mine in Hormuz",
               font(SANS_B, 17), (255, 255, 255), W - 104, 22)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, optimize=True)
    print("wrote", out, out.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
