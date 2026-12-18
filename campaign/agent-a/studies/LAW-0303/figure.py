"""Read certificate and many-body logs. No fitted data."""
from math import log10
import re
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 413" width="940" height="413"><rect width="940" height="413" fill="#f8f9f5"/><g font-family="sans-serif" fill="#172a3c">')
def label(x,y,s,size=15,b=400,color='#172a3c',anchor='start'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{b}" text-anchor="{anchor}" fill="{color}">{s}</text>')
def line(x,y,w,col):
    print(f'<path d="M{x} {y}h{w}" stroke="{col}"/>')
label(32,40,'Two tests that expose an apparently successful fit',25,700)
label(34,83,'Spacelike interpolation',19,600)
label(34,106,'Relative error at six held-out squared momenta',14)
label(507,83,'Mirror response near zero energy',19,600)
label(507,106,'Guaranteed weight at the first wrong corners',14)
for j in range(-6,3,2):
    y=316-23*(j+6)
    label(75,y+4,str(10**(j+2))+'%',12,400,'#425465','end')
    line(84,y,350,'#c4cdd2')
for j in range(6):
    y=316-36*j
    label(539,y+4,str(10*j)+'%',12,400,'#425465','end')
    line(546,y,346,'#c4cdd2')
rows=[r for r in open('inverse.log') if r.strip().endswith(('pass','fail'))][5:]
for j,row in enumerate(rows):
    x=109+59*j
    z=row.split()[0]
    val=float(row.split('[')[-1].split()[0])
    h=23*(log10(val)+6)
    col='#b14320' if val>.01 else '#087765'
    print(f'<rect x="{x-16}" y="{316-h:.3f}" width="32" height="{h:.3f}" fill="{col}"/>')
    label(x,338,z,13,400,'#203143','middle')
line(84,224,350,'#b14320')
label(84,378,'Red bars exceed the 1% tolerance',15,500,'#aa4420')
for j,row in enumerate(open('mirror.log').readlines()[23:30]):
    x=568+j*50
    for i,val in enumerate(re.findall(r'\[([.0-9]+) ',row)[:2]):
        h=360*float(val)
        col=['#224e89','#0e867b'][i]
        print(f'<rect x="{x-17+17*i}" y="{316-h:.3f}" width="16" height="{h:.3f}" fill="{col}"/>')
    label(x,338,str(j+24),13,400,'#203143','middle')
label(546,378,'■  Layer profile',15,600,'#224e89')
label(687,378,'■  Adjacent layer',15,600,'#0e867b')
label(891,338,'g / 2',12)
print('</g></svg>')
