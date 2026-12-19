"""Publication plot generated from exact finite spectra and enumerated order means."""
from pathlib import Path
def rows(name,key):return [r.split() for r in Path(name+'.log').read_text().splitlines() if r.startswith(key+' ')]
c=['#115977','#be481f','#72519a']
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 984 415" role="img"><title>Electric flux remaining between integer external charges</title><rect width="984" height="415" fill="#fbfaf5"/><g fill="#1a3342" font-family="sans-serif">')
def label(x,y,s,size=14,color='#1a3342',w=400):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{w}">{s}</text>')
def line(x,y,u,v,color='#d9ddda',width=1):
    print(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="{color}" stroke-width="{width}"/>')
def draw(coords,hue):
    for p,q in zip(coords,coords[1:]):line(*p,*q,hue,2.4)
    for x,y in coords:print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{hue}"/>')
for j in range(2):
    x=64+j*486
    label(x-38,35,['Regular staggered chain','All-cover order model'][j],21,w=700)
    label(x-38,60,['Mean electric flux • 16 sites • spacing 1','Mean path flux • exact average within each height'][j])
    for i in range(5):
        y=295-i*51
        line(x,y,x+372,y)
        label(x-40,y+5,str(i/4),12)
    for i in range(7 if not j else 4):
        label(x+(62 if j==0 else 124)*i-5,319,str(1+2*i if j==0 else 2+i))
    label(x+61,345,['Spatial separation in links','Root-to-tip height in covers'][j],15)
    for i,m in enumerate([1,2,4] if j==0 else [1,2,3]):
        if not j:
            pts=[(x+31*(int(t[8])-1),295-204*float(t[11])) for t in rows('regular','external') if int(t[7])==m]
        else:
            pts=[(x+124*(int(t[8])-2),295-204*float(t[12])) for t in rows('covers','layer') if int(t[9])==m]
        assert len(pts)==(7 if not j else 4)
        draw(pts,c[i])
        label(x+i*128,377,('mass ' if not j else 'cost a = ')+str(m),14,c[i],700)
label(49,402,'The horizontal axes measure different quantities. The right panel uses a timelike path as a diagnostic.',14)
print('</g></svg>')
