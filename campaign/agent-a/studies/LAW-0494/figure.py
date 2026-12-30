"""Recreate the figure without plotting dependencies."""
from score import *
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="488" viewBox="0 0 1080 488" font-family="DejaVu Sans, sans-serif">',
     '<title>Clock comparisons and a conditional prediction for moving atoms</title>',
     '<rect width="1080" height="488" fill="#fbfaf6"/>']
ink,blue,red,gray='#142d40','#00766e','#b33f25','#546370'
def label(x,y,s,size=14,col=ink,anchor='start',bold=400):
    out.append(f'<text x="{x}" y="{y}" fill="{col}" text-anchor="{anchor}" font-size="{size}" font-weight="{bold}">{s}</text>')
def line(x,y,X,Y,col='#d9dfdf',width=1):
    out.append(f'<path d="M{x:.2f} {y:.2f} L{X:.2f} {Y:.2f}" stroke="{col}" stroke-width="{width}"/>')
label(38,39,'01   Five strontium clocks',22,ink,bold=700)
label(566,39,'02   Two moving cesium paths',22,ink,bold=700)
label(38,68,'Height inferred from redshift (cm)',16,gray)
label(566,68,'Maximum contrast after 20 s, independent site histories',16,gray)
line(532,24,532,462)
X=lambda a:88+364*a
Y=lambda a:354-180*a
for t in [0,.25,.5,.75,1,1.25]:
    line(88,Y(t),496,Y(t))
    label(76,Y(t)+5,'%g'%t,anchor='end')
    if t<=1:label(X(t),381,'%g'%t,anchor='middle')
line(88,354,496,354,ink)
line(X(0),Y(0),X(1.07),Y(1.07),gray,2)
h,_,row=list(csv.reader(open('Zheng4.csv')))
for pair,y,e in zip(h[::2],row[::2],row[1::2]):
    j,k=map(int,pair[1:-1].split(','))
    x=X((k-j)/4)+(j-1-(4-k+j)/2)*14
    y,e=map(float,(y,e))
    line(x,Y(y-e),x,Y(y+e),blue,2)
    out.append(f'<circle cx="{x}" cy="{Y(y)}" r="5" fill="{blue}"/>')
label(292,412,'Laboratory separation (cm)',16,ink,'middle',700)
label(38,446,'Zheng et al., Fig. 4  ·  marginal errors, shared clocks',14,gray)
label(38,467,'Points offset horizontally for clarity. Line shows equality.',14,gray)
X=lambda a:624+400*(a-.2)/.8
Y=lambda a:104-25*a
for t in range(0,-11,-2):
    line(624,Y(t),1024,Y(t))
    label(612,Y(t)+5,'1' if t==0 else '1e%d'%t,anchor='end')
for i in range(2,11,2):label(X(i/10),381,'%.1f'%(i/10),anchor='middle')
line(624,354,1024,354,ink)
data=scans()['Xu'][-1]
low=tests(data,val('xu'),False,0)[-1]
line(624,Y(log10(low)),1024,Y(log10(low)),red,2)
label(1023,Y(log10(low))-9,'Xu lower limit at 20.02 s',14,red,'end',700)
r=-expm1(-u)
pts=[]
for i in range(801):
    v=.2+i*.001
    L=round(c/v)
    x=L*r%1
    a=20*log1p(-4*x*(1-x)*sin(w*dt/2)**2)/(L*dt*log(10))
    pts.append('%.2f,%.2f'%(X(v),Y(a)))
out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{blue}" stroke-width="3"/>')
label(824,412,'Speed relative to hypothetical sites (m/s)',16,ink,'middle',700)
label(566,446,'The curve assumes straight, disjoint paths across new sites.',14,gray)
label(566,467,'The speed is hypothetical. The Xu line is a reference only.',14,gray)
open('geometry.svg','w').write('\n'.join(out+['</svg>'])+'\n')
