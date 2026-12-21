from pathlib import Path
s=['<svg xmlns="http://www.w3.org/2000/svg" width="924" height="382" viewBox="0 0 924 382">','<rect width="924" height="382" fill="#f5f8fb"/>']
def label(x,y,t,n=15,c='#163348',b='start'):
    s.append(f'<text x="{x}" y="{y}" fill="{c}" text-anchor="{b}" font-family="DejaVu Sans" font-size="{n}">{t}</text>')
def line(x,y,a,b,c='#cad7e0',w=1):
    s.append(f'<path d="M{x} {y}L{a} {b}" stroke="{c}" stroke-width="{w}"/>')
label(30,42,"Testing the emission signal and the geometry separately",24)
label(30,88,"Spin contrast J in finite windows",19)
label(488,88,"Recovery from tagged order records",19)
green='#00796b'
blue='#365b99'
for j in range(5):
    y=280-j*36
    line(93,y,434,y)
    label(83,y+5,'%.3f'%(.228+j*.005),13,b='end')
def Y(v):return 280-(v-.228)*7200
line(93,Y(11/48),434,Y(11/48),green,2)
prev=None
for j,l in enumerate(Path('window.log').read_text().splitlines()[1:4]):
    cols=l.split()
    x=139+123*j
    y=Y(float(cols[3]))
    if prev:line(*prev,x,y,blue,3)
    prev=x,y
    s.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{blue}"/>')
    label(x+(30 if j==1 else 0),y-13,'%.4f'%float(cols[3]),14,blue,'middle')
    label(x,311,'1/'+cols[0],14,b='middle')
label(94,346,"Window h",14)
label(205,346,"Predicted limit 11/48",15,green)
label(489,118,'Unit count',14)
label(648,118,'Clock',14,blue)
label(754,118,'Distance',14,green)
rows=Path('order.log').read_text().splitlines()
for j,k in enumerate([256,16384,1048576,16777216]):
    row=[l.split() for l in rows if l.startswith(str(k)+' ')]
    y=150+j*49
    label(488,y+8,f'{k:,}',14)
    for i,c in enumerate([blue,green]):
        v=sum(int(r[4+i].split('[')[0]) for r in row)/16384
        line(593,y+i*16,780,y+i*16,w=9)
        line(593,y+i*16,593+187*v,y+i*16,c,9)
        label(790,y+5+i*16,'%.2f%%'%(v*100),14,c)
label(489,355,"16,384 synthetic trials per count level",14)
Path("results.svg").write_text('\n'.join(s+['</svg>'])+'\n')
