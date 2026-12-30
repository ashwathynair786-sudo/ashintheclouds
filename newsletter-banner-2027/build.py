"""Builds the HackerEarth '2026 -> 2027' newsletter banner (cream + dark).
Run from anywhere: python3 build.py   -> writes banner-*.html; render.js makes the images."""
import pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
from skimage.measure import find_contours

HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent
W, H, PAD = 1200, 600, 260

# --- "27" as terrain: distance from the numerals = falling elevation ---
font = ImageFont.truetype(str(ROOT / "BricolageGrotesque_72pt-SemiBold.ttf"), 400)
m = Image.new("L", (W + 2*PAD, H + 2*PAD)); d = ImageDraw.Draw(m)
d.text((PAD + 926, PAD + 300), "27", font=font, fill=255, anchor="mm")
b = m.getbbox(); m2 = Image.new("L", m.size)            # optical centring on y
m2.paste(m, (0, int(PAD + 300 - (b[1]+b[3])/2))); mask = np.array(m2) > 127
dist = edt(~mask) - edt(mask)
rng = np.random.default_rng(27)
noise = gf(rng.standard_normal(dist.shape), 75); noise /= np.abs(noise).max()

def path(level):
    # rings follow the glyph closely, then loosen into natural terrain
    f = gf(dist, 2 + level*0.16) + noise * min(max(level-30, 0)*0.6, 95)
    out = []
    for c in find_contours(f, level):
        if len(c) < 60: continue
        c = c[::5] - PAD
        out.append("M" + "L".join(f"{x:.1f} {y:.1f}" for y, x in c) + "Z")
    return "".join(out)

LEVELS = [16, 36, 59, 85, 114, 146, 181, 219, 260, 304]
paths = [path(l) for l in LEVELS]
TINT = [22, 14, 8, 4]                                   # spec: layered-diagram opacities

def numerals():
    """True vector outlines, aligned to the bounding box of the raster mask."""
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.boundsPen import BoundsPen
    tt = TTFont(font.path); gs = tt.getGlyphSet(); cmap = tt.getBestCmap()
    k = 400 / tt["head"].unitsPerEm
    ys, xs = np.where(mask); left, right, base = xs.min()-PAD, xs.max()+1-PAD, ys.max()+1-PAD
    out = ""
    for ch in "27":
        n = cmap[ord(ch)]; bp = BoundsPen(gs); gs[n].draw(bp); sp = SVGPathPen(gs); gs[n].draw(sp)
        x = left - bp.bounds[0]*k if ch == "2" else right - bp.bounds[2]*k
        out += f'<path transform="translate({x:.2f} {base}) scale({k} {-k})" d="{sp.getCommands()}"/>'
    return out

def art():
    s = ""
    for i in range(3, -1, -1):
        s += f'<path class="tint" style="opacity:{TINT[i]/100}" fill-rule="evenodd" d="{paths[[0,2,4,6][i]]}"/>'
    for i in range(len(paths)-1, -1, -1):
        cls = "peak" if i == 0 else "major" if i % 3 == 0 else ""
        s += f'<path class="ring {cls}" d="{paths[i]}"/>'
    return s + f'<g class="num">{numerals()}</g>'

CSS = """
@font-face{font-family:Bricolage;src:url('../BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf');font-weight:200 800}
@font-face{font-family:Geist;src:url('../Geist-Regular.ttf');font-weight:400}
*{margin:0;box-sizing:border-box}
.banner{position:relative;width:1200px;height:600px;overflow:hidden;background:var(--bg);color:var(--text)}
.art{position:absolute;inset:0}
.art svg{display:block}
.tint{fill:var(--tint)} .ring{fill:none;stroke:var(--ring);stroke-width:.9}
.major{stroke:var(--major);stroke-width:1.1} .peak{stroke:var(--peak);stroke-width:1.6}
.num{fill:var(--num)}
.fade{position:absolute;inset:0;background:linear-gradient(90deg,var(--bg) 0,var(--bg) 43%,transparent 54%)}
.copy{position:absolute;inset:48px auto 48px 56px;display:flex;flex-direction:column}
.logo{height:40px;width:auto;align-self:flex-start}
h1{margin-top:auto;font:500 80px/.98 Bricolage;font-optical-sizing:auto;letter-spacing:-2px}
h1 em{font-style:normal;color:#FF5722}
p{margin-top:24px;font:400 29px/1.35 Geist;color:var(--muted)}
.cream{--bg:#FBF9F3;--text:#020109;--muted:#545459;--tint:#13255D;--num:#13255D;
 --ring:rgba(19,37,93,.22);--major:rgba(19,37,93,.36);--peak:rgba(255,87,34,.9)}
.dark{--bg:#020109;--text:#fff;--muted:#A5A5AD;--tint:#fff;--num:#fff;
 --ring:rgba(255,255,255,.18);--major:rgba(255,255,255,.28);--peak:#C7F252}
"""
for theme, logo in (("cream", "Logo Dark.svg"), ("dark", "Logo-Light.svg")):
    svg = (ROOT / logo).read_text().replace("<svg ", '<svg class="logo" role="img" aria-label="hackerearth" ', 1)
    (HERE / f"banner-{theme}.html").write_text(f"""<!DOCTYPE html><html lang="en"><meta charset="utf-8">
<title>HackerEarth newsletter banner</title><style>{CSS}</style>
<div class="banner {theme}"><div class="art" aria-hidden="true"><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{art()}</svg></div>
<div class="fade"></div><div class="copy">{svg}
<h1>2026 Changed<br>Hiring.<br>What Will <em>2027</em><br>Bring?</h1>
<p>From AI adoption to the next era<br>of intelligent interviews.</p></div></div></html>""")
