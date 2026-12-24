L='<img class="logo" src="logo.png" alt="eFounder">'
def doc(name,title,extra,pages):
    n=len(pages); out=[]
    for i,(cls,style,h) in enumerate(pages):
        ft='' if i==0 else f'<div class="ft"><span>efounder.club</span><span>{i+1} of {n}</span></div>'
        out.append(f'<section class="pg {cls}" style="{style}">{h}{ft}</section>')
    open(name+'.html','w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mulish:wght@400;500;600;700;800&display=swap"><link rel="stylesheet" href="base.css"><style>{extra}</style></head><body>{"".join(out)}</body></html>')
def cover(band,title,hook,art,who,need):
    return f'<div class="top"><div class="chipw">{L}</div><span class="hub">Insight Hub</span></div><div><span class="band">{band}</span></div><h1>{title}</h1><p class="hook">{hook}</p><div class="art">{art}</div><div class="who"><p><b>Who it’s for</b>{who}</p><p><b>What you need</b>{need}</p></div>'
def far(rows): return '<h3 style="margin-bottom:6mm">How far do you want to go?</h3><div class="far">'+''.join(f'<div><div class="p">{p}</div><div><div class="bar"><i style="width:{p}"></i></div><b>{a}</b><br><span>{b}</span></div></div>' for p,a,b in rows)+'</div>'
def quote(q,n,t,f): return f'<div class="q"><p>“{q}”</p><p class="n">{n}<span>{t}</span></p><p class="f">{f}</p></div>'
B1='Stores making $1,000 to $5,000 a month';B2='Stores making $5,000 to $20,000 a month';B3='Stores making $20,000 a month and beyond'
