W,H=1200,900
CY=395; X0,X1=80,1120; gates=[240,600,960]; hs=[76,54,34,16]
I=lambda d:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
cards=[
 ("Interviewer availability",I('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M8 3v4M16 3v4M3 10h18M10 14l4 4M14 14l-4 4"/>'),70),
 ("Manual screening",I('<path d="M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h5M14 3l5 5M14 3v5h5M19 8v3"/><circle cx="17" cy="17" r="3"/><path d="M19.2 19.2L21 21M8 12h4M8 16h2"/>'),44),
 ("Inconsistent evaluation",I('<path d="M4 20h16M7 20v-6M12 20V8M17 20v-9"/><path d="M5 9l4-3 3 2 6-4" stroke-dasharray="2 2.5"/>'),20),
]
# pipe polygon (stepped narrowing with short slopes at gates)
xs=[X0]+[g for g in gates]+[X1]; top=[]; bot=[]
segs=[(X0,gates[0]),(gates[0],gates[1]),(gates[1],gates[2]),(gates[2],X1)]
for i,(a,b) in enumerate(segs):
    h=hs[i]/2; s=0 if i==0 else 26
    top+= [(a+s,CY-h),(b-0 if i==3 else b-0,CY-h)] if True else []
    bot+= [(a+s,CY+h),(b,CY+h)]
def poly(t,b):
    pts=t+list(reversed(b))
    return " ".join(f"{x:.0f},{y:.0f}" for x,y in pts)
pipe=f'<polygon class="pipe" points="{poly(top,bot)}"/>'
# candidate dots, sparser further down the pipe
dots=[]
spec=[(18,3),(30,2),(48,1),(84,1)]
for i,(a,b) in enumerate(segs):
    sp,rows=spec[i]; h=hs[i]/2
    ys=[CY] if rows==1 else [CY-h/2+ h/(rows)*0 + (h*2-h)/(rows+1)*(k+1)-h/2+h/2 for k in range(rows)]
    ys=[CY-h+ (2*h)/(rows+1)*(k+1) for k in range(rows)]
    x=a+(30 if i else 14)
    while x<b-10:
        if min(abs(x-g) for g in gates)<(58 if i<2 else 34): x+=sp; continue
        for k,y in enumerate(ys):
            dots.append(f'<circle class="c" cx="{x+(sp/2 if k%2 else 0):.0f}" cy="{y:.0f}" r="5"/>')
        x+=sp
gatesvg="".join(f'<line class="conn" x1="{g}" y1="{CY+40}" x2="{g}" y2="488"/><circle class="g" cx="{g}" cy="{CY}" r="{hs[i]/2+12}"/>' for i,g in enumerate(gates))
cardhtml="".join(f'''<div class="card" style="left:{g-160}px"><div class="top"><div class="ic">{ic}</div><div class="n">0{i+1}</div></div>
<h3>{t}</h3><div class="pace"><div class="pl"><span>Pipeline pace</span></div><div class="bar"><i style="width:{p}%"></i></div></div></div>''' for i,(g,(t,ic,p)) in enumerate(zip(gates,cards)))
html=f'''<!doctype html><html><head><meta charset="utf-8"><title>Three Hiring Bottlenecks</title>
<link rel="stylesheet" href="../carousel-ai-agent/style.css">
<style>
 .slide.bn{{width:{W}px;height:{H}px}}
 .head{{position:absolute;left:80px;right:80px;top:80px;text-align:center}}
 .h{{font-family:var(--display);font-weight:500;font-variation-settings:"opsz" 96;font-size:72px;line-height:1.04;letter-spacing:-2px;color:var(--ink);text-wrap:balance}}
 .h em{{font-style:normal;color:var(--cta)}}
 .net{{position:absolute;inset:0}}
 .pipe{{fill:rgba(19,37,93,.07);stroke:rgba(19,37,93,.35);stroke-width:2;stroke-linejoin:round}}
 .c{{fill:var(--accent)}}
 .g{{fill:none;stroke:var(--cta);stroke-width:2.5}}
 .conn{{stroke:var(--cta);stroke-width:2;stroke-dasharray:3 7;stroke-linecap:round}}
 .lab{{position:absolute;top:{CY-78}px;font-family:var(--body);font-size:20px;color:var(--muted)}}
 .card{{position:absolute;top:488px;width:320px;background:#fff;border:1px solid rgba(2,1,9,.09);border-radius:18px;padding:30px 28px 30px;box-shadow:0 10px 30px rgba(19,37,93,.06)}}
 .top{{display:flex;justify-content:space-between;align-items:flex-start}}
 .ic{{width:68px;height:68px;border-radius:14px;background:color-mix(in srgb,var(--accent) 7%,transparent);color:var(--accent);display:grid;place-items:center}}
 .ic svg{{width:36px;height:36px}}
 .n{{font-family:var(--body);font-weight:500;font-size:22px;color:var(--cta)}}
 h3{{font-family:var(--body);font-weight:600;font-size:34px;line-height:1.1;letter-spacing:-.6px;color:var(--accent);margin-top:28px;min-height:76px}}
 .pace{{margin-top:34px}}
 .pl{{font-family:var(--body);font-size:18px;color:var(--muted);margin-bottom:10px}}
 .bar{{height:10px;border-radius:99px;background:rgba(19,37,93,.08);overflow:hidden}}
 .bar i{{display:block;height:100%;border-radius:99px;background:var(--accent)}}
</style></head><body>
<div class="slide cream bn">
 <div class="head"><div class="h">Three bottlenecks <em>slowing&nbsp;down</em><br>technical hiring</div></div>
 <svg class="net" viewBox="0 0 {W} {H}">{pipe}{"".join(dots)}{gatesvg}</svg>
 <div class="lab" style="left:80px">Candidates in</div>
 <div class="lab" style="right:80px">Hires out</div>
 {cardhtml}
</div></body></html>'''
open("graphic.html","w").write(html)
