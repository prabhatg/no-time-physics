"""Rational identities and counterexample searches. No empirical data."""
from z3 import *
from collections import Counter
counts=Counter()
def check(name,claim,result=unsat):
    s=Solver()
    s.set(timeout=20000)
    s.add(claim)
    r=s.check()
    print(name,r)
    assert r==result
    counts[str(r)]+=1
p,q,c,h,w,x,y,j,k,r,a,b=Reals('p q c h w x y j k r a b')
check('empty_cut',((1-p)+p)/2!=RealVal('1/2'))
# A hidden fair pad at both stations. Keeping only Alice's accepted rows
# can manufacture perfect conditional guesses, while Bob has no bit.
# Four equiprobable cells ordered (bit, shared pad).
a00,a01,a10,a11=Reals('a00 a01 a10 a11')
base=And(a00+a01==1,a10+a11==1,a00==a01,a10==a11)
check('fair_pad_unconditional',And(base,(a00+a11)/2!=RealVal('1/2')))
check('fair_pad_keep_equal',And(base,a00+a11>0,(a00+a11)/2==RealVal('1/2'),
      (a00+a11)/(a00+a11)==1),sat)
check('rotating_identity',(1+w*w)*(1-x*x)-(h+w*y)**2!=(w*h-y)**2+(1+w*w)*(1-x*x-y*y-h*h))
check('angular_bound',And(x*x+y*y+h*h<=1,(h+w*y)**2>(1+w*w)*(1-x*x)))
check('sharp_unit',And(c*c+(1+w*w)*q*q==1,c*c+(w*q)**2+q*q!=1))
check('tangent',Or(-(1+w*w)*q+w*w*q!=-q,-w*c+w*c!=0))
check('regularization',And(r*r<=1,h*h<=1-x*x,(r*h)**2>1-(r*x)**2))
check('record_threshold',And(x*x+1>=4,x*x<3))
check('return_threshold',And(x*x+9>=16,x*x<7))
check('hierarchy',And(x>0,y>0,x*x==3,y*y==7,Or(x<=1,x>=y)))
# Peak-angle cost F(m)=pi sqrt(1+m^2) - (pi-alpha)m.
check('peak_support_identity',(a*b+x*y)**2+(a*y-b*x)**2!=(a*a+x*x)*(b*b+y*y))
check('cap_cost',And(k*k==1+w*w,q*k==1,c==w*q,k-w*c!=q))
check('cap_dual',(w*w*(1-p)-p)!=w*w-(1+w*w)*p)
check('block_peak',And(k*k==RealVal('4/3'),q*k==1,4*q*q!=3))
check('return_peak',And(k*k==RealVal('16/7'),q*k==1,16*q*q!=7))
check('peak_vs_endpoint',And(q==0,p>0,p<=1,k>0,k*k==RealVal('16/7'),p*k*k==1),sat)
check('phase_signal',And(a*a+b*b==1,(a+b)**2/2!=(1+2*a*b)/2))
# Receiver sees an erasure with probability 1-p. An erasure carries no bit.
check('erasure',((1-p)/2+p)!=(1+p)/2)
check('erasure_small',And(p>=0,p<=1,p<1,(1+p)/2>=1))
check('overlap_budget',And(p>0,p<=1,c*c==1-p,c>=0,c<1-p))
check('opposite_phases_distinguishable',And(a==b,a*a+b*b==1, h==0, p==(a+b)**2/2, q==(a-b)**2/2,p-q==1),sat)
print('totals',dict(counts))
