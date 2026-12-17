from flint import arb as A, ctx
from z3 import Reals, Solver, sat, unsat
def check(tag, *conds, target=unsat):
    s=Solver()
    s.set(timeout=5000)
    s.add(*conds)
    value=s.check()
    print(tag,value)
    assert value == target
    if target==sat:
        print(str(sorted((str(k),str(s.model()[k])) for k in s.model())))
q,h,l,n,c,x,m,w,g,d=Reals('q h l n c x m w g d')
base=[6*q+14*h-6*l==0,2*q==3*n,3*l-h==6*n]
check('affinity',*base,4*(9*q+3*l)!=79*n)
check('incompatible_mobility',*base,n>0,9*q+3*l==39*n)
# Free energy / T² in q,l,h units times 12. Independent density-multiplicity check.
check('chemical_energy',*base,
      2*(3*(6*q**2+3*(q+h)**2+3*(q-h)**2+2*l**2+(l-h)**2)+4*h**2)!=237*n*n)
check('one_mode',w>0,g>=0,2*g*w>w*w+g*g)
check('L_only',3*(c+x)==1,x==0,3*c!=1)
check('aligned_sink',3*(c+x)==1,c+x==0)
check('diffusion_factor', g>0, g==2*d, g==d)
check('matching_drive',3*(c+x)==1,c+x==m,c==0,target=sat)
check('noise_power',g>=0,d>=0,w>0,d*d+w*w+g*d!=d*(d+g)+w*w)
check('strong_sink',g==1,d==1,w==0,2*(w*w+d*(g+d))==w*w+(g+d)**2,target=sat)
# Spectator-independent bound, sign convention exp(+i omega t).
check('positive_residual',g>0,d>0,w>0,
      ((g+d)**2+w*w)<(d*(g+d)+w*w))
def row(tag,*args):
    print(tag,*[x.str(11) for x in args])
for bits in (128,192):
    ctx.prec=bits
    print('precision',bits)
    M=A('2.435e18')
    T=A(200)
    v=A(1500)**2
    H=v/(A(3).sqrt()*M)
    chi=4*T*T/79
    a=A('.0338')
    s=2*A.pi()**2*A('106.75')*T**3/45
    y=3*chi*T/s
    fmin=v/(T/10)
    row('H0 chi fmin YB_per_u_over_T required_u_over_T',H,chi,fmin,y,A('8.7e-11')/y)
    for omega in [A(6).sqrt()*H,A('5e-12')]:
        cap=chi*omega/(2*T**2*H)
        row('omega cap_at_f=T cap_Lsink cap_at_fmin',omega,cap,cap*20*79/297/4,cap*T*T/(fmin*fmin))
        assert cap<A('.24')
        for coeff in (15,18,21):
            rate=coeff*a**5*T**4
            L=rate/(2*T)
            g=L/chi
            r=omega**2/(omega**2+g**2)
            row('coeff gamma gamma/H screen',A(coeff),g,g/H,r)
            for f in (T,10*T,100*T,M,fmin):
                bare=L/(f*f*H)
                actual=bare*r
                row('f bias/T raw/H screened/H',f,v/(f*T),bare,actual)
                assert actual<A('1.82e-9')
            if coeff==18:
                # DC steady state, parallel reaction washes out B and L in lockstep.
                z=A('.3')*H*fmin*fmin/L
                assert 0<z<1
                d=z*g/(1-z)
                cutoff=(T**5/d).sqrt().sqrt()
                row('DC_fraction d_needed cutoff_GeV cutoff_gap rate_gap',z,d,cutoff,A('1e15')/cutoff,d*A('1e15')**4/T**5)
