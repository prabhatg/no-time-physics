"""Independent Householder projections on published aggregates. No author-code imports."""
import ast, csv, math as m
from collections import defaultdict
def read():
    with open('Xu2a.csv') as src:
        x=defaultdict(list)
        for t,y,s in list(csv.reader(src))[1:]:
            x[round(float(t)/1000)].append((float(t)/1000,float(y),float(s)))
    with open('Panda2.csv') as src:
        p=[ast.literal_eval(r[0].replace('{','(').replace('}',')')) for r in list(csv.reader(src))[1:]]
    return [('Xu',a,2*m.pi*12700) for a in x.values()]+[('Panda',a,38700) for a in p]
def ip(a,b):
    return m.fsum(x*y for x,y in zip(a,b))
def analyze(data,w,modes,W,ampl=None,J=2.589e9):
    t,y,s=zip(*sorted(data))
    c=(max(t)+min(t))/2
    h=(max(t)-min(t))/2
    u=[(a-c)/h for a in t]
    scale=[1/e if W else 1 for e in s]
    M=[[m.cos(i*m.acos(max(-1,min(1,v)))) for i in range(modes)]+
       [m.cos(w*h*v),m.sin(w*h*v),yi] for v,yi in zip(u,y)]
    M=[[k*x for x in row] for k,row in zip(scale,M)]
    for i in range(modes+2):
        vec=[r[i] for r in M[i:]]
        vec[0]+=m.copysign(m.hypot(*vec),vec[0])
        for j in range(i,modes+3):
            d=2*ip(vec,[r[j] for r in M[i:]])/ip(vec,vec)
            for r,z in zip(M[i:],vec):
                r[j]-=d*z
    A=m.hypot(M[modes][-1],M[modes+1][-1])
    B=m.hypot(*(r[-1] for r in M[modes+2:]))
    df=len(t)-modes-2
    bound=ampl
    if bound is None:
        n=modes
        # Maximize exp(-Dt)*(2JD)^(n/2) at D=n/(2 t_min).
        D=n/(2*min(t))
        bound=m.exp(-D*min(t))*(h*m.sqrt(2*J*D))**n/(2**(n-1)*m.factorial(n))
    eps=bound*m.hypot(*scale)
    q0=max(0,A-eps)/(B+eps)
    q=(A*A-eps*eps)/(A*B+eps*m.sqrt(A*A+B*B-eps*eps)) if A>eps else 0
    assert q>=q0-1e-10
    return ((1+q0*q0)**(-df/2),(1+q*q)**(-df/2),q/m.sqrt((252/.025)**(2/df)-1))
allscans=read()
assert len(allscans)==14
for i,(name,scan,w) in enumerate(allscans):
    if i not in (2,3,4,5,11,12,13): continue
    for W in [False,True]:
        pzero=analyze(scan,w,1,W,ampl=0)[0]
        p,sel=min((analyze(scan,w,j,W,J=2.589e9)[0],j) for j in range(2,11))
        orig,geo,ratio=analyze(scan,w,sel,W)
        print('%s %.2f %s p0 %.7g m%d corrected %.7g orth %.7g ratio %.5f'%(
             name,min(x[0] for x in scan),'W' if W else 'U',pzero,sel,min(1,p*252),min(1,geo*252),ratio))
        if i==2: assert abs(pzero/(1.8225e-23 if W else 1.9859e-19)-1)<1e-4
        if i==5: assert abs(pzero/(7.547e-6 if W else .0024185)-1)<1e-4
        if i==13: assert abs(pzero/(.10044 if W else .047131)-1)<1e-4
