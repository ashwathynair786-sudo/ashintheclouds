import pathlib
OUT = pathlib.Path(__file__).parent
REPO = OUT.parent
src = (REPO / "carousel-future-skills" / "build.py").read_text().split("S = []")[0]
ns = {"__file__": str(REPO / "carousel-future-skills" / "build.py")}
exec(src, ns)
wm_dark, wm_light = ns["wm_dark"], ns["wm_light"]
TOTAL = 5
def footer(i, dark, last=False):
    wm = wm_light if dark else wm_dark
    right = '<span class="swipe">Save for later</span>' if last else '<span class="swipe">Swipe <span class="arr">→</span></span>'
    return f'<footer><div class="wm">{wm}</div><div class="fr"><span class="pg">0{i} / 0{TOTAL}</span>{right}</div></footer>'


def progress(active):
    segs = "".join(f'<span class="seg{" on" if i in active else ""}"><b>0{i+1}</b></span>' for i in range(4))
    return f'<div class="progress">{segs}</div>'

S = []

# 1 — cover, cream
S.append(f'''<section class="slide cream">
<div class="inner">
  <h1 class="h cover"><span class="pre">Using AI is easy.</span>Working effectively with it <em>takes more.</em></h1>
  <div class="body">
    <p>Getting AI to generate an answer is only the beginning.</p>
    <p>The real value comes from knowing how to approach a problem, guide the tool, review its output and make sure the final result does what it is supposed to do.</p>
    <p class="next">Here are four abilities that make a difference. <span>→</span></p>
  </div>
</div>
{footer(1, False)}
</section>''')

def skill_slide(i, num, heading, paras, note, active):
    ps = "".join(f"<p>{p}</p>" for p in paras)
    return f'''<section class="slide cream">
<div class="inner">
  {progress(active)}
  <div class="num">0{num}</div>
  <h2 class="h">{heading}</h2>
  <div class="body">{ps}</div>
  {f'<div class="note"><p>{note}</p></div>' if note else ''}
</div>
{footer(i, False)}
</section>'''

S.append(skill_slide(2, 1, "Understand the problem before asking AI to solve it.",
    ["A vague problem often leads to an incomplete answer.",
     "People need to understand what they're trying to achieve, identify the relevant context and communicate the requirements clearly."],
    "Good AI collaboration starts with good problem definition.", {0}))

S.append(skill_slide(3, 2, "Guide AI instead of accepting its first response.",
    ["AI may not get everything right on the first attempt."],
    "Knowing how to refine instructions, provide additional context and redirect the tool when it goes off track can make a real difference to the outcome.", {1}))

S.append(skill_slide(4, 3, "Question the output.",
    [],
    "Review the information, check for errors and make sure the work meets the original requirements.", {2}))

# 5 — cream, skill 4 + closing line
S.append(f'''<section class="slide cream">
<div class="inner">
  {progress({3})}
  <div class="num">04</div>
  <h2 class="h">Take responsibility for the result.</h2>
  <div class="body"><p>AI can help produce the result, but people still need to decide whether it's accurate, useful and ready to use.</p></div>
  <p class="closer">AI fluency is about making AI work better through <em>human thinking and judgment.</em></p>
</div>
{footer(5, False, last=True)}
</section>''')

CSS = (REPO / "carousel-ai-agent" / "style.css").read_text()
EXTRA = (OUT / "extra.css").read_text()
html = f'<!doctype html><html><head><meta charset="utf-8"><title>Four Skills Carousel</title><style>{CSS}\n{EXTRA}</style></head><body>{"".join(S)}</body></html>'
(OUT / "carousel.html").write_text(html)
print("ok")
