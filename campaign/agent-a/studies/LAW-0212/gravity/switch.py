from model import *
from functools import lru_cache
old,g,R,*_=inputs()
M=A(1000)*GeV
a4=A(4)
B4=B*shear(5,old,g,a4)
def pieces(M):
    J=base(M,g)
    s=list(stressrows(5,M,g))
    for (a,b,c,d),(aa,bb,j,h) in zip(J,s):
        assert a.overlaps(aa) and b.overlaps(bb)
        yield a,b,c,d,j,h
def window(row,l,r):
    a,b,c,d,j,h=row
    assert a<l<r<b
    return [(a,r,c,d,j,h),(a,l,-c,-d,-j,-h)]
# All moments are integrals, wave reading stored unnormalized.
def signal(row,q):
    a,b,_,_,j,h=row
    y=(1-a/b).sqrt()
    L=y.atanh()
    k=(1+a/q).sqrt()
    f=2*L-2*k*(y/k).atanh()
    z=(1+a/q)*f-2*a/q*(L-y)
    return j*z+h*((1+a/q)*z-2*a/q*(L-y-y**3/3))
def record(row):
    a,b,c,d,j,h=row
    y=(1-a/b).sqrt()
    Y=y.atanh()-y
    m3=b*y**3-3*a*Y
    m5=b*y**5-5*a*(Y-y**3/3)
    T=j*m3+h*m5
    f1,f2=primitive(a,b)
    return (T,T-a4*signal(row,a4),j*f1+h*f2,at0(a,b,c,d),*weights(a,b,c,d),value(A(-1),(a,b,c,d)))
def sumrec(F):
    return tuple(map(sum,zip(*[record(item) for item in F])))
def add(*args):
    return [sum(z) for z in zip(*args)]
def mult(k,F):
    return [k*t for t in F]
ph=[P,P*(1-4*(A(5)/4).log()),P/2,A(0),A(0),A(0),A(0)]
new=list(pieces(M))
light=new[5:]
hole=[window(v,A('.0001'),A('.02')) for v in light]
a,b,*rest=light[-1]
assert b<A('.8')
shelf=[(a,A('1.1'),*rest),(a,A('.8'),*[-i for i in rest])]
base_g=add(ph,sumrec(new[:-1]))
base_e=record(new[-1])
lose_g=sumrec(sum(hole[:-1],[]))
lose_e=sumrec(hole[-1])
gain=sumrec(shelf)
heavy=record(new[1])
det=gain[0]*heavy[1]-gain[1]*heavy[0]
assert det>0
def apply(x,match):
    data=add(base_g,mult(-x,lose_g))
    more=add(base_e,mult(-x,lose_e))
    t=B-data[0]-more[0]
    u=B4-data[1]-more[1]
    y=(t*heavy[1]-u*heavy[0])/det if match else t/gain[0]
    z=(t*gain[1]-u*gain[0])/det if match else A(0)
    data=add(data,mult(-z,heavy))
    more=add(more,mult(y,gain))
    q=(Z-data[3])/more[3]
    V=add(data,more)
    V[3:]=add(data[3:],mult(q,more[3:]))
    assert V[0].overlaps(B) and V[3].overlaps(Z)
    if match: assert V[1].overlaps(B4)
    return y,z,q,V
def wave(Q,x,y,z):
    H=P*((1+Q)/Q).log()+sum(signal(v,Q) for v in new)
    H+=y*sum(signal(v,Q) for v in shelf)-z*signal(new[1],Q)
    H-=x*sum(signal(v,Q) for v in sum(hole,[]))
    return 1-Q*H/B
def result(x,match=False,log=False):
    y,z,q,V=apply(x,match)
    c=A('.0652038379215')*V[2].sqrt().sqrt()
    w=c*c
    gap=wave(4*w,x,y,z)-4*wave(w,x,y,z)+3-A('.05')
    if log:
        pr('x, shelf, heavy cut, squared charge, causal in MP, excess',x,y,z,q,c/MP,gap)
        pr('relative wave changes .25,1,4',*[wave(Q,x,y,z)/shear(5,old,g,Q)-1 for Q in [A('.25'),A(1),A(4)]])
        v=pi**2*V[5]/V[4]**2
        D=Z/V[6]-Z/V[4]
        pr('spinless, transverse, relative QD_P(1) change',v,(A('1.5')+2/pi**2)*v,D/(1/current(A(1),R)-Z/inputs()[5])-1)
    return gap
if __name__=='__main__':
    oldrecord=add(ph,sumrec(list(pieces(old))))
    assert oldrecord[0].overlaps(B) and oldrecord[1].overlaps(B4) and oldrecord[2].overlaps(lum(5,old,g)) and oldrecord[3].overlaps(Z)
    pr("control mass/GeV, g, X4, rho",old/GeV,g,B4/B,oldrecord[2])
    for match in (False,True):
        print('match Q4',match)
        for x in map(A,[0,'.01',1]):result(x,match,True)
        l=A('.01')
        h=A(1)
        if result(l,match)>0>result(h,match):
            for i in range(48):
                x=(l+h)/2
                v=result(x,match)
                if v.contains(0):
                    print("bisection stopped at inconclusive midpoint",i)
                    break
                if v>0:l=x
                else:
                    assert v<0
                    h=x
            print('root bracket')
            result(l.union(h),match,True)
            pr('endpoint signs',result(l,match),result(h,match))
