from z3 import *
from sympy import Matrix, I, sqrt, expand, zeros
def ask(name,*v,target=unsat):
    s=SolverFor('QF_NRA')
    s.add(*v)
    res=s.check()
    assert res==target
    print(name,res)
a,b,c,x,y,t,p,r,s,u=Reals('a b c x y t p r s u')
ask('two phase banks, linear',a>0,b>0,x*x+y*y==1,a+b*x==0,b*y==0,target=sat)
ask('two banks with pair',a>0,b>0,x*x+y*y==1,a+b*x==0,b*y==0,a+b*(x*x-y*y)==0)
ask('two input splitter', (x+y)**2+(x-y)**2!=2*(x*x+y*y))
ask('tap and blank', (3*x-4*y)**2+(4*x+3*y)**2!=25*(x*x+y*y))
ask('real null at cover',s==0,Or(s*t!=0,2*s*t!=0))
ask('single detection',r==3,6400*t==r,p==t*t,40960000*p!=9)
ask('interference contrast',6400*t==3,5*x==3,5*y==4,
    4*r==(x*t)**2+(1+y*t)**2,4*s==(x*t)**2+(1-y*t)**2,
    8000*(r-s)!=3)
# Omit the common incoming phase from source A. Deleting the orthogonal
# outputs of a splitter leaves a shared mode and cannot produce vacuum blanks.
ask('shared incoming mode only',x==1,y==1,2*s==x*y,s==0)
ask('opposite charge path contraction',x*x+y*y==1,(x*a-y*b)*(x*a+y*b)-(x*b+y*a)*(x*b-y*a)!=a*a-b*b)
# One two-path interferometer. Opposite flux signs give opposite imaginary
# path products even if single-edge probabilities agree.
ask('local gauge rotation',x*x+y*y==1,(x*a-y*b)**2+(y*a+x*b)**2!=a*a+b*b)
root=(-1+I*sqrt(3))/2
for k in [1,2,3]:
    v=Matrix([expand(root**(k*m)) for m in range(3)])
    B=(v*v.H).applyfunc(expand)
    assert (B*B).applyfunc(expand)==3*B
    assert ((B*B.conjugate()).applyfunc(expand)==zeros(3))==(k<3)
    print('phase overlap degree',k,'vanishes',k<3)
# At a site, an arbitrary common local phase origin multiplies each
# doubled phase sum by a scalar. Exact polynomial cancellation still holds.
ask('arbitrary local offset',x+y+u==0,a*x+a*y+a*u!=0)
# Orthogonal memory modes drawn by a passive unitary. For a single source
# vector, sum of squared transfer amplitudes to any subset is at most one.
ask('three full-strength simultaneous outputs',a>0,3*a*a<=1,a*a>Q(1,3))
ask('source fanout',a>0,123*a*a<=1,a>Q(91,1000))
ask('receiver fanin',a>0,138*a*a<=1,a>Q(86,1000))
# Joint conjugation leaves all passive probabilities unchanged.
ask('unknown reference', (a+c)**2+(-b-y)**2!=(a+c)**2+(b+y)**2)
# Bright tail norm r obeys r <= m (1+r) from the retarded path recursion.
for gain,limit in [(Q(3,5),Q(7,1000)),(Q(1,1),Q(22,1000))]:
    ask('asynchronous upper '+str(gain),r>=0,a>=0,
        1024**2*a*a==123*138*gain*gain,
        r<=a*(1+r),r*r>=limit)
    ask('positive downstream', x>0,x<=123,
        1+x*(gain/1024)**2<=1)
