"""Original two-species scalar cut. Canonical channels 00,01,10,11."""
from flint import arb,ctx
from scipy.integrate import quad
from math import sqrt,log,pi

a=arb
pairs=[(i,j) for i in range(2) for j in range(2)]
def model(mirror):
    q=(-a(1)).exp()/2
    p=a(781)/840-a.pi()/30
    v=2*q*p/45
    k=2/(1+v)-a(1)/4 if mirror else a(1)/4
    tr=(1+v)*(1+k*k)-2*k+1
    z=[(tr+sign*(tr*tr-4*v).sqrt())/2 for sign in (-1,1)]
    l,h=z
    assert 0<l<1<h
    u=[((1-(1+k*k)*l)/(h-l)).sqrt(),(((1+k*k)*h-1)/(h-l)).sqrt()]
    w=[u[i]*(1+v-z[i])/(1-k*z[i]) for i in range(2)]
    def T(i,j):return u[i]*u[j]+w[i]*w[j]
    for i,j in pairs:
        assert ((u[i]-k*w[i])*(u[j]-k*w[j])+w[i]*w[j]-int(i==j)).contains(0)
    c=q*p*(-a(1)/135-a(2)/2025)
    g=-2*q*29/(21*45)
    G=[g*u[i]*u[j] for i,j in pairs]
    V=[[(T(i,j)*T(n,m)+T(i,m)*T(n,j))/5+4*c*u[i]*u[j]*u[m]*u[n]
        for m,n in pairs] for i,j in pairs]
    return k,z,G,V

def bubble(z,i,j,s):
    # D(x)=x*right+(1-x)*left-s*x*(1-x)
    left,right=z[i],z[j]
    zero=left.log() if i==j else (right*right.log()-left*left.log())/(right-left)-1
    delta=(s-left-right)**2-4*left*right
    r=(s+left-right)/(2*s)
    if delta>0:
        y=delta.sqrt()/(2*s)
        assert 0<r-y<r+y<1
        def L(x):return (1-x)*(1-x).log()+x*x.log()-1
        return zero-s.log()-L(r-y)-L(r+y),a.pi()*2*y
    assert delta<0
    y=(-delta).sqrt()/(2*s)
    def H(x):return x*(x*x+y*y).log()-2*x+2*y*(x/y).atan()
    return zero-s.log()-H(1-r)+H(-r),a(0)

def disperse(m,n,s):
    # Once-subtracted dispersion with x=threshold/t=1-y^2.
    r=(m+n)**2/s
    h=((m-n)/(m+n))**2
    def q(y):return sqrt(1-h+h*y*y)
    add=0.
    cuts=[]
    if r<1:
        b=sqrt(1-r)
        def smooth(y):return 2*(q(y)+b*b*h/(q(y)+q(b)))
        add=b*q(b)*log((1-b)/(1+b))
    else:
        cuts=[d for d in [sqrt(r-1),10*sqrt(r-1)] if d<1]
        def smooth(y):return 2*y*y*q(y)/(r-1+y*y)
    re=quad(smooth,0,1,points=cuts,epsabs=1e-12,epsrel=1e-12,limit=200)[0]+add
    # independent on-shell 2-body phase space times 8*pi^2
    mom=sqrt(max(0.,(s-(m+n)**2)*(s-(m-n)**2)))/(2*sqrt(s)) if r<1 else 0.
    return re,2*pi*mom/sqrt(s)

def calculate(mirror):
    k,z,G,V=model(mirror)
    contact=max(sum(abs(t) for t in row) for row in V)/(16*a.pi())
    result=[k,*z,contact]
    q=a(4)
    B=[bubble(z,i,j,q) for i,j in pairs]
    assert all(B[i][1]>0 for i in [0,1,2]) and B[3][1]==0
    for j in (0,1,3):result.extend(B[j])
    for da in range(3):
        P=[v*(1+(a(da)/2 if r in [1,2] else 0)) for r,v in enumerate(G)]
        def corr(j,t):
            return -sum(V[j][r]*P[r]*B[r][t] for r in range(4))/(16*a.pi()**2)
        re=[corr(j,0) for j in range(4)]
        im=[corr(j,1) for j in range(4)]
        assert all((v[1]-v[2]).contains(0) for v in (re,im))
        p=[B[j][1]/a.pi() for j in range(2)] # s=4 gives p=beta
        for j in range(2):
            optical=-sum(V[j][r]*P[r]*p[min(r,1)] for r in range(3))/(16*a.pi())
            assert (optical-im[j]).contains(0)
        def br(f):return 2*p[1]*f[1]/(p[0]*f[0]+2*p[1]*f[1])
        base=br([t*t for t in P])
        strict=base+2*base*(1-base)*(re[1]/P[1]-re[0]/P[0])
        sq=br([(P[j]+re[j])**2+im[j]**2 for j in range(2)])
        for j in range(2):result.extend([P[j],re[j],im[j]])
        relative=max((re[j]**2+im[j]**2).sqrt()/abs(P[j]) for j in range(2))
        result.extend([base,strict,sq,relative])
    return result

def show(name,values):
    print(name,*("%.12g"%float(v) for v in values))
for mirror in (False,True):
    ctx.prec=160
    old=calculate(mirror)
    ctx.prec=240
    cur=calculate(mirror)
    for n,v in zip(old,cur,strict=True):
        assert n.overlaps(v) and n.rad()<1e-25 and v.rad()<1e-25
    show("k,l,h,contact_row_bound",cur[:4])
    show("B_LL,LH,HH real,imag",cur[4:10])
    z=model(mirror)[1]
    for i,j in [(0,0),(0,1),(1,1)]:
        th=(z[i].sqrt()+z[j].sqrt())**2
        for d in (-1,0,1):
            s=th*(1+a(d)/100000000) if d else a(4)
            val=bubble(z,i,j,s)
            ref=disperse(sqrt(float(z[i])),sqrt(float(z[j])),float(s))
            assert all(abs(float(u)-t)<1e-8 for u,t in zip(val,ref))
            if d:assert (val[1]>0)==(d>0)
    print("PV and cut checks 9 passed, 160/240 bit overlap, radius <1e-25")
    for n in range(3):
        row=cur[10+n*10:20+n*10]
        show("a,LL(P,dRe,dIm),LH(P,dRe,dIm)",[n/2,*row[:6]])
        show("tree,strict,squared,maxRelative",row[6:])
        print("warnings amplitude>0.1,contact>0.5",row[-1]>.1,cur[3]>.5)
    assert abs(cur[17]-([.447358,.867300][int(mirror)]))<.05
    assert cur[17]<cur[27]<cur[37]
