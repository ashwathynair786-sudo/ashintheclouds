import math, random
def contours(cx, cy, n=12, base=40, step=38, seed=5, focal=3):
    rnd = random.Random(seed)
    harm = [(k, rnd.uniform(0.04, 0.11), rnd.uniform(0, 6.28)) for k in (2, 3, 5)]
    out = []
    for i in range(n):
        r0 = base + i * step; pts = []
        for j in range(120):
            a = j / 120 * 2 * math.pi
            r = r0 * (1 + sum(amp * (1 + i * .04) * math.sin(k * a + ph + i * .07) for k, amp, ph in harm))
            pts.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a)*.82:.1f}")
        cls = "contour" + (" major" if i % 3 == 2 else "") + (" cta" if i == focal else "")
        out.append(f'<path class="{cls}" d="M{" L".join(pts)} Z"/>')
    return f'<svg class="topo" viewBox="0 0 1200 628">{"".join(out)}</svg>'

html = f'''<!doctype html><html><head><meta charset="utf-8"><title>Newsletter Closing Banner</title>
<link rel="stylesheet" href="../carousel-ai-agent/style.css">
<style>
  .slide.cta{{width:1200px;height:628px}}
  .cta .topo{{opacity:.6}}
  .fade{{position:absolute;inset:0;background:linear-gradient(90deg,var(--bg) 0%,var(--bg) 48%,transparent 82%)}}
  .cta .inner{{left:80px;right:80px;top:0;bottom:0;justify-content:center}}
  .kicker{{font-family:var(--body);font-weight:500;font-size:22px;color:var(--accent);margin-bottom:22px}}
  .h{{font-family:var(--display);font-weight:500;font-variation-settings:"opsz" 96;font-size:76px;line-height:1.02;letter-spacing:-2.2px;color:var(--ink)}}
  .h em{{font-style:normal;color:var(--cta);display:block}}
  .row{{display:flex;align-items:center;gap:28px;margin-top:44px}}
  .btn{{display:inline-flex;align-items:center;gap:14px;background:var(--accent);color:#fff;font-family:var(--body);font-weight:500;font-size:24px;padding:20px 32px;border-radius:999px}}
  .btn span{{color:var(--lime)}}
  .url{{font-family:var(--body);font-size:22px;color:var(--muted)}}
</style></head><body>
<div class="slide cream cta">
  {contours(1010, 300)}
  <div class="fade"></div>
  <div class="inner">
    <div class="kicker">See HackerEarth OnScreen in action</div>
    <div class="h">Look beyond the resume.<em>Evaluate real skills.</em></div>
    <div class="row"><div class="btn">Book a demo <span>→</span></div><div class="url">hackerearth.com</div></div>
  </div>
</div></body></html>'''
open("banner.html","w").write(html)
