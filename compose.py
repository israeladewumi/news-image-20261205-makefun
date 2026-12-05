"""Build the Saturday 5 December 2026 front page at 1024 by 1024 pixels.

The page carries five Saturday stories over editorial artwork in art/,
with the Gambia marble-vote panel drawn here in code. Headlines and
captions use only figures reported on 5 December 2026.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ART_DIR = os.path.join(HERE, "art")

HORMUZ_ART = os.path.join(
    ART_DIR, "media-generation-hormuz-panel-0-543ca547-3a36-4029-a157-e790e47037c9.webp"
)
MINE_ART = os.path.join(
    ART_DIR,
    "media-generation-pakistan-mine-panel-0-2de139e9-e55c-4597-8057-69eafafef30f.webp",
)
GAZA_ART = os.path.join(
    ART_DIR, "media-generation-gaza-flood-panel-0-c86a23d8-5afd-4205-b51b-7fefcda3c5ff.webp"
)
UKRAINE_ART = os.path.join(
    ART_DIR,
    "media-generation-ukraine-strike-panel-0-3a466e8e-bdb8-4f94-8acc-48d408a4a3f1.webp",
)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (248, 243, 233)
INK = (26, 26, 31)
ACCENT = (176, 32, 40)
NAVY = (20, 42, 82)
MUTED = (82, 82, 88)
WHITE = (255, 255, 255)

PAGE = 1024
MARGIN = 26
CONTENT_W = PAGE - 2 * MARGIN

canvas = Image.new("RGB", (PAGE, PAGE), PAPER)
pen = ImageDraw.Draw(canvas)


def load_font(path, size):
    return ImageFont.truetype(path, size)


def cropped(path, box_w, box_h, focus_x=0.5, focus_y=0.5):
    """Resize art to cover the box, then crop around the focus point."""
    source = Image.open(path).convert("RGB")
    scale = max(box_w / source.width, box_h / source.height)
    new_w = round(source.width * scale)
    new_h = round(source.height * scale)
    resized = source.resize((new_w, new_h), Image.LANCZOS)
    left = round((new_w - box_w) * focus_x)
    top = round((new_h - box_h) * focus_y)
    return resized.crop((left, top, left + box_w, top + box_h))


def wrapped_lines(text, font, max_width):
    lines = []
    current = ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if pen.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_tag(x, y, label):
    font = load_font(SANS_BOLD, 16)
    width = pen.textlength(label, font=font) + 16
    pen.rectangle([x, y, x + width, y + 24], fill=ACCENT)
    pen.text((x + 8, y + 3), label, font=font, fill=WHITE)
    return y + 30


def story_block(x, y, width, image_h, art_path, tag, headline, caption,
                head_size=25, cap_size=17, focus_y=0.5):
    """Draw one story: artwork, tag, headline and caption. Returns next y."""
    if art_path is not None:
        canvas.paste(cropped(art_path, width, image_h, 0.5, focus_y), (x, y))
        pen.rectangle([x, y, x + width - 1, y + image_h - 1], outline=INK, width=2)
    cursor = y + image_h + 7
    cursor = draw_tag(x, cursor, tag)
    head_font = load_font(SERIF_BOLD, head_size)
    for line in wrapped_lines(headline, head_font, width):
        pen.text((x, cursor), line, font=head_font, fill=INK)
        cursor += head_size + 3
    cap_font = load_font(SANS_REG, cap_size)
    for line in wrapped_lines(caption, cap_font, width):
        pen.text((x, cursor), line, font=cap_font, fill=MUTED)
        cursor += cap_size + 4
    return cursor


def gambia_panel(x, y, width, height):
    """Draw the marble-and-drum vote: three colour drums, a falling marble."""
    pen.rectangle([x, y, x + width, y + height], fill=(243, 236, 214), outline=INK, width=2)
    pen.rectangle([x + 2, y + 2, x + width - 2, y + 34], fill=(250, 199, 120))
    drum_colours = [(176, 32, 40), (32, 92, 168), (34, 128, 84)]
    drum_w = 74
    gap = (width - 3 * drum_w) // 4
    base_y = y + height - 8
    for index, colour in enumerate(drum_colours):
        dx = x + gap + index * (drum_w + gap)
        top_y = y + 38
        pen.rectangle([dx + 26, top_y - 14, dx + 48, top_y + 4], fill=(90, 90, 96))
        pen.rectangle([dx, top_y, dx + drum_w, base_y], fill=colour)
        pen.rectangle([dx, top_y, dx + drum_w, top_y + 10], fill=(60, 60, 66))
        pen.ellipse([dx + 25, top_y + 16, dx + 49, top_y + 40], fill=WHITE)
    marble_x = x + gap + 37
    pen.ellipse([marble_x - 9, y + 12, marble_x + 9, y + 30], fill=(20, 42, 82))
    pen.line([marble_x, y + 32, marble_x, y + 42], fill=(20, 42, 82), width=3)
    bell_x = x + width - 58
    pen.polygon(
        [(bell_x, y + 14), (bell_x + 14, y + 30), (bell_x - 14, y + 30)],
        fill=(212, 160, 32),
    )
    pen.ellipse([bell_x - 4, y + 30, bell_x + 4, y + 38], fill=(212, 160, 32))
    for radius in (20, 30):
        pen.arc(
            [bell_x - radius, y + 24 - radius, bell_x + radius, y + 24 + radius],
            start=300, end=60, fill=(212, 160, 32), width=3,
        )


def masthead():
    pen.text((MARGIN, 8), "THE WORLD IN A DAY", font=load_font(SERIF_BOLD, 45), fill=INK)
    pen.text(
        (MARGIN, 60), "SATURDAY  ·  5 DECEMBER 2026",
        font=load_font(SANS_BOLD, 26), fill=ACCENT,
    )
    note = "FIVE STORIES · ONE FRONT PAGE"
    note_font = load_font(SANS_BOLD, 17)
    pen.text(
        (PAGE - MARGIN - pen.textlength(note, font=note_font), 64),
        note, font=note_font, fill=MUTED,
    )
    pen.line([MARGIN, 96, PAGE - MARGIN, 96], fill=INK, width=4)
    pen.line([MARGIN, 102, PAGE - MARGIN, 102], fill=INK, width=1)


def main():
    masthead()

    lead_end = story_block(
        MARGIN, 112, CONTENT_W, 156, HORMUZ_ART,
        "LEAD STORY · GULF CRISIS",
        "TANKERS HIT OFF UAE; IRAN CLAIMS F-16 FRIENDLY FIRE",
        "One tanker was hit early Saturday off Fujairah; a Friday strike off Dibba "
        "was also reported. The US says its F-16 pilot was rescued off Oman; "
        "the cause is under investigation.",
        head_size=30, cap_size=19, focus_y=0.72,
    )

    col_w = (CONTENT_W - 18) // 2
    row_y = lead_end + 8
    left_end = story_block(
        MARGIN, row_y, col_w, 98, MINE_ART,
        "HOSTAGE CRISIS",
        "FIVE KILLED, HOSTAGES HELD AT PAKISTAN MINE",
        "Militants held about two dozen hostages, including foreigners, "
        "at the Reko Diq copper-gold mine as forces secured more than 950 people.",
        head_size=24, cap_size=18, focus_y=0.55,
    )
    right_end = story_block(
        MARGIN + col_w + 18, row_y, col_w, 98, GAZA_ART,
        "HUMANITARIAN",
        "FLOODS SWAMP 12 GAZA CAMPS",
        "Overnight rains flooded camps sheltering more than 4,000 people, "
        "forcing families from waterlogged tents.",
        head_size=24, cap_size=18, focus_y=0.5,
    )

    bottom_y = max(left_end, right_end) + 8
    ukraine_w = 580
    ukraine_end = story_block(
        MARGIN, bottom_y, ukraine_w, 70, UKRAINE_ART,
        "WAR IN UKRAINE",
        "RUSSIAN STRIKES KILL AT LEAST 12 IN UKRAINE",
        "Missiles and 123 drones were launched overnight into "
        "Saturday; ballistic missiles hit Kyiv and the Kaniv dam.",
        head_size=24, cap_size=18, focus_y=0.45,
    )

    gambia_x = MARGIN + ukraine_w + 18
    gambia_w = PAGE - MARGIN - gambia_x
    gambia_panel(gambia_x, bottom_y, gambia_w, 70)
    gambia_end = story_block(
        gambia_x, bottom_y, gambia_w, 70, None,
        "ELECTION",
        "GAMBIA VOTES AS BARROW SEEKS THIRD TERM",
        "Some 1.1 million registered voters chose by dropping "
        "marbles into drums; results were expected Sunday night.",
        head_size=22, cap_size=17,
    )

    ticker_y = max(ukraine_end, gambia_end) + 8
    pen.line([MARGIN, ticker_y, PAGE - MARGIN, ticker_y], fill=INK, width=2)
    ticker = (
        "ALSO REPORTED SATURDAY — Late-Friday Fujian tunnel fire kills 26, "
        "the world's deadliest in years  ·  "
        "Saudi air defences down a Houthi missile and drone aimed at Riyadh  ·  "
        "Thu–Fri Plateau attacks kill at least 50, groups said Saturday"
    )
    ticker_font = load_font(SANS_BOLD, 16)
    ticker_y += 7
    for line in wrapped_lines(ticker, ticker_font, CONTENT_W):
        pen.text((MARGIN, ticker_y), line, font=ticker_font, fill=NAVY)
        ticker_y += 21

    footer = (
        "Reports of 5 December 2026 (Reuters, AP, AFP, Al Jazeera) · "
        "Illustrations are editorial artwork, not photographs"
    )
    pen.text((MARGIN, PAGE - 24), footer, font=load_font(SANS_REG, 13), fill=MUTED)

    out_path = os.path.join(HERE, "entry.png")
    canvas.save(out_path, optimize=True)
    print("saved", out_path, os.path.getsize(out_path), "bytes; ticker ends", ticker_y)


if __name__ == "__main__":
    main()
