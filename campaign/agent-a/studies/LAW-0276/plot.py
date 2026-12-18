"""Plot the exact linear solution, in its normalization, varying the wave number."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from pump import val, pi, sin, quad
out=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="620" viewBox="0 0 960 620" font-family="sans-serif" fill="#203346"><rect width="960" height="620" fill="#fafbfd"/>']
def label(x,y,t,size=15,c='#203346',a='start'):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{a}">{t}</text>')
def line(x,y,X,Y,col,extra=''):
    out.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{col}" {extra}/>')
def X(u):return 94+157*(u-1.5)
colors=['#52439a','#007d74','#bb4815']
label(32,39,'One cone reading, opposite gravitational responses',25)
label(32,67,'Two equal-energy preparations differ only in the initial sign of the massive field.',16)
label(32,96,'●  Shared reading',15,colors[0])
label(233,96,'●  Positive initial field',15,colors[1])
label(463,96,'●  Negative initial field',15,colors[2])
curves=[[] for i in range(5)]
for i in range(301):
    u=1.5+i/60
    k=pi*u
    def photon(r):
        return quad(lambda t:-2*k*val(t,k,r)[5]*sin(k*(.5-t)),0,.5,epsabs=1.e-12)[0]
    r1=val(.5,k,1);r2=val(.5,k,-3)
    for a,n in zip(curves,[r1[0],r1[3],r2[3],photon(1),photon(-3)]):a.append((X(u),n))
for j,(name,ii,scale) in enumerate([('Field difference',[0],.025),('Ricci focusing',[1,2],.8),('Photon redshift contrast',[3,4],.024)]):
    y=188+j*145
    label(96,y-57,name,15)
    for x in [2,3,4,5,6]:
        line(X(x),y-47,X(x),y+48,'#dce3ec')
        if j==2:label(X(x),y+71,x,14,a='middle')
    for val0 in [-scale,0,scale]:
        yy=y-46*val0/scale
        label(80,yy+5,'%g'%val0,13,a='end')
        line(94,yy,879,yy,'#8592a0' if not val0 else '#e4e8ed')
    line(X(2.860593306),y-50,X(2.860593306),y+50,'#526171','stroke-dasharray="4,3"')
    for i in ii:
        pts=' '.join('%.2f,%.2f'%(x,y-46*n/scale) for x,n in curves[i])
        out.append(f'<polyline points="{pts}" fill="none" stroke="{colors[0 if i==0 else 1+(i-1)%2]}" stroke-width="2.5"/>')
label(894,550,'k / π',15)
label(32,591,'Dashed line at k / π = 2.8606 marks a zero of the cone reading. Both physical responses remain nonzero.',15)
print('\n'.join(out+['</svg>']))
