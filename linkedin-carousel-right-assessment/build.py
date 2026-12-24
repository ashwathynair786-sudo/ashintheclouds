T=5
def foot(i):
    r='<span class="sw">Swipe →</span>' if i<T else ''
    return f'<footer class="ft"><span>Skill assessments</span><span class="pg">0{i} / 0{T}{r}</span></footer>'
I=lambda d,w=1.8:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
TK=I('<path d="M6 12.5l4 4 8-9"/>',2.4)
S=[]
# 1 magnifier inspecting the wrong candidate
def av(x,y,cls):
    return f'<g class="av {cls}"><circle cx="{x}" cy="{y-14}" r="16"/><path d="M{x-28} {y+30} a28 26 0 0 1 56 0 z"/></g>'
avs=[]
for r in range(4):
    for c in range(7):
        x=90+c*120; y=80+r*125
        cls="right" if (c,r)==(5,2) else ("look" if (c,r)==(1,1) else "")
        avs.append(av(x,y,cls))
LX,LY=210,205
target=f'''<svg class="target" viewBox="0 0 900 560">
<circle cx="{LX}" cy="{LY}" r="98" class="lensbg"/>
{"".join(avs)}
<circle cx="690" cy="330" r="56" class="ring"/>
<circle cx="{LX}" cy="{LY}" r="98" class="lens"/>
<path d="M{LX+70} {LY+70} L{LX+150} {LY+150}" class="handle"/>
</svg>'''
S.append(f'''<section class="slide cream s1"><div class="photo"></div><div class="in">
<h1>The right candidate can be missed by<br><em>the wrong assessment.</em></h1>
<p class="lead">Are your assessments measuring the skills that actually matter for the role?</p>
</div>{foot(1)}</section>''')
roles=[("Backend",I('<rect x="4" y="4" width="16" height="6" rx="1.5"/><rect x="4" y="14" width="16" height="6" rx="1.5"/><path d="M8 7h.01M8 17h.01"/>'),"Strong programming and application logic"),
("Data engineering",I('<ellipse cx="12" cy="6" rx="7" ry="2.5"/><path d="M5 6v6c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5V6M5 12v6c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-6"/>'),"Data processing and pipeline knowledge"),
("Frontend",I('<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 8h18M8 21h8M12 18v3"/>'),"UI development and application fundamentals")]
S.append(f'''<section class="slide cream"><div class="in">
<div class="kick">The problem</div>
<h2>Not every technical role demands <em>the same skills.</em></h2>
<p class="sub">A generic assessment may overlook the capabilities that matter most.</p>
<div class="lb">For example</div>
<div class="roles">{"".join(f'<div class="role"><div class="ic">{ic}</div><div><div class="rn">{n} roles require</div><div class="rq">{q}</div></div></div>' for n,ic,q in roles)}</div>
<p class="note">A candidate's performance on a generic test may not reflect their readiness for a specific role.</p>
</div>{foot(2)}</section>''')
defs=["Core technical skills","Role&#8209;specific problem&#8209;solving requirements","Expected level of complexity","Evaluation criteria for each skill"]
S.append(f'''<section class="slide cream"><div class="in">
<div class="kick">The insight</div>
<h2>The right assessment starts with <em>the job,</em> not the question bank.</h2>
<div class="lb">Before evaluating candidates, define</div>
<div class="defs">{"".join(f'<div class="df"><div class="dn">0{i+1}</div><p>{d}</p></div>' for i,d in enumerate(defs))}</div>
<div class="callout">A relevant assessment should reflect <b>the work the candidate is being hired to do.</b></div>
</div>{foot(3)}</section>''')
chg=["Match questions to actual job requirements.","Test the right technologies and skill levels.","Include practical problem&#8209;solving.","Evaluate candidates using consistent criteria."]
S.append(f'''<section class="slide cream"><div class="in">
<div class="kick">What needs to change</div>
<h2>Make every assessment <em>relevant to the role.</em></h2>
<div class="chk">{"".join(f'<div class="ck"><span class="tk">{TK}</span><p>{c}</p></div>' for c in chg)}</div>
<div class="goal">Don't make candidates prove skills <b>they won't need in the role.</b></div>
</div>{foot(4)}</section>''')
S.append(f'''<section class="slide navy"><div class="in">
<h2>Give every role a more relevant way to <em>demonstrate skills.</em></h2>
<p class="body">HackerEarth supports technical and non&#8209;technical assessments across a broad skills library.</p>
<p class="body">Help hiring teams evaluate candidates against the capabilities that matter for each role.</p>
<div class="shots"><img src="assistive-ai.png"><img class="lt" src="traits-crop.png"></div>
<div class="end"><div>Right skills.</div><div>Relevant assessments.</div><div class="l">Better evaluation.</div></div>
</div>{foot(5)}</section>''')
css=open('extra.css').read()
open('carousel.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><title>Right Assessment Carousel</title><link rel="stylesheet" href="../carousel-ai-agent/style.css"><style>{css}</style></head><body>{"".join(S)}</body></html>')
