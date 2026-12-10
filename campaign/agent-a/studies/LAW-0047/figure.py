"""Draw the nominal turn from recorded pulse rows. SVG needs no plotting stack."""
from csv import DictReader
from fractions import Fraction
from html import escape
from pathlib import Path
def rows(n):
    with open(n+'.csv') as f:return list(DictReader(f))
pulses=rows('pulses')
results=rows('results')
def data(tag):
    r=next(row for row in results if row['case']==tag)
    one=next(row for row in pulses if row['case']==tag and row['way']=='H2X' and row['stamp']=='36')
    two=next(row for row in pulses if row['case']==tag and row['way']=='X2H' and row['i']=='36')
    return [int(row[key]) for row,key in [(one,'i'),(one,'release'),(two,'physical'),(two,'stamp'),(r,'reach')]]
ink='#112e44';muted='#435d6c';blue='#076f72';rust='#af431c';light='#d3dddf'
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 644" width="1100" height="644" role="img" aria-labelledby="title">',
   '<title id="title">Both records show 12 to 108. Only the direct route spans 48 marks.</title>',
   '<rect width="1100" height="644" fill="#fcfbf7"/>']
def label(x,y,t,n=17,col=ink,weight=400,align='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{n}" fill="{col}" font-weight="{weight}" text-anchor="{align}">{escape(str(t))}</text>')
def line(x,y,a,b,col=light,w=1):
    s.append(f'<path d="M{x} {y} L{a} {b}" fill="none" stroke="{col}" stroke-width="{w}"/>')
def dot(x,y,col,r=6):
    s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>')
label(40,40,'LAW-0047     /     REUNION SIMULATION',16,blue,700)
label(40,86,'Identical clock records hide a 12-mark difference',34,ink,700)
label(40,124,'The home dial reads 12 at issue and 108 at receipt. The physical ports reveal the wait.',19,muted)
line(40,154,1050,154)
label(40,191,'Home dial',17,ink,700)
def x(n):return 215+6.65*n
for t in range(0,121,12):
    line(x(t),202,x(t),432)
    label(x(t),191,str(t),16,muted,400,'middle')
for y,tag,desc in [(260,'d3m12s0g0','Direct'),(380,'d2m12s1g1','Buffered')]:
    i,l,e,r,L=data(tag)
    label(40,y-2,desc,21,ink,700)
    label(40,y+24,f'{L} marks',17,muted)
    line(x(i),y,x(r),y,rust,14)
    line(x(l),y,x(e),y,blue,14)
    for z in sorted(set([i,l,e,r])):
        dot(x(z),y,ink)
        label(x(z),y-20,z,17,ink,700,'middle')
    label(x(60),y+34,f'{e-l} counts in transit',16,blue,700,'middle')
    if i!=l:
        label(x((i+l)/2),y+33,'+12',16,rust,700,'middle')
        label(x((e+r)/2),y+33,'+12',16,rust,700,'middle')
line(40,456,1050,456)
line(46,484,78,484,blue,10);label(93,490,'In transit',17)
line(232,484,264,484,rust,10);label(279,490,'Held at port',17)
label(1050,490,'Both trips end at 120 home ticks and 72 traveller ticks.',17,muted,400,'end')
label(40,552,'Range from displayed stamps',18,muted)
label(570,552,'Range from the buffered route’s ports',18,muted)
label(40,598,'(108 − 12) / 2 = 48 marks',26,ink,700)
label(570,598,'(96 − 24) / 2 = 36 marks',26,blue,700)
Path('ports.svg').write_text('\n'.join(s+['</svg>','']))
