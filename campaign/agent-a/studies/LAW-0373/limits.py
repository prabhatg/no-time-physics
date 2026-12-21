"""Tagged-leg leading-pole audit. Standard library, no random sampling."""
from fractions import Fraction as F
from math import log, sqrt

def moment(lo, hi, coeff):
    return sum(F(c,k+1)*(hi**(k+1)-lo**(k+1)) for k,c in enumerate(coeff))

def detector():
    a,b,c = F(1,4),F(1,2),F(3,4)
    d,g=[0,4,8,4],[0,0,16]
    dl,gl = [moment(a,b,p) for p in [d,g]]
    dt,gt = [moment(a,c,p) for p in [d,g]]
    print("I_D I_g gap",dt,gt,dt-gt)
    print("lower-half p_D p_g gap",dl/dt,gl/gt,dl/dt-gl/gt)
    assert dt-gt==F(11,48)
    odds=dl*(gt-gl)/(gl*(dt-dl))
    root=float(odds)**0.25
    eps=(root-1)/(root+1)
    print("double odds",odds,"efficiency critical %.9g worst 1pct %.9g"%(eps, float(odds)*(.99/1.01)**4))
    assert eps>0.01
    for k in [F(1),dt/gt]:
        es=[]
        for i in range(250,751):
            x=F(i,1000)
            eta=k*2*x/(1+x)**2
            es.append(eta)
            assert 0<eta<=1 and eta*4*x*(1+x)**2==8*k*x*x
        print("efficiency rival k",k,"range %.8f %.8f"%(min(es),max(es)),
              "accepted D,g",k*gt/2,gt/2,"unread D,g",dt-k*gt/2,gt/2)
    return float(dt),float(gt)

def counts(dt,gt):
    M=1e6
    G=M**2/(1.22e19)**2
    alpha=1/137
    qed=alpha*log(2)/(2*3.141592653589793)*(2*log(3)-.75)
    print("charged QED per leg %.8e"%qed)
    print("1/h  p_D  p_g  delta  N_clean  leakage_equal_gap  N_2scale  N_2scale_clean")
    for n in [256,1024,4096]:
        C=1e-5*G*n/(256*3.141592653589793)
        A=C*(dt+gt)
        D=C*(dt-gt)
        N=25*A/(D*D)
        B=1e-12*qed
        N2=25*(A*1.25+2*B)/(.75*D)**2
        N20=25*(A*1.25)/(.75*D)**2
        print(n,*["%.8e"%v for v in (C*dt,C*gt,D,N,D/qed,N2,N20)])
        assert N>1e25 and B>D
    print("leakage of 1e-12 times QED %.8e"%B)

def xends(s,m):
    beta=sqrt((1-s)**2-4*m*m)/(1+s)
    return tuple((s+2*m*m+sign*s*beta)/(2*(s+m*m)) for sign in [-1,1])

def phase():
    print("1/h m/M x_min(h) x_min(2h) x_max(h) x_max(2h)")
    for n in (256,1024,4096):
        for m in (0,.01,.02):
            l,r=xends(1/n,m)
            j,k=xends(2/n,m)
            print(n,m,*["%.8f"%v for v in [l,j,r,k]])
            assert min(r,k)>.75
            if m==0:
                assert abs(l-1/(n+1))<1e-13
    print("GM^2/h sign pole multiplier within 1pct")
    for r in (.01,1,16):
        for sign in (-1,1):
            b=sign*r/16
            if 1<=b<=2:
                print(r,sign,"divergent fail")
                continue
            mult=2/((1-b)*(2-b))
            print(r,sign,"%.8g"%mult,abs(mult-1)<.01)

if __name__=='__main__':
    counts(*detector())
    phase()
