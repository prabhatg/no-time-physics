"""LAW-0248. Inputs are fixed decimals in eV. Bounds conditional on the specified EFT."""
from flint import arb as A, ctx
from z3 import Reals, Q, SolverFor, sat, unsat


def logic():
    def test(name, conditions, expect=unsat):
        s=SolverFor("QF_NRA")
        s.set(timeout=5000)
        s.add(*conditions)
        result=s.check()
        print(name, result)
        assert result==expect
        if result==sat:
            print(sorted(str(d)+"="+str(s.model()[d]) for d in s.model()))
    a,b,c,X,Y=Reals("a b c X Y")
    test("boundedPortal",[a>0,a*b>=c*c,a*X*X+b*Y*Y<2*c*X*Y])
    test("runawayControl",[a==1,b==1,c==2,X==1,Y==1,a*X*X+b*Y*Y<2*c*X*Y],sat)
    U,I,F,x=Reals("bare2 Ri Rf xi")
    test("fallingR",[U>=0,I>=F,F>=0,U+x*I>=0,U+x*F<0])
    P,D,w=Reals("P D v2")
    test("tensorSign",[P>0,D>0,I*P==D*w,x*I>=D,P>x*w])
    test("sexticControl",[P==1,D==2,w==1,I==4,x==Q(3,4),x*I>D,P>x*w],sat)
    test("decayMaximum",[x>=0,x<=1,3125*x*x*(1-x)**3>108])
    test("thresholdClosed",[D>0,w>0,x>=0,2*x*w>=D,4*x*w<2*D])


def transfer(q,p,target):
    # d²χ/dn² + 3 dχ/dn = K(n)χ. Stepwise lower and upper K.
    # Normalize χ(0)=1. Stop at the first grid point above target.
    dt=A(1)/512
    damp=(-3*dt/2).exp()
    def first(side):
        u,v=A(1),A(0)
        for i in range(108*512):
            K=q*q*((2*p*dt*(i+side)).exp()-1)
            w=(K+A(9)/4).sqrt()
            c=(w*dt).cosh()
            s=(w*dt).sinh()/w
            u,v=damp*((c+3*s/2)*u+s*v),damp*(K*s*u+(c-3*s/2)*v)
            if u>target:
                return i+1
            assert u<target
        raise RuntimeError("no crossing by 108")
    l,r=first(1)-1,first(0)
    assert 0 < r-l <= 3
    return f"({l}/512,{r}/512)"


def checks(bits):
    ctx.prec=bits
    h,M,sc,p,cut=A(".000543"),A("2.435e27"),A(144),A(".0175"),A("1e12")
    pi=A.pi()
    eta=p*(3+p)
    k=eta.sqrt()
    F=3*M*M*h*h
    lines=[]
    def save(label,*values):
        for value in values:
            if isinstance(value,A):
                assert value.rel_accuracy_bits()>=75
        lines.append(" ".join([label]+[v.str(9,radius=False) if isinstance(v,A) else str(v) for v in values]))
    nmin=((A(3).sqrt()*M)/(sc*k)).log()/k
    loss=(k*sc*(k*27).exp()/M)**2/6
    assert nmin>250 and loss<A("1e-44")
    save("lower_Ht_half,upper_fraction_27",nmin,loss)
    nJ=nmin*A(".4975").sqrt()-(A("1.25")/A("1.04")).log()/2
    assert nJ>184
    save("N_J_floor",nJ)
    save("q g b_min cutoff_shift/clock CW_shift/clock force_threshold_eV linear_Ht_interval")
    for q in (1,10,100,1000):
        g=q*h/sc
        b=g**4*sc**2/(eta*h**2)
        cutoff=(g*cut/(4*pi*k*h))**2
        cw=(g*q/(4*pi*k))**2
        assert cutoff>A("5e18")
        br=k*h/g
        save("hybrid",q,g,b,cutoff,cw,br,transfer(q,p,br*2*pi/h))
    bmin=(h/sc)**4*sc**2/(eta*h**2)
    detmax=(4*pi/bmin)*(eta*h**2*sc**2)/(2*F)
    save("perturbative_det_excess_max",detmax)
    assert detmax<A("1e-40")
    # Curvature rival. Naturalness diagnostics at d = H, sole quartic depth.
    b=h*h/(12*M*M)
    xi=A(1)/12
    deltaXi=6*b*(xi-A(1)/6)/(16*pi*pi)*(cut/h).log()
    save("quartic_b,scalar_shift/H2,deltaXi,deltaM_R2/H2",b,3*b*(cut/(4*pi*h))**2,deltaXi,12*deltaXi)
    xmax=A(2)/5
    coeff=A(2).sqrt()*(h/M)**2/(192*pi)*xmax*(1-xmax)*(1-xmax).sqrt()
    assert coeff*1000**5<A("1e-48")
    save("max_Gamma/H_Q1_Q1000",coeff,coeff*1000**5)
    for rate in (A(".3"),A(4)):
        q=(rate/coeff)**(A(1)/5)
        y=(8*pi*rate/A(2).sqrt()).sqrt()
        yheavy=(8*pi*rate*h/A("2.5e11")).sqrt()
        assert q>A("1e12")
        save("rate,Qmin,dmin_GeV,y_massless_at_Q1,fermion_shift_abs/H2,y_250GeV",
             rate,q,q*h/10**9,y,(y*cut/(2*pi*h))**2,yheavy)
    # Exploratory cross-check of the companion hilltop protocol.
    H=A("1.5e12")**2/(A(3).sqrt()*M)
    dc=A(3).sqrt()*H
    y=2
    ratio=y*y*A(6).sqrt()/(8*pi)
    qmax=coeff*(H/h)**2*A(3).sqrt()**5
    save("companion_H,rate,Qsqrt3_max_direct,Gamma_ratio,mass_ratio,fermion_shift/H2",H,ratio,qmax,ratio/qmax,
         2*y*2*M/(A(2).sqrt()*dc),(y*cut/(2*pi*H))**2)
    return lines


if __name__=="__main__":
    logic()
    results=checks(128)
    assert results==checks(192)
    print(*results,sep="\n")
