"""Arb evaluation of bounds in noise.md. Profiles U and R are unit and ramp."""
from flint import arb as A, ctx
from math import comb
ctx.prec=512
pi=A.pi()
alpha=pi/24
j=1/(2*pi*A(6).sqrt())
ell=A('1.616255e-35')/3
kap=A(3)/8
H=18*pi*A(6).sqrt()/4/kap**A('2.5') # angular integration constant
assert H < 410
def fmt(*nums):
    return ' '.join(x.str(10) for x in nums)
for name,b in [('J',[1]),('D',[2,-2]),('S',[3,-4]),('Q',[3,-7,4])]:
    B=A(max(2**i*abs(x) for i,x in enumerate(b)))
    E=A(max(2**i*abs(y-x) for i,(x,y) in enumerate(zip(b,b[1:]+[0]))))
    d=E/B
    v=[A(comb(2*i,i))/4**i for i in range(len(b))]
    assert sum(t*x for t,x in zip(v,b))==1
    U=sum(t*abs(x) for t,x in zip(v,b))
    Q=sum(t*x*x for t,x in zip(v,b))
    A1=A(sum(map(abs,b)))
    A2=A(sum(x*x for x in b))
    C=9*B*U
    print('list B E U Q',name,fmt(B,E,U,Q))
    for a,L in [('1e-3','1'),('1e-6','1'),('1e-9','1'),('1e-15','1e-15')]:
        L=A(L);a=A(a)
        p=(a/L)**2/4
        M=pi*A(6).sqrt()/8*a**3/(L*ell**2)*(1+a/(2*L))
        err=(2/L+4/a)*ell**2/(2*alpha*A(6).sqrt()*L)
        R=a/(L+a)
        cp=3*R**2-2*R**3
        pairs=M*(4*A(2).sqrt()*B**2*cp+12*E**2*a/L/kap**A('2.5'))
        T=(L+5*a/4)/2
        D=(a*(L+a)).sqrt()/2
        for lab in ['U','R']:
            gain=A(1 if lab=='U' else 2)
            M1=M if lab=='U' else M*(L+2*a/3)/(L+a/2)
            M2=M if lab=='U' else M*4*(L/3+a/4)/(L+a/2)
            norm=M1*j*ell**2
            lo=M2*(Q-err*A2)-gain**2*pairs
            hi=M2*(Q+err*A2)+gain**2*pairs
            low=(lo.sqrt()/M1/(1+A1*err)) if lo>0 else A(0)
            high=hi.sqrt()/M1/(1-A1*err)
            assert high<A('.001')
            print('L a source lead-mean relSD-lower upper mL=0',fmt(L,a),lab,fmt(norm,low,high))
            for ml in [A('.1'),A(1)]:
                m=ml/L
                r=m*m*U*D**2/8
                assert r<1
                mass=m*m*(D**2/4+C*ell*D/2+D**2/4*(r+m*m*C*ell*U*D/2)/(1-r))
                floor=1-A1*err-mass
                x=(2*B).sqrt()*m*T
                sh=j.sqrt()*(1+2*d/A(1).exp().sqrt())*(B*j.sqrt()*m*m*ell*T).exp()*x.cosh()
                dis=2*j*H.sqrt()*d*(1+(2*m*T*(B/kap.sqrt()).sqrt()).cosh())/2
                noise=gain*ell*T*B*(sh+dis)
                assert floor>0
                rel=noise/(norm*floor)
                print(' mL floor/lead absoluteSD-upper relSD-upper P(.001)-upper',fmt(ml,floor,noise,rel,rel**2*10**6),'pass' if rel<A('.001') else 'open')

# Supplemental universal statement for the retuned sharp-line designs.
# The separate light-cone normalization is imposed exactly.
b=[5,-25,36,-16]
eps=A('.001');kap=A('.18');F=A(10)/3
H=18*pi*A(6).sqrt()/4/kap**A('2.5')
B=A(57);E=A(82);U=A(37)
C=9*U*B;d=E/B
v=[A(comb(2*i,i))/4**i for i in range(len(b))]
assert sum(t*x for t,x in zip(v,b))==1
assert sum(t*(abs(x)+eps) for t,x in zip(v,b))<U
assert all((abs(x)+eps)<B*A('.8')**i for i,x in enumerate(b))
assert all((abs(y-x)+2*eps)<E*A('.8')**i for i,(x,y) in enumerate(zip(b,b[1:]+[0])))
A1=sum(abs(x)+eps for x in b)
print('sharp list ±.001, normalized, bound uniform 0 <= bare mL <= 1')
for a,L in [('1e-3','1'),('1e-6','1'),('1e-9','1'),('1e-15','1e-15')]:
    L=A(L);a=A(a)
    err=(2/L+4/a)*ell**2/(2*alpha*A(6).sqrt()*L)
    D=(a*(L+a)).sqrt()/2
    T0=(L+5*a/4)/2
    T1=((L+a)*(a/4+(L+a)*a**2/(4*L**2))).sqrt()
    T=T0 if T0<T1 else T1
    for lab in ['U','R']:
        gain=A(1 if lab=='U' else 2)
        norm=a**3/(16*L)*(1+a/(2*L) if lab=='U' else 1+2*a/(3*L))
        print('L a source T',fmt(L,a),lab,fmt(T))
        for ml in [A(0),A('.1'),A(1)]:
            m=ml/L
            odd=m*m*U*(D**2/8+C*ell*D/2)
            even=m**4*(D**2+2*C*ell*D)**2/16
            assert even<1
            floor=1-A1*err-m*m*(D**2/4+C*ell*D/2+D**2/4*(odd+even)/(1-even))
            assert floor>0
            sh=(F*j/2).sqrt()*(1+d/(kap*A(1).exp()).sqrt())*(m*m*B*(F*j/2).sqrt()*ell*T).exp()*((F*B).sqrt()*m*T).cosh()
            dis=2*j*H.sqrt()*d*(1+(2*m*T*(B/kap.sqrt()).sqrt()).cosh())/2
            rel=gain*ell*T*B*(sh+dis)/(norm*floor)
            print(' mL floor/lead relSD-upper P(.001)-upper',fmt(ml,floor,rel,rel**2*10**6),'pass' if rel<A('.001') else 'open')
assert sum(abs(x)+eps for x in b)<83 and (U*83/(2*alpha*A(6).sqrt())).sqrt()<3*B
