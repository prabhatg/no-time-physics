"""Record distinguishability, exact curves from the analytic result."""
from math import sqrt,log10
print('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="405" viewBox="0 0 960 405"><rect width="960" height="405" fill="#f6f9fc"/>')
def label(x,y,s,size=15,bold=400,anchor='start',color='#182e45'):
    print(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" text-anchor="{anchor}" font-size="{size}" font-weight="{bold}" fill="{color}">{s}</text>')
def line(a,b,c,d,col='#cbd6df',w=1):
    print(f'<path d="M {a} {b} L {c} {d}" stroke="{col}" stroke-width="{w}"/>')
label(36,40,'A common past hides a local difference',25,700)
label(36,68,'Both orders have the same proper stems. Only the left order contains two separated laboratory chains.',15)
for i in [0,1]:
    x=113+189*i
    for a,b in ([(0,2),(1,3)] if not i else [(0,2),(1,3),(2,3)]):
        line(x+66*(a%2),233-59*(a//2),x+66*(b%2),233-59*(b//2)-i*48*(b==3),'#183958',3)
    for a in range(4):
        y=233-59*(a//2)-i*48*(a==3)
        print(f'<circle cx="{x+66*(a%2)}" cy="{y}" r="9" fill="#02796a"/>')
    line(x,233,x+33,276,'#183958',2);line(x+66,233,x+33,276,'#183958',2)
    line(x+33,276,x+33,313,'#183958',2)
    for y in [276,294,313]:print(f'<circle cx="{x+33}" cy="{y}" r="5" fill="#415d74"/>')
    label(x+33,105,['Two labs','One shared future'][i],15,700,'middle')
    label(x+33,341,'Same earlier chain',14,400,'middle')
label(494,105,'Minimum error, equal priors and one copy',16,700)
def X(n):return 508+365*log10(n/4)/3
def Y(p):return 310-343*p
for h in range(2,6):
    y=Y(h/10)
    line(508,y,873,y);label(498,y+5,str(h*10)+'%',13,400,'end')
for n in [4,40,400,4000]:
    label(X(n),335,str(n),13,400,'middle')
line(508,Y(.5),873,Y(.5),'#be4e29',3)
label(510,128,'Cutoff below order size',13,700,color='#a04121')
pts=[]
for n in range(4,4001):
    if n>100 and n%10:continue
    y=Y((1-sqrt(2*n+1)/(n+1))/2)
    pts.append(f'{X(n):.2f},{y:.2f}')
print('<polyline points="'+' '.join(pts)+'" stroke="#02796a" fill="none" stroke-width="3"/>')
label(660,231,'All sizes included',14,700,color='#02796a')
label(693,365,'Total events, logarithmic axis',14,400,'middle')
label(36,386,'LAW-0308   /   Uniform normalized stem indicators',13,700,color='#52697a')
print('</svg>')
