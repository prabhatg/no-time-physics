"""Closed exchange selection and a finite-reference phase comparison. Standard library."""
from fractions import Fraction as F
from math import sqrt, log, sin, cos, pi
from cmath import exp

def readout(turns):
    # First real half pulse, then branch phase and inverse half pulse of phase phi.
    theta = 2*pi*float(turns % 1)
    c = 1/sqrt(2)
    b0, b1 = c, c*exp(1j*theta)
    expected = ((1+cos(theta))/2, (1+sin(theta))/2)
    for idx,phi in enumerate((0,pi/2)):
        a0 = c*b0+c*exp(-1j*phi)*b1
        a1 = -c*exp(1j*phi)*b0+c*b1
        assert abs(abs(a0)**2+abs(a1)**2-1)<1e-12
        assert abs(abs(a0)**2-expected[idx])<1e-12
    return expected

def trial(m,d,n):
    p = F(2*(m+d)*n,n*n-1)
    t = p/n
    e = d+t
    ep, em = (e+p)/2, (e-p)/2
    assert ep>0 and em>0 and ep+em==e and ep-em==p
    assert (m+e)**2-p**2==(m+d)**2
    return p,t,ep,em

def pool(out,name,de,dp):
    # Fractions are additive changes to independently calibrated energy and impulse.
    e,p = (-de,-dp) if name=='stores' else (F(0),F(0))
    assert abs(e)<1 and abs(p)<1
    for sign in (1,-1):
        assert (10+sign*e)**2-p*p>80
    assert e+(-e)==0 and p+(-p)==0
    E,P = de+2*e-e,dp+2*p-p
    if name=='stores':
        assert E==P==0 and p!=0
    shifts = (E,-P,F(31,32)*E)
    values = [readout(x) for x in shifts]
    out.extend(x for row in values for x in row)
    return e,p,values

N = 2**20
eps = sqrt(log(2*180/.01)/(2*N))
print('N and simultaneous probability halfwidth', N, '%.9f'%eps)
print('m d n q T photon+ photon-')
print('then model bare_dE bare_dp store_E store_p max_abs_probability_gaps_at_time_space_second_time separation_mask')
count=[]
for m,d,ns in [(12,1,(27,53,105)),(19,2,(23,47,95))]:
    t1=trial(m,d,ns[0])[1]
    for idx,n in enumerate(ns):
        q,t,a,b=trial(m,d,n)
        print(m,d,n,q,t,a,b)
        for name,ui,uk in [('common',F(0),F(0)), ('split',-t1/(4*d),F(1,4)),
                           ('stores',-t1/(4*d),F(1,4)), ('one',F(1,d),F(0)),
                           ('thirtytwo',F(32,d),F(0))]:
            de,dp=d*ui+t*uk,q*uk
            assert 1+ui>0 and 1+uk>0
            e,p,rows=pool(count,name,de,dp)
            gaps=[max(abs(x-y) for x,y in zip(row,(1,.5))) for row in rows]
            mask=''.join('1' if x>2*eps else '0' for x in gaps)
            print(name,de,dp,e,p,*('%.9f'%x for x in gaps),mask)
            expected={'common':'000','stores':'000','one':'001','thirtytwo':'000',
                      'split':'010' if idx==0 else '111'}
            assert mask==expected[name]
            if name=='split':
                assert (de==0)==(idx==0)
                if idx:
                    assert d*(t-t1)!=0
                    print('time-only error amplification kinetic / internal',
                          '%.7f'%float(2/abs(t-t1)),'%.7f'%float((t+t1)/(d*abs(t-t1))))
assert len(count)==180
print('probabilities checked',len(count),'independent preparations per real protocol',len(count)//5*N)
