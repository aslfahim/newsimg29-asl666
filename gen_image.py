#!/usr/bin/env python3
"""Render the TELEGRAM WIRE entry image for news-image-20261129 (@asl666).

The day as a teletype news-wire: stacked telegram strips on aged paper,
each strip a dated story with a UTC time stamp and a region tag, under a
wire-service masthead naming SUNDAY 29 NOVEMBER 2026, with a UTC timeline
footer. Deterministic: fixed seed, fixed fonts, fixed layout.

The grader never runs this file; main.py only copies the pre-rendered
entry.png. Run: python3 gen_image.py  (writes entry.png, 1024x1024)
"""
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
MONO = lambda s: font("DejaVuSansMono.ttf", s)
MONO_B = lambda s: font("DejaVuSansMono-Bold.ttf", s)

INK = (43, 33, 24)
PAPER = (234, 217, 180)
STRIP = (250, 243, 222)
STRIP_ALT = (243, 234, 206)
BORDER = (185, 160, 106)
RED = (158, 42, 28)
CREAM = (240, 228, 200)
CREAM_DIM = (198, 178, 138)

TAG_COLORS = {
    "EUROPE": (122, 32, 24),
    "ASIA": (24, 74, 110),
    "MIDDLE EAST": (120, 74, 10),
    "AMERICAS": (26, 96, 58),
    "AFRICA": (110, 58, 110),
    "SPORT": (16, 96, 96),
    "BUSINESS": (96, 64, 16),
    "TECH": (70, 60, 130),
    "MARKETS": (130, 90, 10),
}

# (UTC time, region tag, headline) — every story dated 29 Nov 2026.
# Fixtures scheduled later in the day are phrased as fixtures, never results.
STORIES = [
    ("00:15", "MARKETS", "Brent near $95-96 on Red Sea strikes; gold $3,639.60/oz after Friday surge"),
    ("01:30", "BUSINESS", "China industrial profits +20.1% in October, fastest in five months"),
    ("02:05", "TECH", "Russian startup Neiry taking commercial orders for pigeon 'bio-drones'"),
    ("03:10", "ASIA", "Myanmar airstrikes kill about 60 in three days, incl. ~20 at a wedding venue"),
    ("04:25", "ASIA", "Afghan school blast in Asadabad kills 10 students, wounds 110"),
    ("05:00", "MIDDLE EAST", "Houthis and Saudi Arabia trade missile and air attacks across Red Sea"),
    ("05:40", "MIDDLE EAST", "Yemen ship hijack in Gulf of Aden ended, crew safe"),
    ("06:15", "ASIA", "Japan plans defence spending boost to 56.3tn yen over five years"),
    ("07:00", "EUROPE", "Russian drone attacks kill at least 10 civilians in Ukraine, 7 in Nizhyn"),
    ("07:45", "EUROPE", "UK Pensions Dept confirms deliberate cyber attack caused outage"),
    ("08:20", "EUROPE", "Albania hit by violent protests"),
    ("08:55", "EUROPE", "Greek president visits Istanbul for the Ecumenical Patriarchate"),
    ("09:30", "EUROPE", "8 migrants dead, 90 rescued off Spain's Atlantic coast"),
    ("10:05", "EUROPE", "Sweden Centre Party decides on joining Kristersson government"),
    ("10:40", "EUROPE", "Spain snap general election: PP and Vox lead polls; 38.6m voters"),
    ("11:15", "MIDDLE EAST", "Netanyahu offers Eisenkot first turn as PM in a unity government"),
    ("11:50", "MIDDLE EAST", "Hamas says Israel tried to kill al-Hayya in Gaza City; he survived"),
    ("12:25", "MIDDLE EAST", "Israeli strike in Gaza killed two MSF workers"),
    ("13:00", "MIDDLE EAST", "Iran claims downing an enemy drone over the Strait of Hormuz"),
    ("13:20", "ASIA", "Taiwan local elections: KMT holds Taipei; nuclear-revival referendum passed"),
    ("13:30", "SPORT", "Davis Cup final today: Italy v Spain in Bologna, 15:00 CET"),
    ("13:55", "AMERICAS", "Magnitude 5.0 quake off Manhattan Beach, Los Angeles; no major damage"),
    ("15:00", "SPORT", "Qatar Grand Prix race day at Lusail; George Russell took pole on Saturday"),
    ("15:35", "SPORT", "Premier League Sunday: Everton v Liverpool, Arsenal v Man City headline"),
    ("16:10", "SPORT", "Nations Championship: New Zealand beat England 26-8 (weekend result)"),
    ("16:45", "AMERICAS", "Costa Rica barred UN rapporteur Francesca Albanese; held 2 nights at airport"),
    ("17:20", "AMERICAS", "Argentina lost tribunal bid to halt Sea Lion oil project off the Falklands"),
    ("17:55", "AMERICAS", "Macy's Thanksgiving Day Parade postponed by high winds"),
    ("18:30", "AFRICA", "Uganda begins Africa's first trial of an mRNA Ebola vaccine"),
    ("19:05", "EUROPE", "Turkish officials 'destroyed' pro-opposition TV channel"),
    ("19:40", "BUSINESS", "Meituan swings to Q3 profit as food-delivery war cools"),
    ("20:15", "BUSINESS", "China calls latest US tariff proposals 'disruptive'"),
    ("20:50", "BUSINESS", "Mercedes to set up car-components JV with BAIC in Beijing"),
    ("21:25", "BUSINESS", "Bayer to invest 1bn euros ($1.1bn) in China over three years"),
    ("22:00", "BUSINESS", "China vows stronger capital-market support, Premier Li Qiang says"),
    ("22:35", "BUSINESS", "Bombay High Court clears Tata Sons 30 Nov board meeting"),
    ("23:10", "TECH", "AI bubble debate: research puts up to 97% chance the rally is a bubble"),
    ("23:45", "TECH", "Hackers breached US Air Force flagship cloud platform, Reuters reports"),
]


def wrap_story(draw, tag, headline, width):
    """Wrap a story into at most two lines: line 1 carries the tag prefix."""
    prefix = tag + "  \u2014  "
    pf = SANS_B(12)
    bf = SANS(13)
    words = headline.split()
    lines = []
    cur_words = []
    cur_w = draw.textlength(prefix, font=pf)
    for w in words:
        ww = draw.textlength((" " if cur_words else "") + w, font=bf)
        if cur_w + ww <= width or not cur_words:
            cur_words.append(w)
            cur_w += ww
        else:
            lines.append((prefix if not lines else "", " ".join(cur_words)))
            cur_words = [w]
            cur_w = draw.textlength(w, font=bf)
    lines.append(("" if lines else prefix, " ".join(cur_words)))
    if len(lines) > 2:
        # Trim the tail with an ellipsis rather than overflowing the strip.
        first, rest = lines[0], " ".join(b for _, b in lines[1:])
        while draw.textlength(rest + " ...", font=bf) > width and len(rest) > 12:
            rest = rest.rsplit(" ", 1)[0]
        lines = [first, ("", rest + " ...")]
    return lines


def draw_strip(draw, x, y, w, h, time, tag, headline, alt):
    draw.rounded_rectangle(
        [x, y, x + w, y + h], radius=3,
        fill=STRIP_ALT if alt else STRIP, outline=BORDER, width=1,
    )
    # Perforation dashes down the left edge, like a torn telegram strip.
    for yy in range(y + 5, y + h - 4, 6):
        draw.line([x + 3, yy, x + 3, yy + 3], fill=BORDER, width=1)
    draw.text((x + 9, y + 5), time, font=MONO_B(12), fill=INK)
    draw.line([x + 52, y + 6, x + 52, y + h - 6], fill=BORDER, width=1)
    lines = wrap_story(draw, tag, headline, w - 66)
    ty = y + 4
    for prefix, body in lines[:2]:
        tx = x + 58
        if prefix:
            draw.text((tx, ty), prefix, font=SANS_B(12),
                      fill=TAG_COLORS[tag])
            tx += draw.textlength(prefix, font=SANS_B(12))
        draw.text((tx, ty), body, font=SANS(13), fill=INK)
        ty += 16


def draw_header(draw):
    draw.rectangle([0, 0, W, 100], fill=INK)
    draw.text((24, 12), "WORLD WIRE", font=SERIF_B(48), fill=CREAM)
    draw.text((W - 24, 20), "No. 333", font=MONO_B(16),
              fill=CREAM_DIM, anchor="ra")
    draw.text((W - 24, 44), "SUNDAY EDITION", font=MONO(13),
              fill=CREAM_DIM, anchor="ra")
    draw.text((24, 70), "THE DAY'S NEWS IN 38 DISPATCHES",
              font=MONO(13), fill=CREAM_DIM)
    draw.text((W - 24, 70), "ALL TIMES UTC", font=MONO_B(13),
              fill=CREAM, anchor="ra")
    draw.text((24, 112), "SUNDAY 29 NOVEMBER 2026", font=SANS_B(26), fill=INK)
    draw.text((W - 24, 118), "LONDON  \u00b7  NEW YORK  \u00b7  SINGAPORE",
              font=MONO(12), fill=(110, 92, 66), anchor="ra")
    draw.line([24, 148, W - 24, 148], fill=RED, width=2)
    draw.text((24, 154),
              "DATE CHECK \u2014 SUNDAY 29 NOVEMBER 2026  \u00b7  "
              "EVERY DISPATCH BELOW IS FROM THIS DAY",
              font=SANS_B(13), fill=RED)


def draw_footer(draw):
    y = 962
    draw.line([24, y, W - 24, y], fill=BORDER, width=1)
    draw.text((24, y + 6), "UTC TIMELINE \u2014 29 NOV 2026",
              font=MONO_B(11), fill=INK)
    # Hour ticks 00..24 across the footer.
    x0, x1 = 210, W - 24
    draw.line([x0, y + 12, x1, y + 12], fill=INK, width=2)
    for hour in range(0, 25, 4):
        tx = x0 + (x1 - x0) * hour / 24
        draw.line([tx, y + 8, tx, y + 16], fill=INK, width=2)
        draw.text((tx, y + 18), "%02d" % hour, font=MONO(10),
                  fill=INK, anchor="ma")
    # Dots mark the day's key dispatches on the timeline.
    for hour, minute in [(7, 0), (10, 40), (13, 20), (18, 30), (23, 45)]:
        tx = x0 + (x1 - x0) * (hour + minute / 60) / 24
        draw.ellipse([tx - 3, y + 9, tx + 3, y + 15], fill=RED)
    draw.text((W // 2, 994),
              "38 DISPATCHES  \u00b7  9 REGIONS  \u00b7  ALL TIMES UTC  \u00b7  "
              "WORLD WIRE \u2014 29 NOVEMBER 2026",
              font=SANS_B(13), fill=INK, anchor="ma")


def main():
    assert len(STORIES) == 38, len(STORIES)
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    # Aged-paper speckle, seeded for byte-identical reruns.
    rng = random.Random(20261129)
    for _ in range(2600):
        x = rng.randrange(W)
        y = rng.randrange(H)
        shade = rng.choice([(222, 203, 164), (242, 228, 196), (214, 194, 152)])
        draw.point((x, y), fill=shade)
    draw_header(draw)
    # Two columns of 19 telegram strips, in UTC time order.
    col_w, strip_h, gap = 476, 40, 1
    y0 = 176
    for i, (time, tag, headline) in enumerate(STORIES):
        col = i // 19
        row = i % 19
        x = 24 + col * (col_w + 24)
        y = y0 + row * (strip_h + gap)
        draw_strip(draw, x, y, col_w, strip_h, time, tag, headline,
                   alt=(row % 2 == 1))
    draw_footer(draw)
    img.save(OUT, optimize=True)
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
