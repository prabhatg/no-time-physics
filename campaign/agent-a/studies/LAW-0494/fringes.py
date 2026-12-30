"""Least squares with offset and two quadratures. Input points are aggregated."""
from math import cos,sin,sqrt,pi,hypot,exp,fsum,log
import csv,json
def scans():
    xs={}
    for t,y,e in list(csv.reader(open('Xu2a.csv')))[1:]:
        ts=float(t)*.001
        xs.setdefault(round(ts),[]).append((ts,float(y),float(e)))
    ps=[]
    for row in list(csv.reader(open('Panda2.csv')))[1:]:
        arr=json.loads(row[0].replace('{','[').replace('}',']'))
        ps.append(sorted(tuple(x) for x in arr))
    return {'Xu':list(xs.values()),'Panda':ps}
def center(z,w):
    mean=fsum(a*b for a,b in zip(z,w))/sum(w)
    return [(a-mean)*sqrt(b) for a,b in zip(z,w)]
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def fit(data,freq,weighted=False,cap=0.):
    n=len(data); mid=(data[0][0]+data[-1][0])/2
    w=[1/e**2 if weighted else 1. for t,y,e in data]
    v=[(t-mid)*2*pi*freq for t,y,e in data]
    x=center([cos(q) for q in v],w); z=center([sin(q) for q in v],w)
    y=center([a[1] for a in data],w)
    a,b,d,l,m=dot(x,x),dot(x,z),dot(z,z),dot(x,y),dot(z,y)
    c=(l*d-b*m)/(a*d-b*b); s=(a*m-b*l)/(a*d-b*b)
    signal=sqrt(max(0,c*l+s*m))
    ss=sum((h-c*j-s*k)**2 for h,j,k in zip(y,x,z))
    # Subtract any bounded candidate signal. Worst numerator and denominator norms.
    u=cap*sqrt(sum(w))
    F=(n-3)/2*(max(0,signal-u)/(sqrt(ss)+u))**2
    prob=(1+2*F/(n-3))**(-(n-3)/2)
    # Largest amplitude floor: test C using norm with p=.025.
    vcrit=sqrt(.025**(-2/(n-3))-1)
    floor=max(0,(signal-vcrit*sqrt(ss))/((1+vcrit)*sqrt(sum(w))))
    return mid,hypot(c,s),ss,prob,floor
if __name__=='__main__':
    for key,series in scans().items():
        freq=12700 if key=='Xu' else 38700/(2*pi)
        for data in series:
            for w in [False,True]:
                t,A,ss,p,floor=fit(data,freq,w)
                print('%s %7.4f %2d %s amplitude %.5f residual %.6g p0 %.5g lower %.5g'%(key,t,len(data),'W' if w else 'U',A,ss,p,floor))
