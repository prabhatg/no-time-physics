"""Plot the two tests from the frozen data. Standalone SVG, no web fonts."""
from pathlib import Path
from math import log10
import re
def out(x,y,t,size=15,color='#1a3346',anchor='start',weight=400):
    print(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}">{t}</text>')
def line(x,y,u,v,c='#d7e0e4'):
    print(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" />')
def dot(x,y,c):
    print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{c}"/>')
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 450" font-family="system-ui,sans-serif"><title>Triplet sign alternates and rectangle subdivision fails</title><rect width="1080" height="450" fill="#f8fafb"/>')
out(38,40,'LAW-0312    /    Two ways a color law can fail',25,weight=700)
out(38,84,'A   Triplet on a balanced cycle',20,weight=600)
out(565,84,'B   Can two halves form the full loop?',20,weight=600)
out(38,112,'log₁₀ |W₃|   ·   unit hops, mass 2')
out(565,112,'Fourth-moment gap / T²   ·   R = 1, tension = 1')
pos='#007267';neg='#bb4323'
for j in range(6):
    y=144+42*j;line(78,y,495,y);out(66,y+5,str(-2*j),14,anchor='end')
for l in Path('fermion.log').read_text().splitlines():
    if not l.startswith('balanced 0 2 '):continue
    a=l.split();h=int(a[3]);w=float(a[5])
    if h>13:continue
    x=92+35*(h-2)
    dot(x,144-21*log10(abs(w)),pos if w>0 else neg)
    out(x,377,str(h*2-2),13,anchor='middle')
for j in [-3,-2,-1,0,1]:
    y=190-46*j;line(636,y,1040,y,'#405971' if j==0 else '#d7e0e4')
    out(624,y+5,format(j/10,'.1f'),14,anchor='end')
for l in Path('glue.log').read_text().splitlines():
    if not l.startswith('candidate '):continue
    j=int(l.split()[1])
    if j<2:continue
    x=648+54*(j-2)
    v=float(re.findall(r'\[([^ ]+)',l)[-1])
    dot(x,190-460*v,neg if v>0 else pos);out(x,377,str(j),13,anchor='middle')
out(79,402,'Interior events');out(635,402,'Slice exponent j, with T = 10⁻ʲ')
out(79,430,'Negative mean',15,neg);out(242,430,'Positive mean',15,pos)
out(635,430,'Above zero rules out a common link field',15,neg)
print('</svg>')
