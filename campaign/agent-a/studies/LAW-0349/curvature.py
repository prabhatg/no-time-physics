"""Mean-volume reader, coordinate evaluator and nested-shot-noise sensitivity."""
from cones import tips,pairs,tau,dist
import math
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
H0=.8
roots=[0,-.2]
def G(x,k):
    if abs(k*x)<.02:
        return 2*x*x*sum((k*x)**n/(n+2) for n in range(12))
    return 2*(-math.log1p(-k*x)-k*x)/k**2
def F(l,x,y,k):
    if l>=min(x,y):return G(min(x,y),k)
    return G(l,k)+2*l*l*(x-l)*(y-l)/((x*y-l*l)*(1-k*l))
def tip(t,o,H):
    return tau(t,o)**2/((1-H*o)*(1-H*t[0]))
def chord(i,j,H):
    return dist(i,j)**2/((1-H*tips[i,0])*(1-H*tips[j,0]))
def truth(o,H):
    k=H**2/4
    x=[tip(t,o,H)/(1+k*tip(t,o,H)) for t in tips]
    tab=[G(a,k) for a in x]
    for i,j in pairs:
        a,b=x[i],x[j]
        p=a+b+chord(i,j,H)*(1-k*a)*(1-k*b)
        l=2*a*b/(p+math.sqrt(p*p-4*a*b))
        tab.append(F(l,a,b,k))
    return np.array(tab)
def solve(f,b):
    return brentq(f,0,b,xtol=2e-15,rtol=1e-15)
def read(triple,H):
    A,B,C=triple
    k=H**2/4
    def inverse(A):
        if k==0:return math.sqrt(A)
        return solve(lambda z:G(z,k)-A,min(1.01*math.sqrt(A),.9999999/k))
    x,y=inverse(A),inverse(B)
    l=solve(lambda z:F(z,x,y,k)-C,min(x,y))
    return (x-l)*(y-l)/(l*(1-k*x)*(1-k*y)),x,y
def residual(H,data):
    return read(data[0],H)[0]-read(data[1],H)[0]
def clock(x,H):
    return 2/H*math.atanh(H*math.sqrt(x)/2) if H else math.sqrt(x)
def ruler(q,H):
    return 2/H*math.asin(H*math.sqrt(q)/2) if H else math.sqrt(q)
def direct(o,H,indices):
    # Intersect collinear spatial balls at fixed conformal time. Integrate
    # the disk perpendicular to their axis exactly between all switches.
    def section(t):
        balls=[(0,t-o)]+[(tips[i,1],tips[i,0]-t) for i in indices]
        a=max(u-r for u,r in balls);b=min(u+r for u,r in balls)
        if a>=b:return 0.
        cuts=[a,b]
        for i,(u,r) in enumerate(balls):
            for v,s in balls[:i]:
                cut=(s*s-r*r+u*u-v*v)/(2*(u-v))
                if a<cut<b:cuts.append(cut)
        cuts.sort()
        area=0.
        for m,n in zip(cuts,cuts[1:]):
            u,r=min(balls,key=lambda z:z[1]**2-((m+n)/2-z[0])**2)
            area+=(n-m)*r*r-((n-u)**3-(m-u)**3)/3
        return 24*area/(1-H*t)**4
    return quad(section,o,min(tips[i,0] for i in indices),epsabs=2e-13,epsrel=2e-13,limit=400)[0]
def main():
    V=np.stack([truth(o,H0) for o in roots])
    for o,v in zip(roots,V):
        print('O',o,'means',*('%.10f'%z for z in v))
        for I,j in [([0],0),([1],1),([0,1],3)]:
            n=direct(o,H0,I)
            print('independent',j,'%.10f'%n,'pass',abs(n/v[j]-1)<1e-8)
            assert abs(n/v[j]-1)<1e-8
    data=V[:,[0,1,3]]
    s=[(i/100,residual(i/100,data)) for i in range(141)]
    print("scan residuals q1-q2",*("%.7f"%v for h,v in s[::20]))
    sol=[h for h,v in s if abs(v)<1e-11]
    sol.extend(brentq(residual,a,b,args=(data,)) for (a,p),(b,q) in zip(s,s[1:]) if p*q<0 and min(abs(p),abs(q))>=1e-11)
    print("solutions",*("%.9f"%h for h in sol))
    assert len(sol)==1
    H=sol[0]
    print("H T thermalRatio %.9f %.9f %.9f"%(H,H/(2*math.pi),math.exp(-2*math.pi*.2/H)))
    for n,(i,j) in enumerate(pairs):
        for o,v in zip(roots,V):
            tr=v[[i,j,n+3]]
            q,x,y=read(tr,H)
            d=ruler(q,H)
            print(n,o,'chord2 distance clocks flatDistance','%.9f %.9f %.9f %.9f %.9f'%(q,d,clock(x,H),clock(y,H),math.sqrt(read(tr,0)[0])))
            assert abs(d/ruler(chord(i,j,H0),H0)-1)<1e-8
            for z,a in [(x,i),(y,j)]:
                proper=2/H0*math.asinh(H0*math.sqrt(tip(tips[a],o,H0))/2)
                assert abs(clock(z,H)/proper-1)<1e-8
    # Independent categories X only, Y only, common, and same for outer shell.
    B=np.array([[1,0,1],[0,1,1],[0,0,1]])
    M=np.block([[B,0*B],[B,B]])
    rates=np.linalg.solve(M,data.ravel())
    assert min(rates)>0
    def slope(e):
        dr=(residual(H+e,data)-residual(H-e,data))/(2*e)
        def gradient(m):
            a=m.reshape(2,3)*e
            return (residual(H,data+a)-residual(H,data-a))/(2*e)
        return dr,math.sqrt(sum(r*gradient(m)**2 for r,m in zip(rates,M.T)))/abs(dr)
    for e in [1e-5,1e-6,1e-7]:
        dr,sd=slope(e)
        print('step %.1e dr/dH %.8f sdH*sqrt(nu) %.5f'%(e,dr,sd))
    sd=slope(1e-6)[1]
    for nu in [24576,10**6,10**9]:
        print(nu,'local sdH %.7f relative %.7f'%(sd/math.sqrt(nu),sd/H/math.sqrt(nu)))
if __name__=='__main__':main()
