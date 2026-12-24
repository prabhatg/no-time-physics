"""Quantitative diagram from published phase estimates and locked targets."""
import csv
with open('phases.csv') as f:
    data={a['test']:a for a in csv.DictReader(f)}
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="506" viewBox="0 0 1100 506">',
   '<rect width="1100" height="506" fill="#f6f9fb"/>']
ink='#153550'
sea='#006f65'
orange='#b04721'
pale='#cedbe4'
def label(x,y,t,size=16,c=ink,w=400):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" font-family="DejaVu Sans" font-weight="{w}" fill="{c}">{t}</text>')
def line(x,y,u,v,c,w=2):
    s.append(f'<path d="M {x} {y} L {u} {v}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    s.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>')
def target(x,y):
    s.append(f'<path d="M {x-9} {y} l9 -9 l9 9 l-9 9 z" fill="{sea}"/>')
def cross(x,y):
    for a in [1,-1]:line(x-7,y+7*a,x+7,y-7*a,orange,3)
label(33,42,'A full turn and a full winding test different claims',28,ink,700)
dot(40,78,ink);label(56,84,'Measurement with quoted uncertainty')
target(450,78);label(470,84,'Conditional prediction')
cross(760,78);label(779,84,'Competing prediction')
for y,k,title,units,start,end,ticks in [
    (162,'neutron','Neutron precession','period in degrees',300,800,[360,450,540,630,720]),
    (300,'third','Hall filling 1/3','winding in cycles',-.5,.5,[-.5,-.25,0,.25,.5]),
    (397,'fifths','Hall filling 2/5','inner mode, cycles',-.5,.5,[-.5,-.25,0,.25,.5])]:
    a=data[k]
    obs,err,m,b=map(float,[a[t] for t in ('observed','error','target','other')])
    def pos(z):return round(300+(z-start)*720/(end-start),3)
    label(34,y-10,title,20,ink,700)
    label(34,y+16,units,16)
    label(34,y+40,('%g ± %g'%(obs,err)).replace('-','−'),16)
    line(300,y,1020,y,pale)
    for j in ticks:
        x=pos(j)
        line(x,y-30,x,y+21,pale,1)
        label(x-15,y+43,str(j).replace('-','−'),14)
    line(pos(obs-err),y-14,pos(obs+err),y-14,ink,3)
    for e in (obs-err,obs+err):line(pos(e),y-21,pos(e),y-7,ink)
    dot(pos(obs),y-14,ink)
    target(pos(m),y+8)
    cross(pos(b),y+8)
line(34,229,1050,229,pale)
label(34,482,'Hall phases wrap at ±0.5 cycles. Both ordinary exchange signs predict zero statistical phase for a full winding.',16)
open('turn.svg','w').write('\n'.join(s+['</svg>'])+'\n')
