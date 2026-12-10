"""Rebuild the conditional probability plot from the evaluated diagnostics."""
from pathlib import Path
from fractions import Fraction
import csv
with open('diagnostics.csv') as f:
    data={(r['fault'],r['policy']):r for r in csv.DictReader(f)}
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 471" width="960" height="471">',
     '<title>Reading W first changes V for a missed exchange</title>',
     '<rect width="960" height="471" fill="#f7f9fb"/>']
ink='#182f46'
def label(x,y,s,sz=16,c=ink,bold=False,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{sz}" font-weight="{700 if bold else 400}" fill="{c}" text-anchor="{anchor}">{s}</text>')
label(36,43,'The first reading can hide a missed exchange',27,bold=True)
label(36,74,'Singlet probability on full extension, given B admission',17,'#49647b')
keys=[('W','first','W alone','#51749a'),('V','first','V alone','#00786c'),('WV','second','V after W','#b64523')]
for i,(_,_,s,c) in enumerate(keys):
    x=239+i*166
    svg.append(f'<rect x="{x}" y="99" width="19" height="13" fill="{c}"/>')
    label(x+27,112,s,16,bold=True)
for i,(a,name) in enumerate(zip(['intact','slip','damage'],['Intact','Missed exchange','Later damage'])):
    y=133+i*89
    if i==1:svg.append(f'<rect x="20" y="{y-4}" width="920" height="86" rx="7" fill="#e8eef4"/>')
    label(36,y+45,name,18,bold=True)
    for j,(p,f,_,c) in enumerate(keys):
        v=Fraction(data[a,p][f])
        top=y+j*24+6
        width=float(v*2320)
        svg.append(f'<rect x="240" y="{top}" width="580" height="14" fill="#d8e1ea"/>')
        svg.append(f'<rect x="240" y="{top}" width="{width}" height="14" fill="{c}"/>')
        label(249+width,top+13,str(v),16,c,True)
label(36,426,'A missed exchange gives zero on V alone. After W, the same fault gives 1/8.',17,bold=True)
label(36,452,'The bars show exact model probabilities. Each gray track spans zero to 1/4.',15,'#49647b')
Path('diagnosis.svg').write_text('\n'.join(svg+['</svg>','']))
