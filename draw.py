from pathlib import Path
import math

from PIL import Image, ImageDraw, ImageFont


SIZE = 1024
BACKGROUND = (14, 20, 31)
PANEL = (25, 34, 48)
BORDER = (49, 63, 82)
TEXT = (240, 244, 248)
MUTED = (160, 174, 187)
ACCENT = (255, 110, 52)
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

STORIES = [
    (
        "THANKSGIVING STORM SLAMS US COASTS",
        "Powerful storm battered the East Coast, cutting power to 300,000+",
        "and cancelling over 1,000 Thanksgiving flights.",
    ),
    (
        "RUSSIAN MISSILES HIT KYIV MALL",
        "A ballistic strike on a shopping centre wounded seven; Zelenskiy warns",
        "a new mass attack is being prepared.",
    ),
    (
        "EU LEADERS HOLD SPECIAL SUMMIT",
        "Special European Council met in Brussels 26-27 November",
        "to weigh defence and Ukraine support.",
    ),
    (
        "TRUMP CALLS GROWTH DATA 'FAKE'",
        "President Trump demanded an investigation of the third-quarter GDP",
        "figures released before the midterms.",
    ),
    (
        "TRADING PARTNERS HIT BACK AT TARIFFS",
        "China and other partners pushed back against the US plan",
        "to tax 14 economies; Mexico left undecided.",
    ),
    (
        "TRUMP RESISTS NETANYAHU ON IRAN",
        "Trump rebuffed Israel's push for military action over Iran's",
        "alleged chemical weapons programme.",
    ),
]

REGIONS = ["US", "UKRAINE", "EU", "US", "GLOBAL", "MIDEAST"]


def font(size):
    return ImageFont.truetype(FONT_PATH, size)


def text_width(draw, value, face):
    return draw.textbbox((0, 0), value, font=face)[2]


def storm_swirl(draw, x, y, colour):
    draw.arc((x, y + 3, x + 28, y + 25), 150, 360, fill=colour, width=3)
    draw.line((x + 4, y + 21, x + 21, y + 8), fill=colour, width=3)


def missile_flame(draw, x, y, colour):
    draw.polygon(((x + 3, y + 24), (x + 24, y + 12), (x + 3, y + 4)), fill=colour)
    draw.line((x + 24, y + 12, x + 26, y + 3), fill=colour, width=3)


def star_ring(draw, x, y, colour):
    for angle in range(0, 360, 60):
        cx = x + 14 + 10 * math.cos(math.radians(angle))
        cy = y + 14 + 10 * math.sin(math.radians(angle))
        draw.polygon(
            [
                (cx, cy - 4),
                (cx + 1.6, cy - 1.6),
                (cx + 4, cy),
                (cx + 1.6, cy + 1.6),
                (cx, cy + 4),
                (cx - 1.6, cy + 1.6),
                (cx - 4, cy),
                (cx - 1.6, cy - 1.6),
            ],
            fill=colour,
        )


def chart_line(draw, x, y, colour):
    draw.line((x + 3, y + 6, x + 13, y + 17, x + 20, y + 10, x + 25, y + 22), fill=colour, width=3)
    draw.polygon(((x + 20, y + 17), (x + 25, y + 22), (x + 19, y + 23)), fill=colour)


def opposing_arrows(draw, x, y, colour):
    draw.line((x + 4, y + 8, x + 24, y + 8), fill=colour, width=3)
    draw.polygon(((x + 2, y + 8), (x + 9, y + 4), (x + 9, y + 12)), fill=colour)
    draw.line((x + 24, y + 20, x + 4, y + 20), fill=colour, width=3)
    draw.polygon(((x + 26, y + 20), (x + 19, y + 16), (x + 19, y + 24)), fill=colour)


def scales_arrows(draw, x, y, colour):
    draw.line((x + 14, y + 4, x + 14, y + 24), fill=colour, width=3)
    draw.line((x + 4, y + 14, x + 24, y + 14), fill=colour, width=3)
    draw.polygon(((x + 14, y + 2), (x + 10, y + 9), (x + 18, y + 9)), fill=colour)
    draw.polygon(((x + 26, y + 14), (x + 19, y + 10), (x + 19, y + 18)), fill=colour)


GLYPHS = [
    storm_swirl,
    missile_flame,
    star_ring,
    chart_line,
    opposing_arrows,
    scales_arrows,
]


def render(path):
    image = Image.new("RGB", (SIZE, SIZE), BACKGROUND)
    draw = ImageDraw.Draw(image)

    draw.rectangle((60, 50, 964, 56), fill=ACCENT)
    draw.text((60, 76), "FRIDAY 27 NOVEMBER 2026", font=font(61), fill=TEXT)
    draw.text((60, 154), "THE DAY IN SIX STORIES", font=font(29), fill=ACCENT)
    draw.text((60, 198), "World news desk", font=font(22), fill=MUTED)

    card_top = 248
    card_height = 104
    gap = 10
    for index, (title, first_line, second_line) in enumerate(STORIES):
        left = 60
        top = card_top + index * (card_height + gap)
        right = left + 904
        bottom = top + card_height
        region = REGIONS[index]
        region_face = font(15)
        region_width = text_width(draw, region, region_face)
        chip_right = right - 18
        chip_left = chip_right - region_width - 23
        draw.rectangle((left, top, right, bottom), fill=PANEL, outline=BORDER, width=2)
        draw.rectangle((left, top, left + 5, bottom), fill=ACCENT)
        GLYPHS[index](draw, left + 27, top + 38, ACCENT)
        draw.text((left + 68, top + 38), f"{index + 1:02d}", font=font(24), fill=ACCENT)
        draw.text((left + 100, top + 20), title, font=font(24), fill=TEXT)
        draw.rounded_rectangle(
            (chip_left, top + 22, chip_right, top + 44),
            radius=11,
            outline=ACCENT,
            width=2,
        )
        draw.text((chip_left + 11, top + 25), region, font=region_face, fill=ACCENT)
        draw.text((left + 112, top + 52), first_line, font=font(18), fill=MUTED)
        draw.text((left + 112, top + 74), second_line, font=font(18), fill=MUTED)

    draw.rectangle((60, 946, 964, 952), fill=BORDER)
    draw.text((60, 968), "WORLD DESK • Friday, November 27, 2026", font=font(21), fill=MUTED)
    draw.rectangle((940, 967, 964, 992), fill=ACCENT)

    Path(path).parent.mkdir(parents=True, exist_ok=True)
    image.save(path, format="PNG", optimize=True)


if __name__ == "__main__":
    render("entry.png")
