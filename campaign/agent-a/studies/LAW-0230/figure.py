from math import pi,log10,sin,sqrt
from scipy.special import k1
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    import fit
s,t,a,b,g=map(float,[fit.s,fit.t,fit.a,fit.b,fit.g])
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 440" font-family="sans-serif" fill="#1c2c43"><rect width="840" height="440" fill="white"/>')
def txt(x,y,t,n=14,align="start",color="#1c2c43"):
    print(f'<text x="{x}" y="{y}" font-size="{n}" text-anchor="{align}" fill="{color}">{t}</text>')
def line(points,c="#d6dfe9",w=1):
    print('<polyline fill="none" stroke="'+c+'" stroke-width="'+str(w)+'" points="'+' '.join('%.2f,%.2f'%(x,y) for x,y in points)+'"/>')
txt(26,34,'Equal long-range charge, different local responses',24)
txt(26,60,'Two probes read the same metric or opposite outer metrics in one three-metric theory.')
colors=['#006964','#be491d']
for j,name in enumerate(['Same metric','Opposite metrics']):
    X=256+j*180
    line([(X,88),(X+30,88)],colors[j],3)
    txt(X+40,93,name,15)
def H(z,tau):
    w=sqrt(z+.25)
    return -z/g*3*pi**4*sin(w)*sin(w*(tau-1))/(w**2*(w*w-pi*pi)*(w*w-4*pi*pi))
def K(z,d):return d*sqrt(z)*k1(d*sqrt(z))
for side,name,lo,hi,ys in [(0,'Mixed pulse after the drive ends',-55,55,[-50,-25,0,25,50]),(1,'Inward light deflection / massless value',-4,3,[-4,-3,-2,-1,0,1,2,3])]:
    origin=60+side*416
    txt(origin,131,name,16)
    def pt(x,y):return origin+330*x,370-218*(y-lo)/(hi-lo)
    for y in ys:
        line([pt(0,y),pt(1,y)],'#8c9aaa' if y==0 else '#e1e6ed')
        txt(origin-8,pt(0,y)[1]+4,str(y) if not side else '10^'+str(y),12,'end')
    for i in range(4):
        txt(origin+110*i,393,str(2+2*i) if not side else ['.01','.1','1','10'][i],13,'middle')
    txt(origin+165,422,['Time in model units','Impact parameter in model units'][side],14,'middle')
    for c,sign in zip(colors,[1,-1]):
        data=[]
        for i in range(401):
            x=i/400
            tau=2+6*x;d=10**(-2+3*x)
            y=sign*a*H(s,tau)+b*H(t,tau) if not side else log10(1+sign*a*K(s,d)+b*K(t,d))
            assert lo<=y<=hi
            data.append(pt(x,y))
        line(data,c,2.6)
