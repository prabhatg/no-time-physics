from model import A, Z, pi, alpha, GeV, inputs, electron, pr, charge, current
M,g,R,C0,Wref,_,_=inputs()
def pieces(row):
    a,u,c,d=row
    y=(1-a/u).sqrt()
    h=((1+y)*(u/a).sqrt()).log()
    r=[y,h,(y*u/a+h)/2]
    r.append((y*(u/a)**2+3*r[-1])/4)
    def J(j):
        return 2*a**(j+1)*(c*(r[j+2]-r[j+1])+d*(r[j+2]-2*r[j+1]+r[j]))
    return 2*y**3*(c/3+d*y*y/5)/a, J(0), J(1)
l,m,n=(sum(z)/Z for z in zip(*(pieces(r) for r in R)))
C=1/m
W=n*C*C
assert W.overlaps(Wref) and C.overlaps(C0)
L=l-C
H=W-1
# D_P = 1/Q+R.  K_B(0)=1 fixes M_b=1/L
Mb=1/L
scale=H/(m*L)
sb=H/m
pr('electron in tower units, L, m_e^2 L, W',electron,L,L*electron**2,W)
pr('sqrt(Mb)/m_e, sqrt(Mb) GeV, BF saturation Maxwell',Mb.sqrt()/electron,Mb.sqrt()/GeV,1/W)
pr('slope-matched W and spinless ratio, W-matched slope ratio, scale on masses',1+L*m,pi*alpha*(1+L*m)/4,sb/L,scale.sqrt())
pr('W-match sqrt(Mb)/m_e, rescaled threshold as fraction of 2m_e',1/(sb.sqrt()*electron),scale.sqrt())
assert L>0 and H>0 and 99*L*m>101*H and scale<A('.01')
assert pi*alpha*(1+L*m)/4>1>pi*alpha*W/4
def Xrow(q,row):
    a,u,c,d=row
    y=(1-a/u).sqrt()
    h=((1+y)*(u/a).sqrt()).log()
    B=h-y
    C=B-y**3/3
    # z=(y/s)^2, s^2=1+a/q
    z=y*y*q/(q+a)
    if z<A('.02'):
        def small(r):
            return sum(z**j/(r+2*j) for j in range(1,30))+A(0).union(z**30/(1-z))
        b=y*small(1)
        e=y**3*small(3)
    else:
        s=(1+a/q).sqrt()
        # 1-z = a(q+u)/(u(q+a))
        b=s*((1+y/s)*(u*(q+a)/(a*(q+u))).sqrt()).log()-y
        e=s*s*b-y**3/3
    return 2*(c*(B-b)+d*(C-e))
def X(q):
    if q>10**20:
        return (m/q).union(m/q-n/q**2)
    return sum(Xrow(q,r) for r in R)/Z
for q in [electron**2,A('.25'),A(1),A(4)]:
    x=X(q)
    assert x.overlaps(current(q,R) if q>A('.01') else 1/charge(5,M,g,q,True))
    p=1/x-q*C
    pr('Q/me², QD_P, required K_B',q/electron**2,p,(p-1)/(q*L))
    assert p>1
    for name,v in [('slope',1+q*L*x),('W',1+q*sb*x),('both',1+q*L*X(q/scale))]:
        err=abs(v/p-1)
        assert err>A('.01') or err<A('.01')
        pr(name+' QD, frac error, pass',v,err,A(int(err<A('.01'))))
