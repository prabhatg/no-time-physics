"""Shared field diagnostics with one standard error across hosts."""
from pathlib import Path
def rows(name,key):return [r.split() for r in Path(name+'.log').read_text().splitlines() if r.startswith(key+' ')]
c=['#115977','#be481f','#72519a']
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 984 415" role="img"><title>Screening and fractional charge on a shared field</title><rect width="984" height="415" fill="#fbfaf5"/><g fill="#1a3342" font-family="sans-serif">')
def label(x,y,s,size=14,color='#1a3342',w=400):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{w}">{s}</text>')
def line(x,y,u,v,color='#d9ddda',width=1):
    print(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="{color}" stroke-width="{width}"/>')
def draw(coords,hue):
    for p,q in zip(coords,coords[1:]):line(*p,*q,hue,2.4)
    for x,y in coords:print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{hue}"/>')
label(35,40,'What does a shared field predict?',26,w=700)
label(35,69,'A frozen heavy-charge test and a separate 48-host test of the electric energy correction',15)
label(35,112,'Mean field between unit charges',18,w=700)
label(510,112,'Energy shift per length at light mass',18,w=700)
for i in range(6):
    y=333-35*i
    label(36,y+5,f'{i/5:.1f}')
    line(76,y,453,y)
    label(507,y+5,f'{.0025*i:.4f}',12)
    line(566,y,950,y)
for m in [0,1]:
    mu,se=[list(map(float,z[3:])) for z in rows('slab','physics12-1')]
    pts=[]
    for j in range(5):
        x=92+85*j;k=3+2*j+10*m
        y=333-175*mu[k];h=175*se[k]
        if not m:label(x-4,356,str(1+2*j))
        line(x,y-h,x,y+h,c[m],2)
        pts.append((x,y))
    draw(pts,c[m])
    label(92+102*m,142,'m = '+str(1+m),14,c[m],700)
    label(586+m*94,142,['Original','Centered'][m],14,c[m],700)
    mu,se=[list(map(float,z[3:])) for z in rows('disorder',['original','centered'][m])]
    for j,k in enumerate([2,5]):
        x=625+176*j+53*m
        y=333-14000*mu[k];h=14000*se[k]
        print(f'<rect x="{x}" y="{y}" width="42" height="{333-y}" fill="{c[m]}"/>')
        line(x+21,y-h,x+21,y+h,'#152b34',2)
        for dy in (-h,h):line(x+16,y+dy,x+26,y+dy,'#152b34',2)
        if m==1:
            Y=333-14000*[.003199,.006397][j]
            line(x-68,Y,x+57,Y,c[2],3)
            label(x-32,356,['q = ¼','q = ½'][j])
label(790,142,'Leading target',14,c[2],700)
label(110,389,'Separation in counted links, 24 rest hosts',14)
label(601,389,'Bars show raw shifts with one standard error',14)
print('</g></svg>')
