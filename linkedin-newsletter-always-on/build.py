import random
W,H=1200,1040
pat=["BCBBC","CBECB","BBCBB","CBBCE"]
X='<svg viewBox="0 0 12 12"><path d="M3 3l6 6M9 3l-6 6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
cal='<div class="days">'+"".join(f"<span>{d}</span>" for d in "MTWTF")+'</div><div class="grid">'+"".join(
  f'<div class="cell {c}">{X if c=="C" else ""}</div>' for r in pat for c in r)+'</div>'
rnd=random.Random(4)
week='<div class="week">'+"".join(
  f'<div class="wr"><span>{d}</span><div class="tr">'+"".join(f'<i style="left:{rnd.uniform(2,97):.1f}%"></i>' for _ in range(rnd.randint(3,5)))+'</div></div>'
  for d in "MTWTFSS")+'<div class="ticks"><span></span><div><b>12 am</b><b>6 am</b><b>12 pm</b><b>6 pm</b><b>12 am</b></div></div></div>'
CLOCK='<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 7.5V12l3 2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
TICK='<svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
left="".join(f'<div class="cand"><div class="av">{a}</div><div class="nm">Applied · {d}</div><div class="st wait">{CLOCK}Waiting for a slot</div></div>' for a,d in [("AK","Mon"),("RS","Tue"),("JM","Wed")])
right="".join(f'<div class="cand"><div class="av">{a}</div><div class="nm">{t}</div><div class="st done">{TICK}Completed</div></div>' for a,t in [("AK","Tue · 7:40 am"),("RS","Thu · 11:15 pm"),("JM","Sun · 9:05 am")])
html=f'''<!doctype html><html><head><meta charset="utf-8"><title>Traditional vs Always-On</title>
<link rel="stylesheet" href="../carousel-ai-agent/style.css">
<style>
 .slide.ao{{width:{W}px;height:{H}px}}
 .head{{position:absolute;left:80px;right:80px;top:72px;text-align:center}}
 .h{{font-family:var(--display);font-weight:500;font-variation-settings:"opsz" 96;font-size:70px;line-height:1.04;letter-spacing:-2px;color:var(--ink)}}
 .h em{{font-style:normal;color:var(--cta)}}
 .panels{{position:absolute;left:80px;right:80px;top:290px;display:grid;grid-template-columns:1fr 1fr;gap:28px}}
 .p{{border-radius:22px;padding:36px 38px 38px;display:flex;flex-direction:column}}
 .p.old{{background:#fff;border:1px solid rgba(2,1,9,.09)}}
 .p.new{{background:var(--accent);color:#fff}}
 .tag{{align-self:flex-start;font-family:var(--body);font-weight:500;font-size:17px;padding:7px 14px;border-radius:99px}}
 .old .tag{{background:rgba(2,1,9,.06);color:var(--muted)}}
 .new .tag{{background:var(--lime);color:var(--ink)}}
 h3{{font-family:var(--body);font-weight:600;font-size:30px;letter-spacing:-.5px;white-space:nowrap;margin:16px 0 26px}}
 .old h3{{color:var(--ink)}}
 .vis{{height:236px}}
 .days{{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin-bottom:8px}}
 .days span,.wr span,.ticks b{{font-family:var(--body);font-size:15px;font-weight:500}}
 .days span{{text-align:center;color:var(--muted)}}
 .grid{{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}}
 .cell{{height:42px;border-radius:8px;display:grid;place-items:center}}
 .cell.B{{background:rgba(19,37,93,.12)}}
 .cell.C{{background:rgba(220,38,38,.09);border:1.5px solid rgba(220,38,38,.55);color:#DC2626}}
 .cell.C svg{{width:16px;height:16px}}
 .cell.E{{border:1.5px dashed rgba(2,1,9,.16)}}
 .week{{display:flex;flex-direction:column;gap:10px}}
 .wr{{display:grid;grid-template-columns:22px 1fr;align-items:center;gap:12px}}
 .wr span{{color:rgba(255,255,255,.6)}}
 .tr{{position:relative;height:18px;border-radius:99px;background:rgba(255,255,255,.08)}}
 .tr i{{position:absolute;top:50%;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;background:var(--lime)}}
 .ticks{{display:grid;grid-template-columns:22px 1fr;gap:12px;margin-top:2px}}
 .ticks div{{display:flex;justify-content:space-between}}
 .ticks b{{color:rgba(255,255,255,.55);font-weight:400;font-size:14px}}
 .cands{{margin-top:30px;display:flex;flex-direction:column;gap:12px}}
 .cand{{display:grid;grid-template-columns:46px 1fr auto;align-items:center;gap:14px;padding:12px 14px;border-radius:14px}}
 .old .cand{{background:var(--bg)}}
 .new .cand{{background:rgba(255,255,255,.07)}}
 .av{{width:46px;height:46px;border-radius:50%;display:grid;place-items:center;font-family:var(--body);font-weight:600;font-size:16px}}
 .old .av{{background:rgba(2,1,9,.08);color:var(--muted)}}
 .new .av{{background:rgba(255,255,255,.14);color:#fff}}
 .nm{{font-family:var(--body);font-size:20px}}
 .old .nm{{color:var(--muted)}}
 .st{{display:inline-flex;align-items:center;gap:8px;font-family:var(--body);font-weight:500;font-size:17px;padding:7px 12px;border-radius:99px}}
 .st svg{{width:18px;height:18px}}
 .st.wait{{background:rgba(255,87,34,.1);color:#C2410C}}
 .st.done{{background:var(--lime);color:var(--ink)}}
</style></head><body>
<div class="slide cream ao">
 <div class="head"><div class="h">Stop letting interview calendars<br><em>slow down</em> hiring</div></div>
 <div class="panels">
  <div class="p old"><span class="tag">Traditional interviewing</span><h3>Scheduled around calendars</h3><div class="vis">{cal}</div><div class="cands">{left}</div></div>
  <div class="p new"><span class="tag">Always&#8209;on interviewing</span><h3>Ready when candidates are</h3><div class="vis">{week}</div><div class="cands">{right}</div></div>
 </div>
</div></body></html>'''
open("graphic.html","w").write(html)
