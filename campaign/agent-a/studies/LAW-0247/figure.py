"""Published scores only. SVG with no external dependencies."""
import numpy as np
rows=np.loadtxt('tanh.log',skiprows=1,max_rows=72)
ink='#17354a'
teal='#027669'
red='#b14026'
print('<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="530" viewBox="0 0 1080 530"><rect width="1080" height="530" fill="#fafbf9"/>')
def label(x,y,s,n=15,col=ink,anc='start',w=400):
    print(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-size="{n}" fill="{col}" text-anchor="{anc}" font-weight="{w}">{s}</text>')
def line(x,y,X,Y,c='#d8e0e2',w=1):
    print(f'<path d="M{x:.2f},{y:.2f} L{X:.2f},{Y:.2f}" stroke="{c}" stroke-width="{w}"/>')
label(32,40,'The plasma still matters after a smooth exit',28,ink,'start',700)
label(32,73,'5.43 meV scalar   /   tanh hazard width 2   /   both heating and cooling included   /   numerical projections',16)
label(32,124,'Cold density relative to target',18,ink,'start',700)
label(585,124,'At the cooling crossing of 170 GeV',18,ink,'start',700)
for t in [0,.25,.5,.75,1]:
    yy=436-t*257
    line(100,yy,511,yy,ink if t==1 else '#cdd8da',1.7 if t==1 else 1)
    label(88,yy+5,'%g'%t,14,ink,'end')
label(509,169,'target',14,ink,'end')
for x,g in zip([177,310,443],[.3,1,4]):
    label(x,465,str(g),15,ink,'middle')
    for j,col in enumerate([teal,red]):
        a=rows[(rows[:,0]==[.1,.15][j])&(rows[:,1]==2)&(rows[:,2]==g)][0]
        xx=x-29+58*j
        v=a[-1]
        print(f'<rect x="{xx-24}" y="{436-v*257:.3f}" width="48" height="{257*v:.3f}" fill="{col}"/>')
        label(xx,426-v*257,'%.2f'%v,14,col,'middle',700)
label(306,503,'Decay width Γ / H (inflation)',16,ink,'middle')
for j,col in enumerate([teal,red]):
    x=590+218*j
    line(x,168,x+28,168,col,5)
    label(x+40,173,['H / m = 0.10','H / m = 0.15'][j],16,col)
label(585,219,'At Γ / H = 0.3 the remaining vacuum and dust',16)
label(585,243,'carry this fraction of the plasma energy',16)
for j,(c,p) in enumerate([(teal,.71283),(red,.16679)]):
    y=281+49*j
    line(590,y,985,y,'#e6ebec',21)
    line(590,y,590+p*395,y,c,21)
    label(996,y+5,'%.1f%%'%(100*p),15,c)
line(585,372,1046,372)
label(585,409,'Entropy continues to rise.',18,ink,'start',700)
label(585,442,'In these two runs comoving entropy grows',16)
label(585,467,'another 64% and 14% after this crossing.',16)
print('</svg>')
