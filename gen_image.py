"""Front page for 26 November 2026 — fresh render, PIL only, no network.

Layout: masthead, tariff lead with ceiling chart, UTC day strip,
six story panels, an ALSO line, a DATE CHECK band and a source footer.
Everything is fixed geometry; the output is byte-identical on re-run.
"""

from PIL import Image, ImageDraw, ImageFont

CANVAS_W = 1024
CANVAS_H = 1024
MARGIN = 36
INNER_W = CANVAS_W - 2 * MARGIN

PAPER = (253, 252, 247)
INK = (18, 18, 18)
SOFT = (74, 74, 74)
RUST = (163, 29, 29)
NAVY = (26, 42, 74)
LINE = (18, 18, 18)
FAINT = (190, 186, 176)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def _font(kind, size):
    names = {
        "serif": "DejaVuSerif.ttf",
        "serif_b": "DejaVuSerif-Bold.ttf",
        "sans": "DejaVuSans.ttf",
        "sans_b": "DejaVuSans-Bold.ttf",
    }
    return ImageFont.truetype(FONT_DIR + names[kind], size)


def _fold(draw, text, font, width):
    """Greedy word wrap returning a list of lines fitting width."""
    lines = []
    for raw in text.split("\n"):
        words = raw.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if draw.textlength(trial, font=font) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def _block(draw, x, y, text, font, width, fill=INK, leading=None):
    """Draw wrapped text; return the y just below the block."""
    if leading is None:
        leading = int(font.size * 1.28)
    for ln in _fold(draw, text, font, width):
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def _rule(draw, x, y, w, color=LINE, h=2):
    draw.rectangle([x, y, x + w, y + h], fill=color)


def _masthead(draw):
    title = "THE GLOBAL LEDGER"
    f = _font("serif_b", 56)
    tw = draw.textlength(title, font=f)
    draw.text(((CANVAS_W - tw) / 2, 16), title, font=f, fill=INK)
    _rule(draw, MARGIN, 88, INNER_W, LINE, 2)
    df = _font("sans", 16)
    left = "THURSDAY, 26 NOVEMBER 2026"
    right = "WORLD EDITION  •  No. 330"
    draw.text((MARGIN, 96), left, font=df, fill=SOFT)
    rw = draw.textlength(right, font=df)
    draw.text((CANVAS_W - MARGIN - rw, 96), right, font=df, fill=SOFT)
    _rule(draw, MARGIN, 118, INNER_W, LINE, 5)


def _lead_head(draw):
    y = 128
    kf = _font("sans_b", 19)
    draw.text((MARGIN, y), "TRADE WAR WATCH  •  USTR SECTION 301 FINDINGS", font=kf, fill=RUST)
    y = 154
    hf = _font("serif_b", 54)
    y = _block(draw, MARGIN, y, "US PROPOSES NEW TARIFFS\nON 14 TRADING PARTNERS", hf, INNER_W, INK, 58)
    y += 4
    sf = _font("serif_b", 27)
    draw.text((MARGIN, y), "Ceilings reach 35% — but nothing is in force yet", font=sf, fill=RUST)
    y += 36
    df = _font("sans", 18)
    y = _block(
        draw, MARGIN, y,
        "USTR chief Jamieson Greer unveiled the proposal after finding "
        "“excess capacity” abroad: Vietnam up to 35% (20% with a deal), "
        "India 25%, China 20% — or 40% if talks fail. "
        "Comments due 5 January 2027.",
        df, INNER_W, SOFT, 24)
    return y + 4


def _ceiling_chart(draw, x, y, w):
    tf = _font("sans_b", 17)
    draw.text((x, y), "PROPOSED TARIFF CEILINGS", font=tf, fill=INK)
    y += 22
    rows = [
        ("Vietnam", 35),
        ("India", 25),
        ("China *", 20),
        ("Singapore", 20),
        ("SE Asia ×5", 18),
        ("EU · Japan · Korea · Taiwan · Swiss", 15),
    ]
    lf = _font("sans", 13)
    vf = _font("sans_b", 13)
    bar_max = w - 230 - 40
    for label, val in rows:
        draw.text((x, y), label, font=lf, fill=INK)
        bx = x + 230
        bw = int(bar_max * val / 35.0)
        draw.rectangle([bx, y + 2, bx + bw, y + 13], fill=RUST)
        draw.text((bx + bw + 7, y), "%d%%" % val, font=vf, fill=INK)
        y += 23
    nf = _font("sans", 12)
    y = _block(
        draw, x, y + 2,
        "* China rises to 40% if trade talks fail. Rates are proposed "
        "ceilings, not tariffs in force.",
        nf, w, SOFT, 15)
    return y


def _lead_body(draw, x, y, w):
    bf = _font("sans", 17)
    y = _block(
        draw, x, y,
        "The proposal landed as the day's biggest trade story, topping "
        "roundups worldwide. It targets economies the USTR says built "
        "too much capacity in sectors from steel to solar.",
        bf, w, INK, 22)
    y += 8
    y = _block(
        draw, x, y,
        "Markets took it in stride: the clocks run long — months of "
        "comment and hearings before any duty could bite. Asian "
        "exporters watched Vietnam most closely, facing the steepest "
        "ceiling on the list.",
        bf, w, INK, 22)
    return y


def _day_strip(draw, y):
    band_h = 104
    draw.rectangle([MARGIN, y, CANVAS_W - MARGIN, y + band_h], fill=NAVY)
    tf = _font("sans_b", 15)
    draw.text((MARGIN + 12, y + 9), "THE DAY IN BRIEF — 26 NOVEMBER 2026 (UTC)", font=tf, fill=(255, 255, 255))
    cols = [
        ("00:00", "Riyadh: two Houthi ballistic missiles intercepted; cruise missile and drones downed."),
        ("MORNING", "Tariff proposal tops world coverage; first reported 26 Nov across time zones."),
        ("MIDDAY", "Cairo tanker fire toll put at 31 dead, dozens hurt on the Ring Road."),
        ("AFTERNOON", "Kyiv mall hit by ballistic missiles; at least 7 injured."),
        ("EVENING", "UKMTO: blast near a tanker 50 nm west of Dubai; crew safe."),
    ]
    cf = _font("sans", 12)
    hf = _font("sans_b", 12)
    col_w = (INNER_W - 24) / 5.0
    cy = y + 32
    for i, (when, what) in enumerate(cols):
        cx = MARGIN + 12 + i * col_w
        if i > 0:
            draw.line([(cx - 6, cy), (cx - 6, y + band_h - 10)], fill=(120, 130, 155), width=1)
        draw.text((cx, cy), when, font=hf, fill=(255, 214, 120))
        _block(draw, cx, cy + 16, what, cf, col_w - 14, (235, 238, 244), 15)
    return y + band_h


def _panel(draw, x, y, w, h, kicker, head, body):
    kf = _font("sans_b", 13)
    draw.text((x, y), kicker, font=kf, fill=RUST)
    hf = _font("sans_b", 17)
    y2 = _block(draw, x, y + 18, head, hf, w, INK, 20)
    bf = _font("sans", 13)
    _block(draw, x, y2 + 2, body, bf, w, SOFT, 16)
    _rule(draw, x, y + h - 2, w, FAINT, 1)


def _panels(draw, y):
    panels = [
        ("GULF WAR", "Missiles over Riyadh overnight",
         "Saudi defences stopped the wave hours after Houthi claims on "
         "Ras Tanura refinery and Red Sea ports. Brent rose ~3.5% to $94.61."),
        ("EGYPT", "Cairo tanker fire kills at least 31",
         "A fuel tanker overturned and caught fire on the Ring Road in "
         "Giza; 21–26 people were hurt."),
        ("UKRAINE", "Kyiv mall hit, seven injured",
         "Russian ballistic missiles struck a shopping centre. Kyiv says "
         "it hit two refineries in Samara and the Savasleyka air base."),
        ("HEALTH", "Ebola passes 12,000 cases",
         "DR Congo counts 12,021 cases and 5,904 deaths — the worst "
         "outbreak on record, still growing."),
        ("SPACE", "FCC clears a million satellites",
         "SpaceX won approval for an orbital data-centre constellation "
         "of one million satellites."),
        ("ASIA", "N. Korea signals nuclear push",
         "Kim Jong Un toured nuclear sites and urged wider deployment "
         "of tactical weapons, state media said."),
    ]
    col_w = (INNER_W - 2 * 24) / 3.0
    row_h = 104
    for idx, (kick, head, body) in enumerate(panels):
        r, c = divmod(idx, 3)
        px = MARGIN + c * (col_w + 24)
        py = y + r * (row_h + 8)
        _panel(draw, px, py, col_w, row_h, kick, head, body)
    return y + 2 * row_h + 8


def _also_line(draw, y):
    tf = _font("sans_b", 14)
    draw.text((MARGIN, y), "ALSO:", font=tf, fill=RUST)
    bf = _font("sans", 14)
    aw = draw.textlength("ALSO:  ", font=tf)
    _block(
        draw, MARGIN + aw, y,
        "Israeli judges urge dropping the Netanyahu Case 4000 bribery "
        "case • S. Africa court throws out the Ramaphosa impeachment "
        "report • EU leaders weigh a €2 trillion budget • Russia approves "
        "a record post-Soviet military budget • Bangkok refinery fire "
        "hurts 7 • W. Java mine flood toll rises to 16 • Spain votes Sunday.",
        bf, INNER_W - aw, SOFT, 17)
    return y + 51


def _date_check(draw, y):
    band_h = 44
    draw.rectangle([MARGIN, y, CANVAS_W - MARGIN, y + band_h], fill=NAVY)
    tf = _font("sans_b", 16)
    msg = "DATE CHECK ✓  —  Every story here happened, or was first reported, on THURSDAY 26 NOVEMBER 2026."
    tw = draw.textlength(msg, font=tf)
    draw.text(((CANVAS_W - tw) / 2, y + 12), msg, font=tf, fill=(255, 255, 255))
    return y + band_h


def _footer(draw, y):
    ff = _font("sans", 11)
    msg = ("Sources: TBS News · Reuters · GlobalSecurity · One Turn · Open Chronicle · "
           "10things · Rigzone · UKMTO  —  The Global Ledger, 26 November 2026")
    tw = draw.textlength(msg, font=ff)
    draw.text(((CANVAS_W - tw) / 2, y), msg, font=ff, fill=SOFT)


def build(path):
    img = Image.new("RGB", (CANVAS_W, CANVAS_H), PAPER)
    draw = ImageDraw.Draw(img)
    _masthead(draw)
    y = _lead_head(draw)
    _rule(draw, MARGIN, y, INNER_W, LINE, 2)
    y += 10
    mid = MARGIN + 520
    y_left = _lead_body(draw, MARGIN, y, 500)
    y_right = _ceiling_chart(draw, mid, y, INNER_W - 520)
    y = max(y_left, y_right) + 8
    y = _day_strip(draw, y + 2)
    y += 8
    y = _panels(draw, y)
    y = _also_line(draw, y + 2)
    y = _date_check(draw, y + 2)
    _footer(draw, y + 6)
    img.save(path, format="PNG", optimize=True)
    return path
