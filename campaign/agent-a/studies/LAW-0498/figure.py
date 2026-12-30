ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="484" font-family="DejaVu Sans,sans-serif"><title>Reference energy and measured cesium contrast</title><rect width="1120" height="484" fill="#f9fbfa"/>']
def line(x,y,u,v,c=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,s,size=14,c=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def dot(x,y,c,r):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def curve(vals,c):
    pts=' '.join('%.3f,%.3f'%xy for xy in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
from math import sqrt
from score import majorants,caps,inputs
label(38,38,"A   Which reference can read the recoil?",21,ink,b=700)
label(38,66,"Calculations for two pure energy distributions",16,gray)
label(583,38,"B   Which clocks keep the fringe?",21,ink,b=700)
label(583,66,"Xu et al.   •   T = 0.516 ms   •   hold time in seconds",16,gray)
left=lambda x:82+97*x
right=lambda t:632+107*t
ya=lambda x:375-250*x
yb=lambda x:375-312.5*x
for x in range(5):
    for f in left,right:
        label(f(x),401,str(x),15,gray,'middle')
    a=x/4
    for f,y,m in [(left,ya,a),(right,yb,x*.2)]:
        line(f(0),y(m),f(4.1),y(m))
        label(f(0)-(28 if f is left else 9),y(m)+5,'%g'%m,14,gray,'end')
label(40,101,'Probability',15,gray)
label(583,101,'Contrast',15,gray)
for i,p in enumerate((1,4,6,4,1)):
    for j,h,c in [(0,p/16,teal),(1,.5 if i in (1,3) else 0,red)]:
        line(left(i)+26*j-13,ya(0),left(i)+26*j-13,ya(h),c,22)
label(274,428,'Energy in recoil gaps',16,ink,'middle')
label(196,148,'Both have mean 2 and variance 1',15,gray)
label(150,178,'Readable fraction of ideal timing information',15,ink)
label(130,208,'Binomial   80%',17,teal,b=700)
label(309,208,'Split pair   0%',17,red,b=700)
H=majorants(65536)
for i,c in enumerate([red,ink,teal]):
    curve([(right(k/100),yb(caps(k/100,H)[i])) for k in range(22,411)],c)
for T,t,v,e in inputs()[0]:
    if T!=.516 or t>4100:continue
    x=right(t/1000)
    line(x,yb(v-e),x,yb(v+e),'#000',2)
    dot(x,yb(v),'#000',4)
for i,(name,c) in enumerate([('Private',red),('Coherent joint',ink),('Classical joint',teal)]):
    x=610+152*i
    line(x,426,x+22,426,c,3)
    label(x+30,431,name,14,c)
label(39,460,'Gap matching matters even at equal energy spread.',15,gray)
label(585,460,'Early holds shown. All 44 contrasts enter the tests.',15,gray)
with open('test.svg','w') as f:f.write(''.join(z)+'</svg>\n')
