import math, random
W,H=1200,1200; CX,CY=600,735; RX,RY=385,300
def contours(cx, cy, n=9, base=150, step=44, seed=7):
    rnd=random.Random(seed); harm=[(k,rnd.uniform(.03,.08),rnd.uniform(0,6.28)) for k in (2,3,5)]; out=[]
    for i in range(n):
        r0=base+i*step; pts=[]
        for j in range(120):
            a=j/120*2*math.pi; r=r0*(1+sum(amp*math.sin(k*a+ph+i*.07) for k,amp,ph in harm))
            pts.append(f"{cx+r*math.cos(a):.1f},{cy+r*math.sin(a)*.86:.1f}")
        out.append(f'<path class="contour{" major" if i%3==2 else ""}" d="M{" L".join(pts)} Z"/>')
    return "".join(out)
I=lambda d:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
skills=[
 ("Problem&#8209;solving",I('<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.6 10.8c.6.5 1 1.2 1 2V16h5.2v-.2c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>')),
 ("Technical knowledge",I('<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>')),
 ("Communication",I('<path d="M4 5h11a1 1 0 0 1 1 1v7a1 1 0 0 1-1 1H9l-4 3v-3H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z"/><path d="M19 9h1a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1h-1v3l-4-3h-3"/>')),
 ("Role&#8209;specific skills",I('<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2M3 13h18"/>')),
 ("Adaptability",I('<path d="M20 11a8 8 0 0 0-14.3-4.9L4 8M4 4v4h4M4 13a8 8 0 0 0 14.3 4.9L20 16M20 20v-4h-4"/>')),
]
pts=[(CX+RX*math.cos(math.radians(-90+72*i)),CY+RY*math.sin(math.radians(-90+72*i))) for i in range(5)]
edges="".join(f'<line class="edge" x1="{pts[i][0]:.0f}" y1="{pts[i][1]:.0f}" x2="{pts[(i+1)%5][0]:.0f}" y2="{pts[(i+1)%5][1]:.0f}"/>' for i in range(5))
spokes="".join(f'<line class="spoke" x1="{CX}" y1="{CY}" x2="{x:.0f}" y2="{y:.0f}"/>' for x,y in pts)
dots="".join(f'<circle class="dot" cx="{(CX+x)/2:.0f}" cy="{(CY+y)/2:.0f}" r="6"/>' for x,y in pts)
cards="".join(f'<div class="card" style="left:{x:.0f}px;top:{y:.0f}px"><div class="ic">{ic}</div><div><div class="n">0{i+1}</div><div class="lb">{lb}</div></div></div>' for i,((x,y),(lb,ic)) in enumerate(zip(pts,skills)))
html=f'''<!doctype html><html><head><meta charset="utf-8"><title>Skills Evaluation Graphic</title>
<link rel="stylesheet" href="../carousel-ai-agent/style.css">
<style>
 .slide.sk{{width:{W}px;height:{H}px}}
 .sk .topo{{opacity:.4}}
 .head{{position:absolute;left:80px;right:80px;top:76px;text-align:center}}
 .h{{font-family:var(--display);font-weight:500;font-variation-settings:"opsz" 96;font-size:72px;line-height:1.02;letter-spacing:-2px;color:var(--ink)}}
 .h em{{font-style:normal;color:var(--cta);display:block}}
 .net{{position:absolute;inset:0}}
 .edge{{stroke:var(--accent);stroke-opacity:.35;stroke-width:2;stroke-dasharray:3 9;stroke-linecap:round}}
 .spoke{{stroke:var(--accent);stroke-opacity:.4;stroke-width:2}}
 .dot{{fill:var(--cta)}}
 .hub{{position:absolute;left:{CX-100}px;top:{CY-100}px;width:200px;height:200px;border-radius:50%;background:var(--accent);color:#fff;display:grid;place-items:center;text-align:center;box-shadow:0 0 0 14px rgba(19,37,93,.07),0 0 0 15px rgba(199,242,82,.0)}}
 .hub .t{{font-family:var(--display);font-weight:500;font-variation-settings:"opsz" 48;font-size:40px;line-height:1.02;letter-spacing:-.8px}}
 .hub .t span{{color:var(--lime)}}
 .card{{position:absolute;transform:translate(-50%,-50%);width:330px;min-height:112px;display:flex;align-items:center;gap:18px;background:#fff;border:1px solid rgba(2,1,9,.09);border-radius:18px;padding:20px 24px 20px 22px;box-shadow:0 10px 30px rgba(19,37,93,.07)}}
 .ic{{width:64px;height:64px;flex:none;border-radius:14px;background:color-mix(in srgb,var(--accent) 7%,transparent);color:var(--accent);display:grid;place-items:center}}
 .ic svg{{width:32px;height:32px}}
 .n{{font-family:var(--body);font-weight:500;font-size:20px;color:var(--cta);margin-top:0}}
 .lb{{font-family:var(--body);font-weight:600;font-size:28px;line-height:1.1;letter-spacing:-.5px;color:var(--accent);margin-top:4px}}
</style></head><body>
<div class="slide cream sk">
 <svg class="topo" viewBox="0 0 {W} {H}">{contours(CX,CY,n=6,base=130,step=70)}</svg>
 <div class="head"><div class="h">Five skills that matter<em>beyond the resume</em></div></div>
 <svg class="net" viewBox="0 0 {W} {H}">{edges}{spokes}{dots}</svg>
 <div class="hub"><div class="t">Real<br><span>skills</span></div></div>
 {cards}
</div></body></html>'''
open("graphic.html","w").write(html)
