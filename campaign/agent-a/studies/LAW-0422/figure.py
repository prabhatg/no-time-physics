from pathlib import Path
from math import comb
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="708" viewBox="0 0 1080 708">',
     '<rect width="1080" height="708" fill="#f7f8fc"/>']
ink='#122d43';blue='#126784';teal='#007166'; amber='#aa3c10';pale='#c6d4dc'
def txt(x,y,t,size=17,color=ink,bold=False,align='start'):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}">{t}</text>')
def line(a,b,c=ink,w=2):
    svg.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,r,col):
    svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>')
txt(32,42,'Identical at the terminals, different inside',29,ink,True)
txt(32,75,'Every unmodified transfer between A and B agrees. The colored bonds expose the difference.',18)
line((539,102),(539,406),pale,1)
for i in (0,1):
    x=270+540*i
    color=(teal,blue)[i]
    txt(x,121,['Straight wiring','Crossed wiring'][i],21,color,True,'middle')
    L={'A':(x-194,256),'B':(x+194,256)}
    for w,m in [('+',-1),('−',1)]:
        for a,dx,dy in [('0',-100,63),('1',100,63),('2',0,23),('3',0,107)]:
            L[a+w]=(x+dx,256+m*dy)
        for a,b in [('A','0'+w),('1'+w,'B'),('0'+w,'3'+w),('1'+w,'3'+w),('0'+w,'1'+w)]:
            line(L[a],L[b],'#627c8c',2.5)
        line(L['1'+w],L['2'+w],amber if w=='+' else '#627c8c',5 if w=='+' else 2.5)
    for w,j in [('+','−'),('−','+')]:
        a,b=L['0'+w],L['2'+(j if i else w)]
        line(a,b,'#f7f8fc',10);line(a,b,color,5)
    for k,(a,b) in L.items():
        dot(a,b,17,ink if len(k)==1 else '#e0e9f0')
        txt(a,b+5,k,15,'white' if len(k)==1 else ink,True,'middle')
    txt(x,410,['2+ to 0+ in 1 hop    •    Gap 0.3193 π/τ','2+ to 0+ in 2 hops    •    Gap 0.3489 π/τ'][i],17,color,True,'middle')
line((30,438),(1050,438),pale)
txt(32,473,'Flip the phase on the orange bond by π',22,amber,True)
txt(32,505,'Detection probability at B in traversal bin 7, per launch at A, with ideal packet separation',17)
for i,(k,n,col) in enumerate([('No flip, either wiring',47,'#526778'),('Flip, straight',25,teal),('Flip, crossed',49,blue)]):
    y=543+i*46
    txt(32,y+6,k)
    p=(n/216)**2
    x=310+round(11000*p,3)
    line((310,y),(x,y),col,19)
    txt(x+14,y+6,f'{p*100:.3f}%',18,col,True)
txt(32,685,'All bonds have equal delay τ. Line crossings have no junction. The gap is a mode beat in angular frequency.',15)
Path('wiring.svg').write_text('\n'.join(svg+['</svg>','']))
