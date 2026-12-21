"""Deterministic SVG built from the replay logs."""
from pathlib import Path
from math import log10
ink='#192e45';muted='#476176';grid='#d6e0e8';blue='#205c96';teal='#037864';red='#ae402c'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="457" viewBox="0 0 1160 457"><rect width="1160" height="457" fill="#f7f9fb"/>']
def label(x,y,t,size=14,col=ink,weight=400,anc='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anc}">{t}</text>')
def line(x,y,r,t,col=grid,width=1):
    s.append(f'<path d="M{x:.2f} {y:.2f} L{r:.2f} {t:.2f}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,col):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{col}" stroke="white"/>')
label(31,38,'What a vacuum fit can select',25,ink,700)
label(31,68,'The spin optimum shifts away from the starting density. Short-distance modes move the scalar fit.',17,muted)
label(31,111,'Interacting ring  /  20 sites',19,ink,700)
label(602,111,'Scalar ball  /  outer wall at 8n',19,ink,700)
label(31,137,'Relative entropy in thousandths of a nat',14,muted)
label(602,137,'Fitted bulk coefficient',14,muted)
def textrows(p):
    return [x.split() for x in Path(p+'.log').read_text().splitlines() if x]
sp=[x for x in textrows('spin') if x[0]=='20']
ba=[x for x in textrows('ball') if x[0]=='lmax'][:12]
def chart(x,axis,marks,seq,y,title):
    X=lambda i:x+405*i/(len(axis)-1)
    for t in marks:
        line(x,y(t),x+405,y(t))
        label(x-15,y(t)+5,('%g'%t).lstrip('0') if t else '0',14,muted,400,'end')
    for i,a in enumerate(axis):label(X(i),387,str(a),15,muted,400,'middle')
    label(x+200,412,title,14,muted,400,'middle')
    for values,col in seq:
        for i,v in enumerate(values):
            if i:line(X(i-1),y(values[i-1]),X(i),y(v),col,3)
        for i,v in enumerate(values):dot(X(i),y(v),col)
chart(90,[6,8,10],[0,2,4,6],[([1000*float(r[j]) for r in sp],col) for j,col in [(3,blue),(10,teal)]],lambda t:360-28*t,'Interval length L')
Y=lambda t:360-22000*(t-.160)
chart(681,[8,16,32,64],[.160,.162,.164,.166,.168],[([float(r[3]) for r in ba[j::3]],col) for j,col in [(1,teal),(2,blue)]],Y,'Radial sites n')
for i in range(675,1086,12):line(i,Y(1/6),i+6,Y(1/6),red,1.5)
label(1097,Y(1/6)+5,'1/6',15,red,700)
for x,t,c in [(90,'Site density',blue),(291,'Fitted density',teal),(681,'Modes through n',blue),(883,'Modes through n/4',teal)]:
    dot(x,437,c);label(x+13,442,t,14,c,700)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
