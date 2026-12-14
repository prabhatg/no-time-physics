import json
from math import sqrt,log,expm1
C=log(2*4096/.01)
def upper(k,N):
    if k==0:return -expm1(-C/N)
    if k==N:return 1.
    p=lo=k/N
    hi=1.
    for _ in range(65):
        x=(lo+hi)/2
        if x==1:break
        if p*log(p/x)+(1-p)*log((1-p)/(1-x))>C/N:hi=x
        else:lo=x
    return hi

def estimate(h,test,hits):
    N=sum(h)
    a,b,c=[x/N for x in h]
    assert a>.1
    v=[2*k/N-1 for k in hits[-4:]]
    F=(b*complex(*v[:2])-c*complex(*v[2:]))/a
    bounds=[upper(k,N) for k in [test[0],*hits[:6]]]
    t,r,e,m,g,d,u=map(sqrt,bounds)
    widths=[t+sqrt(5)*r,t+e+sqrt(2)*m,t+e+sqrt(2)*g,t+d,sqrt(t+u)]
    noise=2*sqrt(C/(2*N))+(b+c)*sqrt(4*C/N)
    return dict(center=[F.real,F.imag],upper=bounds,radii=[(z+noise)/a for z in widths])

if __name__=='__main__':
    import lab
    rows=[]
    for n in (23,33):
        for i in range(6):
            for mode in lab.MODES:
                obs=lab.observe(i,mode,n)
                rows.append(dict(power=n,i=i,mode=mode,**obs,**estimate(obs['h'],obs['test'],obs['hits'])))
    print(json.dumps(rows,separators=(',',':')))
