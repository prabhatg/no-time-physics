"""Shared field diagnostics with one standard error across hosts."""
from pathlib import Path
def rows(name,key):return [r.split() for r in Path(name+'.log').read_text().splitlines() if r.startswith(key+' ')]
c=['#115977','#be481f','#72519a']
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 984 415" role="img"><title>Quarter-charge shift and independent distance estimates</title><rect width="984" height="415" fill="#fbfaf5"/><g fill="#1a3342" font-family="sans-serif">')
def label(x,y,s,size=14,color='#1a3342',w=400):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{w}">{s}</text>')
def line(x,y,u,v,color='#d9ddda',width=1):
    print(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="{color}" stroke-width="{width}"/>')
def draw(coords,hue):
    for p,q in zip(coords,coords[1:]):line(*p,*q,hue,2.4)
    for x,y in coords:print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{hue}"/>')
label(30,40,'What survives refinement?',26,w=700)
label(30,69,'Left, static energy per length on 16 rest cuts per size. Right, 24 cuts per density. Error bars show one SE.',14)
label(29,112,'Quarter-charge energy shift',19,w=700)
label(516,112,'Distance disagreement, RMS',19,w=700)
for x,xx in [(70,457),(555,942)]:
    for j in range(5):
        y=335-44*j
        line(x,y,xx,y)
        label(x-47,y+4,('%.3f'%(j*.002) if x==70 else '%.2f'%(j*.08)),12)
def series(data,col,base,step,scale):
    pts=[]
    for j,(mu,se) in enumerate(data):
        x=base+j*step;y=335-scale*mu;r=scale*se
        line(x,y-r,x,y+r,col,2)
        for z in [y-r,y+r]:line(x-4,z,x+4,z,col)
        pts.append((x,y))
    draw(pts,col)
for k,l in enumerate(['0','3']):
    arr=[(float(v[4]),float(v[6])) for v in rows('smooth',l)]
    series(arr,c[k],101,161,22000)
    label(82+135*k,140,['Raw weights','Smoothed'][k],14,c[k],700)
line(70,335-22000*.003199,457,335-22000*.003199,c[2],2)
label(347,140,'Target',14,c[2],700)
import re
s=[list(map(float,re.findall(r'[-+]?\d*\.\d+',r))) for r in Path('ruler.log').read_text().splitlines()[1:]]
for i in range(3):
    series([(r[i],r[i+4]) for r in s],c[i],579,112,550)
    label(537+136*i,140,['Corr.–count','Corr.–true','Count–true'][i],13,c[i],700)
for i in range(3):label(94+161*i,359,str(8+2*i))
for i in range(4):label(567+112*i,359,str(24*2**i))
label(215,390,'Sites on ring')
label(650,390,'Events per unit area')
print('</g></svg>')
