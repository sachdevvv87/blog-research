L='<img class="logo" src="logo.png" alt="eFounder">'
def doc(name,title,extra,pages):
    n=len(pages); out=[]
    for i,(cls,style,h) in enumerate(pages):
        ft='' if i==0 else f'<div class="ft"><span>efounder.club</span><span>{i+1} of {n}</span></div>'
        out.append(f'<section class="pg {cls}" style="{style}">{h}{ft}</section>')
    open(name+'.html','w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mulish:wght@400;500;600;700;800&display=swap"><link rel="stylesheet" href="base.css"><style>{extra}</style></head><body>{"".join(out)}</body></html>')
def cover(band,title,hook,art,line):
    return f'<div class="top"><div class="chipw">{L}</div><span class="hub">Insight Hub</span></div><div><span class="band">{band}</span></div><h1>{title}</h1><p class="hook">{hook}</p><div class="art">{art}</div><p class="foot">{line}</p>'
def page2(who,why,rows,extra=''):
    w=''.join(f'<li>{x}</li>' for x in who)
    r=''.join(f'<div><div class="p">{p}</div><div><div class="bar"><i style="width:{p}"></i></div><p><b>Do this:</b> {d} <span>{t}</span></p><p class="get"><b>What happens:</b> {g}</p></div></div>' for p,d,t,g in rows)
    return f'<div class="who2"><h2>Who this is for</h2><ul>{w}</ul></div><div class="why"><h2>Why it matters</h2><p>{why}</p>{extra}</div><div class="hap"><h2>What happens if you do it</h2><div class="far">{r}</div></div>'
def quote(q,n,t,f): return f'<div class="q"><p>“{q}”</p><p class="n">{n}<span>{t}</span></p><p class="f">{f}</p></div>'
B1='Stores making $1,000 to $5,000 a month';B2='Stores making $5,000 to $20,000 a month';B3='Stores making $20,000 a month and beyond'
def nx(t): return f'<p class="nx">{t}</p>'
SM='We asked each question once, on December 24, 2026, with one AI search tool%s. ChatGPT, Gemini and Copilot may give different answers.'

def tried(h,t,a,b,note,st=''): return f'<div class="try" style="{st}"><div><h3>{h}</h3><p>{t}</p></div><div class="ba"><div>Before<b>{a}</b></div><div class="g">After<b>{b}</b></div></div><small>{note}</small></div>'
