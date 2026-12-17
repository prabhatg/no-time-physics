from flint import arb as A,ctx
import sympy as s
ctx.prec=145
G=A('1555848.307'); M=A('2.435e18');f=(A('.938272')*M).sqrt()
m=A(32).sqrt()*G**2/f;H=G**2/(A(3).sqrt()*M);pi=A.pi()
species=[(2,1100),(12,30000),(9,100000)]
def out(label,*row):print(label,*[A(t).str(8) for t in row])
def polys():
    u,w=s.symbols('u w')
    B=(2*u**4-u**8-w)/16
    pp={}
    for j in [1,2]:
        z=u**j
        for i in range(1,7):
            z=s.expand(s.diff(z,u)) if i%2 else s.expand(B*s.diff(z,u)+z*s.diff(B,u)/2)
            if i==1:continue
            p=s.Poly(z,u,w)
            r=p.terms()[0][0][0]%4
            assert all(du%4==r for (du,dw),c in p.terms())
            t,l=s.symbols('t l')
            q=sum(c*(1+t*l)**(du//4)*(1-t*t)**dw for (du,dw),c in p.terms())
            if not i%2:q=s.cancel(q/t)
            pp[j,i]=(r,[(dt,dl,A(int(c.p))/int(c.q)) for (dt,dl),c in s.Poly(q,t,l).terms()])
    return pp
def caps():
    pp=polys()
    peak={k:A(0) for k in pp}
    peak[1,1]=A(1)/4
    peak[2,1]=A(2).root(4)/2
    for i in range(64):
        t=A(2*i+1,1)/128
        tp=[t**j for j in range(11)]
        for j in range(128):
            l=A(2*j-127,1)/128
            x=1+t*l
            um=x.upper().root(4)
            vm=(1-l*l).upper().sqrt()/4
            lp=[l**j for j in range(11)]
            for key,(r,coefficients) in pp.items():
                z=sum(tp[a]*lp[b]*c for a,b,c in coefficients)
                cap=(abs(z).upper()*um**r*(vm if key[1]%2 else 1)).upper()
                peak[key]=peak[key].max(cap)
    return peak
def mult(k,p):
    t=A(k)/(k+p)
    return (t**k*(1-t)**p).sqrt()
def core():
    P=caps()
    for j in [1,2]:out('deriv'+str(j),*[P[j,i] for i in range(1,7)])
    tot=A(0); ferm=A(0)
    V={i:P[2,i].max(2*P[1,i]) for i in range(1,7)}
    for d,m0 in species:
        U=A(m0)
        a=2*U/m
        pf=d*U**2*m**3/(4*pi*G**4*H)
        ps=d*U**4*m/(4*pi*G**4*H)
        ftrial=[pf*P[1,1]*P[1,2]/2]+[pf*P[1,i]**2*mult(2*i-3,3)/(2*a**(2*i-3)) for i in range(2,7)]
        strial=[ps*V[i]**2*mult(2*i-1,1)/(2*a**(2*i-1)) for i in range(1,7)]
        out('F',m0,*ftrial)
        out('S',m0,*strial)
        ferm+=min(ftrial)
        tot+=min(ftrial)+min(strial)
    cost=(sum(A(2).root(4)**j for j in range(4))/4)**2
    width=cost*tot
    out('gamma_F gamma_total profile_cost gamma_F_profile gamma_total_profile',ferm,tot,cost,cost*ferm,width)
    assert width<A('.006310')
    for B in [3,5,8,10]:
        stay=(-width*(B**2-1)/2).exp()
        S=1+(B-1)*stay
        out('a survival S delay max_lump_fraction',B,stay,S,S.log()/4,((4*A('.1874414')).exp()-1)/(S-1))
    def integral(t):
        v=(t/2).sqrt()
        return (pi/(2*t)).sqrt()*(t/2).exp()*((v*100).erf()-v.erf())
    s=integral(width)
    out('S delay fraction bound at 100',1+s,(1+s).log()/4,((4*A('.1874414')).exp()-1)/s)
def constraints():
    out('m H',m,H)
    for e in [A('.5'),A('.99'),A('.9999')]:
        # period T=2 pi 2F1(3/8,7/8;1;e)
        T=(2*pi*e.hypgeom_2f1(A(3)/8,A(7)/8,1))
        w=2*pi/T
        out('e omega/m inner',e,w,(1-e.sqrt()).root(4))
        for d,M0 in species:
            U=A(M0)
            a=2*U/m
            j=a/w
            k=int(float(j))+1
            assert j<k and j>k-1
            out('M harmonics vg_out',M0,k,(1-(j/k)**2).sqrt())
        if e<A('.999'):
            U=A(1100)
            p=((w*m/2)**2-U**2).sqrt()
            v=p/(w*m/2)
            growth=A('.003358') if e<A('.9') else A('.011995')
            for r in [5,10]:
                flux=3*8*p**4*m/(32*pi**2*r*e*G**4*H)
                out('r Pauli_H w_L muR/v tau_m_for_gain10',r,flux,v**2/3,growth*r/v,10/growth)
    for d,M0 in species:
        U=A(M0)
        ad=m*A(2).sqrt()/(4*U)
        out('M scalar_adiabatic fermion_spinor_rotation',M0,ad,ad/(3*A(3).sqrt()))
    for e in [A('1.01'),A(2)]:
        total=A(0)
        for d,M0 in species:
            U=A(M0)
            K=(U*m*(e-1).sqrt()/4).sqrt()
            frac=4*d*K**3*(U+2*K/pi)/(8*pi**3*e*G**4)
            out('cross e M K frac',e,U,K,frac)
            total+=frac
        out('sum frac upper',total)
if __name__=='__main__':core();constraints()
