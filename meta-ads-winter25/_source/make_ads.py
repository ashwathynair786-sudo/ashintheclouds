"""AGAPI Winter Sale Meta ads generator. Usage: python3 make_ads.py SRC_DIR FONT_DIR OUT_DIR [video]"""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC, FONTS, OUT = sys.argv[1:4]
VIDEO = len(sys.argv) > 4 and sys.argv[4] == "video"
CREAM = (247, 240, 230)
INK = (28, 24, 21)
SIZES = {"1x1": (1200, 1200), "4x5": (1440, 1800), "9x16": (1080, 1920)}
CODE = "WINTER25"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), int(size))


def serif(s): return font("bm11.ttf", s)
def serif_b(s): return font("bm11sb.ttf", s)
def mono(s): return font("dmmono.ttf", s)
def sans(s): return font("jost.ttf", s)


def cover(img, W, H, fx=0.5, fy=0.3, zoom=1.0):
    """Crop img to W:H. fx/fy = position of the crop window (0 = left/top, 1 = right/bottom)."""
    iw, ih = img.size
    s = max(W / iw, H / ih) * zoom
    nw, nh = int(iw * s + .5), int(ih * s + .5)
    im = img.resize((nw, nh), Image.LANCZOS)
    x = int((nw - W) * fx); y = int((nh - H) * fy)
    return im.crop((x, y, x + W, y + H))


def gradient(W, H, start, strength=0.72, color=(0, 0, 0)):
    """Transparent -> dark gradient from y=start*H to bottom."""
    g = Image.new("L", (1, H), 0)
    y0 = int(start * H)
    for y in range(y0, H):
        t = (y - y0) / max(1, H - y0)
        g.putpixel((0, y), int(255 * strength * (t ** 1.1)))
    g = g.resize((W, H))
    layer = Image.new("RGBA", (W, H), color + (0,))
    layer.putalpha(g)
    return layer


def tracked(draw, cx, y, text, f, fill, track=0.0, anchor_mid=True):
    """Draw letter-spaced text centred on cx. Returns height used."""
    sp = f.size * track
    widths = [draw.textlength(c, font=f) for c in text]
    total = sum(widths) + sp * (len(text) - 1)
    x = cx - total / 2 if anchor_mid else cx
    for c, w in zip(text, widths):
        draw.text((x, y), c, font=f, fill=fill)
        x += w + sp
    bb = f.getbbox("H")
    return bb[3]


def text_w(draw, text, f, track=0.0):
    return sum(draw.textlength(c, font=f) for c in text) + f.size * track * (len(text) - 1)


def pill(draw, cx, y, text, f, fg, track=0.18, pad=(0.9, 0.55), outline_w=2, filled=False):
    tw = text_w(draw, text, f, track)
    ph, pw = f.size * pad[1], f.size * pad[0]
    bb = f.getbbox("H")
    h = bb[3] + 2 * ph
    x0, x1 = cx - tw / 2 - pw, cx + tw / 2 + pw
    if filled:
        draw.rectangle((x0, y, x1, y + h), fill=fg)
        tracked(draw, cx, y + ph - bb[1] * 0.5, text, f, INK, track)
    else:
        draw.rectangle((x0, y, x1, y + h), outline=fg, width=outline_w)
        tracked(draw, cx, y + ph - bb[1] * 0.5, text, f, fg, track)
    return h


def block(draw, W, cx, top, lines, color, scale):
    """lines: list of (kind, text). Renders a centred stack starting at `top`. Returns bottom y."""
    y = top
    for kind, txt in lines:
        if kind == "kicker":       # tracked serif caps
            f = serif_b(34 * scale); h = tracked(draw, cx, y, txt, f, color, 0.14); y += h + 26 * scale
        elif kind == "kicker_sans":
            f = sans(34 * scale); h = tracked(draw, cx, y, txt, f, color, 0.14); y += h + 14 * scale
        elif kind in ("head", "head_xl", "head_m"):
            size = {"head": 128, "head_xl": 170, "head_m": 104}[kind] * scale
            f = serif(size)
            for ln in txt.split("\n"):
                w = draw.textlength(ln, font=f)
                while w > W * 0.86:
                    size *= 0.95; f = serif(size); w = draw.textlength(ln, font=f)
                bb = f.getbbox(ln)
                draw.text((cx - w / 2, y - bb[1]), ln, font=f, fill=color)
                y += (bb[3] - bb[1]) + size * 0.22
            y += 12 * scale
        elif kind == "sub":
            f = mono(28 * scale); h = tracked(draw, cx, y, txt, f, color, 0.18); y += h + 30 * scale
        elif kind == "code":
            f = mono(29 * scale); h = pill(draw, cx, y, txt, f, color); y += h + 26 * scale
        elif kind == "code_fill":
            f = mono(29 * scale); h = pill(draw, cx, y, txt, f, color, filled=True); y += h + 26 * scale
        elif kind == "pct":        # ref-3 style "25" + stacked %/OFF
            fb = serif(230 * scale); fs = serif(92 * scale); fo = serif(48 * scale)
            w25 = draw.textlength("25", font=fb); wp = draw.textlength("%", font=fs)
            tot = w25 + 10 * scale + wp
            x = cx - tot / 2
            bb = fb.getbbox("25")
            draw.text((x, y - bb[1]), "25", font=fb, fill=color)
            bp = fs.getbbox("%")
            draw.text((x + w25 + 10 * scale, y - bp[1] + 6 * scale), "%", font=fs, fill=color)
            bo = fo.getbbox("OFF")
            wo = draw.textlength("OFF", font=fo)
            draw.text((x + w25 + 10 * scale + (wp - wo) / 2, y + (bb[3] - bb[1]) - (bo[3] - bo[1]) - bo[1]), "OFF", font=fo, fill=color)
            y += bb[3] - bb[1] + 34 * scale
    return y


def measure(W, lines, scale):
    tmp = Image.new("RGB", (W, 4000)); d = ImageDraw.Draw(tmp)
    return block(d, W, W / 2, 0, lines, CREAM, scale)


def load(name):
    return Image.open(os.path.join(SRC, name)).convert("RGB")


def fit_extend(img, W, H, fy=0.0, z=1.0, zoom=1.0):
    """Show the whole look: scale so image height = H*z, extend the plain studio backdrop
    sideways (stretched + blurred edge columns, feathered seam) instead of cropping the outfit."""
    iw, ih = img.size
    s = H * z / ih * zoom
    nw, nh = int(iw * s + .5), int(ih * s + .5)
    im = img.resize((nw, nh), Image.LANCZOS)
    if nw < W:
        pad = (W - nw) // 2 + 2
        L = im.crop((0, 0, 6, nh)).resize((pad + 60, nh), Image.BILINEAR).filter(ImageFilter.GaussianBlur(18))
        R = im.crop((nw - 6, 0, nw, nh)).resize((pad + 60, nh), Image.BILINEAR).filter(ImageFilter.GaussianBlur(18))
        bg = Image.new("RGB", (W, nh))
        bg.paste(L, (0, 0)); bg.paste(R, (W - pad - 60, 0))
        mask = Image.new("L", (nw, 1), 255)
        for x in range(60):
            v = int(255 * x / 60); mask.putpixel((x, 0), v); mask.putpixel((nw - 1 - x, 0), v)
        bg.paste(im, ((W - nw) // 2, 0), mask.resize((nw, nh)))
        im, nw = bg, W
    x = (nw - W) // 2
    y = int((nh - H) * fy)
    return im.crop((x, y, x + W, y + H))


def place(spec, W, H, zoom=1.0):
    name, fx, fy = spec[:3]
    if len(spec) > 3:
        return fit_extend(load(name), W, H, fy, spec[3], zoom)
    return cover(load(name), W, H, fx, fy, zoom)


# ---------- templates ----------
def t_overlay(ad, fmt, img_spec, text_alpha=1.0, zoom=1.0):
    W, H = SIZES[fmt]
    base = place(img_spec, W, H, zoom).convert("RGBA")
    scale = {"1x1": 0.9, "4x5": 1.2, "9x16": 1.22}[fmt]
    lines = ad["lines"]
    th = measure(W, lines, scale)
    bottom_pad = {"1x1": 70, "4x5": 110, "9x16": 330}[fmt]   # 9:16 keeps Reels/Stories UI safe zone
    top = H - bottom_pad - th
    base.alpha_composite(gradient(W, H, max(0.0, (top - H * 0.22) / H), 0.78))
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    block(ImageDraw.Draw(txt), W, W / 2, top, lines, CREAM, scale)
    if text_alpha < 1:
        txt.putalpha(txt.getchannel("A").point(lambda a: int(a * text_alpha)))
    base.alpha_composite(txt)
    return base.convert("RGB")


def t_split(ad, fmt, img_spec, inset_spec, text_alpha=1.0, zoom=1.0):
    """Ref-5 style: cream panel with framed inset + headline left, full photo right."""
    W, H = SIZES[fmt]
    if fmt == "9x16":
        return t_framed(ad, fmt, img_spec, inset_spec, text_alpha, zoom)
    canvas = Image.new("RGB", (W, H), (250, 247, 242))
    pw = int(W * 0.44)
    canvas.paste(place(img_spec, W - pw, H, zoom), (pw, 0))
    iname, ifx, ify = inset_spec
    iw = int(W * 0.40); ih = int(iw * 1.3)
    border = int(W * 0.012)
    ix = int(W * 0.04); iy = int(H * 0.15)
    frame = Image.new("RGB", (iw + 2 * border, ih + 2 * border), "white")
    frame.paste(cover(load(iname), iw, ih, ifx, ify), (border, border))
    sh = Image.new("RGBA", frame.size, (0, 0, 0, 70)).filter(ImageFilter.GaussianBlur(2))
    canvas.paste(frame, (ix, iy))
    d = ImageDraw.Draw(canvas, "RGBA")
    scale = W / 1440 * 0.95
    lines = ad["split_lines"]
    top = iy + ih + 2 * border + 60 * scale
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    block(ImageDraw.Draw(txt), pw * 1.05, ix + (iw + 2 * border) / 2, top, lines, INK, scale)
    if text_alpha < 1:
        txt.putalpha(txt.getchannel("A").point(lambda a: int(a * text_alpha)))
    canvas = canvas.convert("RGBA"); canvas.alpha_composite(txt)
    return canvas.convert("RGB")


def t_framed(ad, fmt, bg_spec, inset_spec, text_alpha=1.0, zoom=1.0):
    """Ref-4 9:16 style: detail shot full-bleed, full-look inset with thin cream frame, text below."""
    W, H = SIZES[fmt]
    base = place(bg_spec, W, H, zoom).convert("RGBA")
    base.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 60)))
    iname, ifx, ify = inset_spec
    iw = int(W * 0.58); ih = int(iw * 1.32)
    b = 8
    frame = Image.new("RGB", (iw + 2 * b, ih + 2 * b), CREAM)
    frame.paste(cover(load(iname), iw, ih, ifx, ify), (b, b))
    iy = int(H * 0.14)
    base.paste(frame, ((W - iw) // 2 - b, iy))
    scale = 1.15
    lines = ad["lines"]
    th = measure(W, lines, scale)
    top = max(iy + ih + 2 * b + 50, H - 330 - th)
    base.alpha_composite(gradient(W, H, (iy + ih) / H, 0.7))
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    block(ImageDraw.Draw(txt), W, W / 2, top, lines, CREAM, scale)
    if text_alpha < 1:
        txt.putalpha(txt.getchannel("A").point(lambda a: int(a * text_alpha)))
    base.alpha_composite(txt)
    return base.convert("RGB")


TEMPLATES = {"overlay": t_overlay, "split": t_split, "framed": t_framed}

# ---------- the 10 ads ----------
# per format: (template, image spec, optional second image spec); image spec = (file, fx, fy)
ADS = [
    dict(id="01", product="Black Georgette Saree with Gold Motifs", copy="Last Chance Before the New Year", offer="WINTER25",
         lines=[("kicker", "LAST CHANCE"), ("head_m", "Before the New Year"), ("code", f"25% OFF · CODE {CODE}")],
         fmts={"1x1": ("overlay", ("dec02__AGAPI_-_1809.jpg", .5, .02, 1.04)),
               "4x5": ("overlay", ("dec02__AGAPI_-_1809.jpg", .5, .02, 1.04)),
               "9x16": ("overlay", ("dec02__AGAPI_-_1809.jpg", .5, .2))}),
    dict(id="02", product="Dusty Green Mul Chanderi Saree", copy="Now or Never: 25% Off Sitewide", offer="25% OFF",
         lines=[("kicker", "NOW OR NEVER"), ("head", "25% OFF"), ("sub", "SITEWIDE")],
         fmts={"1x1": ("overlay", ("nov10__AGAPI_-_1691.jpg", .5, .02, 1.04)),
               "4x5": ("overlay", ("nov10__AGAPI_-_1691.jpg", .5, .02, 1.04)),
               "9x16": ("overlay", ("nov10__AGAPI_-_1691.jpg", .5, .25))}),
    dict(id="03", product="Teal Green Chiffon Embroidered Kurti Set", copy="Dress for Every Celebration", offer="WINTER25",
         lines=[("kicker_sans", "DRESS FOR"), ("head_m", "Every Celebration"), ("code", f"25% OFF WITH CODE {CODE}")],
         fmts={"1x1": ("overlay", ("nov15__AGAPI_-_2344.jpg", .5, .02, 1.04)),
               "4x5": ("overlay", ("nov15__AGAPI_-_2344.jpg", .5, .02, 1.04)),
               "9x16": ("framed", ("nov15__AGAPI_-_2347.jpg", .5, .4), ("nov15__AGAPI_-_2344.jpg", .5, .3))}),
    dict(id="04", product="Neel Blue Full-Sleeve Blouse Saree", copy="Your Holiday Look, 25% Off", offer="25% OFF",
         lines=[("kicker", "YOUR HOLIDAY LOOK"), ("head", "25% OFF"), ("sub", "EVERYTHING")],
         fmts={"1x1": ("overlay", ("nov19__AGAPI_-_659.jpg", .5, .02, 1.04)),
               "4x5": ("overlay", ("nov19__AGAPI_-_659.jpg", .5, .02, 1.04)),
               "9x16": ("overlay", ("nov19__AGAPI_-_659.jpg", .5, .3))}),
    dict(id="05", product="Pista Green Silk Sharara Suit", copy="Ready to Ship from Dallas", offer="WINTER25",
         lines=[("kicker", "READY TO SHIP"), ("head_m", "from Dallas"), ("code", f"25% OFF · CODE {CODE}")],
         fmts={"1x1": ("overlay", ("nov28__AGAPI_-_2160.jpg", .5, .02, 1.04)),
               "4x5": ("overlay", ("nov28__AGAPI_-_2160.jpg", .5, .02, 1.04)),
               "9x16": ("overlay", ("nov28__AGAPI_-_2160.jpg", .5, .3))}),
    dict(id="06", product="Lavender Crepe & Sufi Silk Fusion Kurti Suit", copy="Once It's Gone, It's Gone", offer="25% OFF",
         lines=[("head_m", "Once It's Gone,\nIt's Gone"), ("sub", "25% OFF EVERYTHING")],
         split_lines=[("head_m", "Once It's Gone,\nIt's Gone"), ("sub", "25% OFF EVERYTHING")],
         fmts={"1x1": ("split", ("oct06__Untitled_design_-_3.jpg", .5, .2), ("oct06__Untitled_design_-_2.jpg", .5, 0)),
               "4x5": ("split", ("oct06__Untitled_design_-_3.jpg", .5, .2), ("oct06__Untitled_design_-_2.jpg", .5, 0)),
               "9x16": ("overlay", ("oct06__Untitled_design_-_3.jpg", .5, .3))}),
    dict(id="07", product="Pink Chiffon Handwork Lehenga", copy="Wedding Season Ready. 25% Off.", offer="25% OFF",
         lines=[("kicker", "WEDDING SEASON READY"), ("pct", "")],
         fmts={"1x1": ("overlay", ("oct09__Untitled_design_-_1.jpg", .5, .02, 1.04)),
               "4x5": ("overlay", ("oct09__Untitled_design_-_1.jpg", .5, .02, 1.04)),
               "9x16": ("overlay", ("oct09__Untitled_design_-_1.jpg", .5, .3))}),
    dict(id="08", product="Light Pink Tabby Silk Saree + Off White Silk Saree with Floral Embroidery", copy="The Celebration Edit. 25% Off Everything.", offer="25% OFF",
         lines=[("kicker", "THE CELEBRATION EDIT"), ("head", "25% OFF"), ("sub", "EVERYTHING")],
         fmts={"1x1": ("overlay", ("oct14__Untitled_design_-_2.jpg", .5, 0, 1.0)),
               "4x5": ("overlay", ("oct14__Untitled_design_-_2.jpg", .5, 0, 1.0)),
               "9x16": ("overlay", ("oct14__Untitled_design_-_1.jpg", .5, .3))}),
    dict(id="09", product="Mint Shaded Tabby Silk Gharara Suit", copy="25% Off. While Stock Lasts.", offer="WINTER25",
         lines=[("head", "25% OFF"), ("sub", "WHILE STOCK LASTS"), ("code_fill", f"USE CODE {CODE}")],
         split_lines=[("head_m", "25% OFF"), ("sub", "WHILE STOCK LASTS"), ("code", f"CODE {CODE}")],
         fmts={"1x1": ("split", ("oct17__Untitled_design_-_1.jpg", .5, .2), ("oct17__Untitled_design_-_2.jpg", .5, .02)),
               "4x5": ("overlay", ("oct17__Untitled_design_-_1.jpg", .5, .02, 1.04)),
               "9x16": ("overlay", ("oct17__Untitled_design_-_1.jpg", .5, .3))}),
    dict(id="10", product="Powder Blue Kurti Suit", copy="Tap to Shop. 25% Off Today.", offer="WINTER25",
         lines=[("kicker", "TAP TO SHOP"), ("head_m", "25% Off Today"), ("code_fill", f"CODE {CODE}")],
         fmts={"1x1": ("overlay", ("oct31__AGAPI_-_2215.jpg", .5, .02, 1.04)),
               "4x5": ("overlay", ("oct31__AGAPI_-_2215.jpg", .5, .02, 1.04)),
               "9x16": ("overlay", ("oct31__AGAPI_-_2215.jpg", .5, .3))}),
]


def render(ad, fmt, **kw):
    spec = ad["fmts"][fmt]
    tpl = TEMPLATES[spec[0]]
    return tpl(ad, fmt, *spec[1:], **kw)


def slug(ad):
    return ad["copy"].lower().replace("'", "").replace(":", "").replace(".", "").replace(",", "").replace(" ", "-").strip("-")


def make_video(ad, path, secs=6, fps=30):
    """9:16 motion ad: slow push-in on the photo, copy fades up at 0.6s."""
    W, H = SIZES["9x16"]
    n = secs * fps
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(fps), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19",
                          "-preset", "medium", "-movflags", "+faststart", path], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / fps
        zoom = 1.0 + 0.08 * (i / n)
        alpha = min(1.0, max(0.0, (t - 0.6) / 0.7))
        alpha = alpha * alpha * (3 - 2 * alpha)
        frame = render(ad, "9x16", text_alpha=alpha, zoom=zoom)
        p.stdin.write(frame.tobytes())
    p.stdin.close(); p.wait()


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = os.environ.get("ONLY")
    for ad in ADS:
        if only and ad["id"] not in only.split(","):
            continue
        d = os.path.join(OUT, f"{ad['id']}-{slug(ad)}")
        os.makedirs(d, exist_ok=True)
        for fmt in SIZES:
            render(ad, fmt).save(os.path.join(d, f"{ad['id']}_{fmt.replace('x', '-')}.jpg"), quality=93, subsampling=0)
        if VIDEO:
            make_video(ad, os.path.join(d, f"{ad['id']}_9-16_video.mp4"))
        print("done", ad["id"])
