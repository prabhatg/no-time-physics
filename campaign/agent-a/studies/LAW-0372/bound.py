"""Synthetic electromagnetic clock transfer. Exact first derivatives and finite check."""
from fractions import Fraction as F
from decimal import Decimal as D, getcontext

getcontext().prec = 70

def dec(v):
    return D(v.numerator)/D(v.denominator)

def levels(N,cn,bn,shift=0,omit=False):
    """(unperturbed mass, derivative of rest mass, derivative of half R-I)."""
    m=F(1)
    w=N/(m+N)
    ce,be=2+shift,-3
    cg=shift
    cn+=shift
    rows=[]
    for n in (1,2):
        K=m*w*F(1,2*137**2*n**2)
        Ke,Kn=w*K,(1-w)*K
        mass=m+N-K
        energy=(m*(ce+be)+(ce-be)*Ke + N*(cn+bn)+(cn-bn)*Kn - 2*cg*K)
        press=(-3*m*be+(2*ce+3*be)*Ke - 3*N*bn+(2*cn+3*bn)*Kn)
        if not omit:
            press-=2*cg*K
        # Photon units. A common C rescales the integrated Hamiltonian.
        rows.append((mass,energy-cg*mass,energy+press/3-cg*mass))
    return rows

def phase(mass,r,h,v,extra):
    """First derivative of gamma times (E-vp) at fixed v."""
    g2=1/(1-v*v)
    return r-h+g2*(h+extra*v**4)

def finite(state,v,eps,extra):
    """At nonzero epsilon solve dE/dp=v for y=p/E0, E0^2=M^2+p^2."""
    M,R,H=map(dec,state)
    a,b=H/M,(R-H)/M
    d=dec(extra)/M
    y=v
    for _ in range(16):
        y=v/(1+eps*(a-b*(1-y*y)+d*(4*y*y-3*y**4)))
    assert abs(y*(1+eps*(a-b*(1-y*y)+d*(4*y*y-3*y**4)))-v)<D('1e-60')
    root=(1-y*y).sqrt()
    E=M/root*(1+eps*(a+b*(1-y*y)+d*y**4))
    p=M*y/root
    return (E-v*p)/(1-v*v).sqrt()

def check_finite(states,v,d):
    M0,R0,_=states[0]
    M1,R1,_=states[1]
    v=dec(v)
    step=D('1e-9')
    def eval_gap(t):
        gap=finite(states[1],v,t,d)-finite(states[0],v,t,0)
        rest=dec(M1-M0)+t*dec(R1-R0)
        return (gap/rest-1)*(1-v*v)/v**2
    return (eval_gap(step)-eval_gap(-step))/(2*step)

if __name__=='__main__':
    ce_fit=None
    print('N K_clock nuclear_eliminated electron_naive photon_stress_error')
    for N,cn,bn in [(F(1836),-1,5),(F(3670),4,-2)]:
        rows=levels(N,cn,bn)
        assert rows==levels(N,cn,bn,shift=7)
        assert [(m,h) for m,r,h in rows]==[(m,h) for m,r,h in levels(N,cn,0)]
        (M0,R0,H0),(M1,R1,H1)=rows
        gap=M1-M0
        w=N/(N+1)
        I0,I1=R0-2*H0,R1-2*H1
        K=(R1-R0-I1+I0)/(2*gap)
        assert K==-F(5,3)*(w*2+(1-w)*cn)
        unbound=(H0+F(4,3)*gap*K)/(M0+F(4,3)*gap)
        assert unbound==(1-w)*2+w*cn
        def eliminate(measured):
            return (-F(3,5)*w*K-(1-w)*measured)/(2*w-1)
        assert eliminate(unbound)==2 and eliminate(H0/M0)!=2
        if ce_fit is None:
            ce_fit=eliminate(unbound)
        else:
            predicted=-F(5,3)*((2*w-1)*ce_fit+(1-w)*unbound)/w
            assert predicted==K
            print('held_out_prediction',predicted)
        bad=levels(N,cn,bn,shift=7,omit=True)
        err=(bad[1][2]-bad[0][2])/gap-K
        assert err!=0
        print(N,K,eliminate(unbound),'%.14f'%float(eliminate(H0/M0)),err)
        print('speed extra coefficient excess finite_derivative_abs_error')
        for v in map(F,('0','.01','.3','.6')):
            for j in (0,1):
                d=gap*j
                delta=phase(*rows[1],v,d)-phase(*rows[0],v,0)
                if not v:
                    assert delta==R1-R0
                    continue
                inferred=(delta-R1+R0)/gap*(1-v*v)/v**2
                assert inferred==K+j*v*v
                if j and v>=F(3,10):
                    assert abs(inferred-K)>F(5,1000)
                check=check_finite(rows,v,d)
                diff=abs(check-dec(inferred))
                assert diff<D('1e-8')
                print(v,j,inferred,inferred-K,'%.3g'%float(diff))
    print('all composite checks passed')
