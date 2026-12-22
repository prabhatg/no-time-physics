"""Giacometti et al. arXiv 2604.03033 Eqs 33,34,48-53. m=0 means sharp.
Only gravitational fixed points with G positive, Lambda/k^2 negative are sought.
"""
from flint import arb,arb_series,ctx
from z3 import Reals,Solver,Or,unsat
ctx.prec=196
ctx.cap=2
pi=arb.pi()

def coefficients(L,m,a,ns):
    nd=arb(45)/2
    nv=12
    p=arb(m)/(m-1) if m else arb(1)
    q=p*m/(m-2) if m else arb(1)
    def R(x,n=1):
        return (1-x*(arb(1)/m))**(n-m) if m else x.exp()
    def h(k,n=1):
        return R((arb(4*k)/(3-a))*L,n)
    def u(k,n=1):
        return R(2*k*L,n)
    B=p/(12*pi)*(2*h(1)+arb(2*(7*a-9))/(a-3)*h(a)-6*(3*a-2)*u(a)-50*u(1)+arb(4*(27-7*a))/(a-3))
    C=q/(4*pi)*(2*h(1,2)+6*u(a,2)+10*u(1,2)+2*h(a,2)-16)
    return (B+(2*nd+ns-4*nv)/(6*pi),C+(ns-4*nd+2*nv)/(4*pi),
            3*p*(1+a)/(2*pi),-2*p/pi*(3*u(1)+2*a*u(a)))

def solve(m,a,ns):
    def factors(L):return coefficients(L,m,a,ns)
    def eq(L):
        B,C,_,_=factors(L)
        return 2*B*L+C
    def unique(lo,hi,depth=0):
        assert depth<25
        t=(lo+hi)/2
        z=arb(t,(hi-lo)/2)
        y=eq(z)
        if not y.contains(0):
            return
        if eq(arb_series([z,1]))[1]<0:
            return
        unique(lo,t,depth+1)
        unique(t,hi,depth+1)
    lo,hi=arb(-32),arb(0)
    unique(lo,hi)
    assert eq(lo)>0 and eq(hi)<0
    for _ in range(130):
        t=(lo+hi)/2
        y=eq(t)
        assert not y.contains(0)
        if y>0:lo=t
        else:hi=t
    L=arb((lo+hi)/2,(hi-lo)/2)
    B,C,cg,cy=factors(L)
    G=-2/B
    fg,fy=G*cg,G*cy
    assert G>0 and L<0 and fg>0 and fy<0
    assert (2*G+B*G**2).contains(0) and (-2*L+B*G*L+C*G).contains(0)
    db,dc,_,_=factors(arb_series([L,1]))
    j11=2+2*B*G
    j12=db[1]*G**2
    j21=B*L+C
    j22=-2+G*(db[1]*L+B+dc[1])
    tr=j11+j22
    disc=tr**2-4*(j11*j22-j12*j21)
    assert disc>0
    theta=[(-tr+sign*disc.sqrt())/2 for sign in (-1,1)]
    assert theta[0]>0
    X=16*pi**2*fg*6/41
    b=(16*pi**2*fy-X/12)/6
    t=b+X/3
    assert b<0 and (3*(t-b)-X).contains(0)
    vals=[G,L,fg,fy,*theta,X.sqrt(),t,b,3*(t-b)/X]
    assert all(val.rad()<1e-27 for val in vals)
    return vals

def printrow(key,vals):
    print(key,*('%.9g'%float(v) for v in vals))

if __name__=='__main__':
    # Both Yukawas nonzero would require these two divided equations.
    X,t,b,Y=Reals('X t b Y')
    s=Solver()
    s.add(X>0,t>=0,b>=0,Y<=0,54*t+18*b-17*X==12*Y,18*t+54*b-5*X==12*Y)
    assert s.check()==unsat
    print('joint branch under tadpole sign',s.check())
    for label,cond in [
        ('top only + free bottom',[X>0,Y<0,t>0,54*t==12*Y+17*X,18*t-5*X-12*Y<=0]),
        ('bottom only + top irrelevant',[X>0,Y<0,b>0,54*b==12*Y+5*X,18*b-17*X-12*Y>=0])]:
        s=Solver()
        s.add(*cond)
        assert s.check()==unsat
        print(label,s.check())
    # Analytic tail bounds. 12 pi B <= -16p+2n and 12 pi C >= -48q-3d.
    p,q,n,d,B,C,L=Reals('p q n d B C L')
    s=Solver()
    s.add(L<=-32,p>=1,q<=4.5,n<=2,d<=62,B<=-16*p+2*n,C>=-48*q-3*d,
          Or(B>=0,2*B*L+C<=0))
    assert s.check()==unsat
    print('tail root under envelopes',s.check())
    print('ns m(0=sharp) alpha G* L* fg fy theta1 theta2 gYformal t2formal b2formal ratio')
    for ns in (4,5):
        vals=[]
        for m in (3,0):
            for a in (0,1):
                vals.append(solve(m,a,ns))
                printrow(f'{ns} {m} {a}',vals[-1])
        printrow('max-min',[max(c)-min(c) for c in list(zip(*vals))[:9]])
    print('off shell G=1 L=-4: m alpha fg fy')
    for m in (3,0):
        for a in (0,1):
            printrow(f'{m} {a}',coefficients(arb(-4),m,a,4)[2:])
