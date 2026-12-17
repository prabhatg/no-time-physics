"""Exact recoil, angular aliases and bounded selective loss on a log sheet."""
from flint import arb as A, ctx
import z3 as z
import numpy as np
ctx.prec=180
def out(*args): print(*(f'{float(x):.10g}' if isinstance(x,A) else x for x in args))
def verify(name,*clauses,witness=False):
    s=z.Solver()
    s.add(*clauses)
    res=s.check()
    assert res==(z.sat if witness else z.unsat)
    print(name,res)
    if witness:
        m=s.model()
        print(' '.join(str(t)+'='+str(m[t]) for t in sorted(m,key=str)))
x,y,a,b,c,d,t,g,e,k=z.Reals('x y a b c d t g e k')
# Each incoming and outgoing opposite pair transports transverse speed k/e.
verify('local null balance', e>0,k>0,a*a+b*b==k*k,c*c+d*d==k*k,
       2*e*x==a*a+b*b,2*e*y==c*c+d*d,x!=y)
verify('ballistic pair',e>0,e*x==a*t,e*y==b*t,a*a+b*b==k*k,
       e*e*(x*x+y*y)!=k*k*t*t)
verify('anisotropic bound',a*a+b*b==1, x>=0, (a*a-b*b)*x>x)
verify('octagon on finite grid',t>0,x!=y,
       ((x-y)+t-t)!=((x+x)-(y+y))/2)
verify('free anisotropy product',g>0,a>0,b>0,2*g==1,
       a<=4,b<=4,a==2,b*g==a,witness=True)
verify('worst silent mass',x>=0,y>=0,x+y<=z.RealVal('.1'),a>=z.RealVal('.163'),
       a-x+y<z.RealVal('.063'))
verify('interior positive powers',4*x*a*a==4, a>1,a<2, z.Or(x>=1,x<=0))
# Angular data. Normalize real projected potential to 4 longitudinal units.
def bank(theta):
    return np.exp(1j*theta)*np.array([1,-1]*4)
def potential(body,n,offset=0):
    phi=2*np.pi*np.arange(n)/n+offset
    return phi,np.log(abs(2*np.exp(1j*phi[:,None])-body)).sum(axis=1)/4
for n in (4,8,16,32):
    for theta in (0,np.pi/4,np.pi/2):
        src=np.tile(bank(theta),2)
        phi,L=potential(src,n)
        D=-4*np.mean(L*np.exp(1j*phi))
        M=-16*np.mean(L*np.exp(2j*phi))
        error=abs(M-4*np.exp(2j*theta))
        print('grid direction dipole quad_re quad_im abs_error',
              n,round(theta,4),*(f'{i:.9f}' for i in (abs(D),M.real,M.imag,error)))
        assert abs(D)<1e-12
        if n>=8:
            cap=4*4*4*.5**(n-2)/((n-2)*(1-.5**n))
            assert error<cap+1e-12
        if n==4 and theta==np.pi/4: assert abs(M)<1e-12
    if n>=8:
        ring=np.exp(2j*np.pi*np.arange(8)/8)
        for th in (0,np.pi/2):
            _,f=potential(np.r_[bank(th),ring],n)
            _,h=potential(np.tile(bank(th),2),n)
            gap=np.ptp(f-.5*h)
            print('static vs tracking angular difference spread',n,round(gap,10))
            assert (gap<1e-12)==(n==8)
# Exact phase bounds with perturbed source and probe positions.
v=A('.85'); eps=A('.002'); W=A('4.004'); cap=A('1.5')
F=4*A('.25').atanh()
ef=-2*W*(1-2*eps).log()+A('.01')
lo=A('.999')*F-ef
hi=A('1.001')*F+ef
H=W/2*((cap/2)**2).atanh()/cap**2-W*(1-eps/(2-cap)).log()+A('.01')
ref=(lo+H)/2
assert 0<hi-ref<A.pi()/2 and H+ref<A.pi()/2
margin=v*((lo-H)/2).sin()-A('.1')
assert margin>A('.063')
out('ideal target full_lower full_upper half_abs_cap offset margin',F,lo,hi,H,ref,margin)
for n in [1000,10000,100000]:
    rad=(2*A(80).log()/n).sqrt()
    out('launches radius decision',n,rad,'pass' if rad<margin else 'open')
# Remove the enclosing support gap, keep weight and second moment.
def phase(q,R): return (q*4/R**2).atanh()/q/2
l=A('.5'); h=A('.99999')
for _ in range(100):
    q=(l+h)/2
    if phase(q,2)>F: h=q
    elif phase(q,2)<F:l=q
    else: raise ValueError('insufficient precision')
assert phase(l,2)<F<phase(h,2)
new=4*(A(1)/9).atanh()
assert phase(h,3)<new
out('outer_radius weight_fraction half_at_R3 full_at_R3',2*h.sqrt(),1/(4*h),phase(h,3),new)
E=A(1000); scale=A(10)**12; p=1/(4*E)
out('large design p, total ratio, transverse rms floor per half-ray, source compactness',p,p/(4*E),1/(eps*scale*p),4*E/scale)
