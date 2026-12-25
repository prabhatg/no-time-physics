"""Rebuild both panels from the exact enumeration and Bell inputs."""
from math import log10, sqrt
import csv
from pathlib import Path
from xml.etree import ElementTree as E
doc=E.Element('svg',xmlns='http://www.w3.org/2000/svg',width='1100',height='470',viewBox='0 0 1100 470')
def rect(x,y,w,h,color):
    E.SubElement(doc,'rect',x=str(x),y=str(y),width=str(w),height=str(h),fill=color)
def text(x,y,label,size=15,color='#203448',align='start',bold=False):
    E.SubElement(doc,'text',x=str(x),y=str(y),fill=color,style=f'font: {"bold" if bold else "normal"} {size}px sans-serif;text-anchor:{align}').text=str(label)
def line(p,c,w=1):
    E.SubElement(doc,'polyline',points=' '.join(f'{x:.3f},{y:.3f}' for x,y in p),fill='none',stroke=c,**{'stroke-width':str(w)})
def curve(p,c):
    line(p,c,3)
    for x,y in p:
        E.SubElement(doc,'circle',cx=f'{x:.3f}',cy=f'{y:.3f}',r='4',fill=c)
teal,red,grey='#006c72','#b14124','#d5dfe6'
rect(0,0,1100,470,'white')
text(32,38,'01    Same three phase directions',22,bold=True)
text(32,66,'Distinct sites reached within R moves, log scale')
text(562,38,'02    How large can the Bell signal be?',22,bold=True)
text(562,66,'Independent rotation errors on two spin-one carriers')
for i in range(6):
    y=360-45*i
    line([(94,y),(502,y)],grey)
    text(84,y+5,f'{10**i:,}',14,align='end')
for i in range(5):
    y=360-60*i
    line([(624,y),(1050,y)],grey)
    text(611,y+5,f'{2+.1*i:.1f}',14,align='end')
data=[list(map(int,l.split()[-3:])) for l in Path('checks.log').read_text().splitlines() if l.startswith('radius,')]
for r,_,_ in data:
    text(98+(r-1)*56,384,r,14,align='middle')
for j,c in ((1,teal),(2,red)):
    curve([(98+(row[0]-1)*56,360-45*log10(row[j])) for row in data],c)
text(240,114,'Central extension',15,red,bold=True)
text(330,294,'Ordinary lattice',15,teal,bold=True)
text(296,418,'Move budget R',16,align='middle')
p=[]
for m in range(1,21):
    x=628+(m-1)*22
    v=m/(m+2)
    b=(1-v*(m-1)/(m+3))/3
    p.append((x,360-600*(max(2.,2*(sqrt(2)*v*sqrt(v*v+4*b*b)+b*b))-2)))
    if m%2==0 or m==1:
        text(x,384,m,14,align='middle')
d=list(csv.DictReader(open('readings.csv')))[-1]
y=360-600*(float(d['reading'])-2)
dy=600*float(d['se'])
rect(624,y-dy,426,2*dy,'#fae6df')
line([(624,y),(1050,y)],red,2)
text(634,y-dy-9,'Munich  2.221 ± 0.0332',15,red,bold=True)
curve(p,teal)
text(637,323,'Upper bound',15,teal,bold=True)
text(835,418,'Spinor overlap count M',16,align='middle')
text(550,454,'Left shows exact graph counts. Right shows an analytical ceiling and a published one-standard-error band.',14,align='middle')
E.ElementTree(doc).write('frame.svg',encoding='utf-8')
