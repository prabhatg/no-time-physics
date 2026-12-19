"""Cover diagnostics with one standard error across hosts."""
from pathlib import Path
def rows(name,key):return [r.split() for r in Path(name+'.log').read_text().splitlines() if r.startswith(key+' ')]
c=['#115977','#be481f','#72519a']
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 984 415" role="img"><title>Cover histories and inclusive pair observations</title><rect width="984" height="415" fill="#fbfaf5"/><g fill="#1a3342" font-family="sans-serif">')
def label(x,y,s,size=14,color='#1a3342',w=400):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{w}">{s}</text>')
def line(x,y,u,v,color='#d9ddda',width=1):
    print(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="{color}" stroke-width="{width}"/>')
def draw(coords,hue):
    for p,q in zip(coords,coords[1:]):line(*p,*q,hue,2.4)
    for x,y in coords:print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{hue}"/>')
import math
label(30,39,'What survives a join?',26,w=700)
label(30,66,'Rest laboratory   /   96 independent orders per count   /   bars show one standard error',15)
for j in (0,1):
    left=82+478*j
    label(left-47,111,['Pair probability on a tip link','Probability all hidden outputs are empty'][j],17,w=700)
    def Y(p):return 334-190*(p/.5 if not j else (math.log10(p)+24)/24)
    for t in ([0,.1,.2,.3,.4,.5] if not j else [1,1e-6,1e-12,1e-18,1e-24]):
        y=Y(t)
        line(left,y,left+354,y)
        label(left-50,y+5,f'{t:g}',13)
    pts=[]
    for i,n in enumerate([32,128,512]):
        r=[z for z in rows('covers',str(n)) if z[1]=='1']
        p,se=[float(z[8 if j==0 else 10]) for z in r]
        x=left+36+139*i
        pts.append((x,Y(p)))
        line(x,Y(p-se),x,Y(p+se),c[j],2)
        for y in [Y(p-se),Y(p+se)]:line(x-6,y,x+6,y,c[j],2)
        label(x-26,Y(p)-17,f'{p:.3f}' if not j else f'{p:.2g}',14,c[j],700)
        label(x-11,358,str(n))
    draw(pts,c[j])
    label(left+107,390,'Interior event count',14)
print('</g></svg>')
