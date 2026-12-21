import random
T=5
def foot(i,dark=False):
    r='<span class="sw">Swipe →</span>' if i<T else ''
    return f'<footer class="ft"><span>Skill assessments</span><span class="pg">0{i} / 0{T}{r}</span></footer>'
X='<svg viewBox="0 0 24 24"><path d="M7 7l10 10M17 7L7 17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'
TK='<svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# funnel dots
rnd=random.Random(3); dots=[]
rows=[(13,2),(11,2),(9,1),(8,1),(6,0),(4,1),(3,0),(2,0)]
y=46
for n,g in rows:
    w=(n-1)*56; x0=450-w/2
    picks=set(rnd.sample(range(n),g)) if g else set()
    for k in range(n):
        cls='g' if k in picks else ''
        dots.append(f'<circle class="fd {cls}" cx="{x0+k*56:.0f}" cy="{y}" r="15"/>')
    y+=50
funnel=f'<svg class="funnel" viewBox="0 0 900 430"><path class="fs" d="M40 12 H860 L560 360 V420 H340 V360 Z"/>{"".join(dots)}</svg>'

S=[]
S.append(f'''<section class="slide cream s1"><div class="in">
<h1>Your hiring funnel is moving.<br>But are <em>the right candidates</em> moving forward?</h1>
{funnel}
<p class="lead">More applications don't always mean better candidates.</p>
</div>{foot(1)}</section>''')

probs=["Resumes look relevant, but skills don't always match.",
"Candidates pass initial screens without demonstrating practical ability.",
"Technical interviewers spend time evaluating unsuitable candidates.",
"Recruiters struggle to distinguish strong profiles from strong performers."]
S.append(f'''<section class="slide cream"><div class="in">
<div class="kick">The problem</div>
<h2>A full pipeline can still produce <em>the wrong shortlist.</em></h2>
<div class="rows">{"".join(f'<div class="row"><div class="x">{X}</div><p>{p}</p></div>' for p in probs)}</div>
</div>{foot(2)}</section>''')

S.append(f'''<section class="slide cream"><div class="in">
<div class="kick">The insight</div>
<div class="cmp">
 <div class="cc"><div class="lab">A resume tells you</div><div class="big">what a candidate <b>claims.</b></div></div>
 <div class="cc on"><div class="lab">An assessment helps you understand</div><div class="big">what they can <b>demonstrate.</b></div></div>
</div>
<div class="lb2">Look beyond</div>
<div class="chips">{"".join(f'<span class="chip"><s>{c}</s></span>' for c in ["Job titles and years of experience","Familiar technologies listed on a CV","Previous company names"])}</div>
<div class="eval">Evaluate <em>practical skills, problem&#8209;solving and role&#8209;specific knowledge.</em></div>
</div>{foot(3)}</section>''')

steps=["Define the skills required for the role.","Assess candidates against those skills.","Use consistent evaluation criteria.","Move candidates forward based on demonstrated ability."]
S.append(f'''<section class="slide cream"><div class="in">
<div class="kick">What needs to change</div>
<h2>Build a <em>stronger</em> screening process.</h2>
<div class="steps">{"".join(f'<div class="step"><div class="sn">{i+1}</div><p>{t}</p></div>' for i,t in enumerate(steps))}</div>
<div class="goal"><p>The goal isn't more screening.</p><p class="g2">It's better screening.</p></div>
</div>{foot(4)}</section>''')

S.append(f'''<section class="slide navy"><div class="in">
<h2>Make skills the starting point of <em>technical hiring.</em></h2>
<p class="body">HackerEarth helps teams evaluate candidates through structured, role&#8209;relevant technical assessments.</p>
<div class="shot"><img src="score-analytics-crop.png"></div>
<div class="sig">{"".join(f'<div class="sg"><span class="tk">{TK}</span>{t}</div>' for t in ["Better signals.","More informed shortlists.","Stronger hiring decisions."])}</div>
<div class="end">Evaluate skills.<br><span>Not just profiles.</span></div>
</div>{foot(5,True)}</section>''')

css=open('extra.css').read()
open('carousel.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>Funnel Carousel</title><link rel="stylesheet" href="../carousel-ai-agent/style.css"><style>{css}</style></head><body>{"".join(S)}</body></html>')
