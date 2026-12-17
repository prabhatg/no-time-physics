"""A transport-independent necessary number-loss rate on the four spectra."""
from flint import arb as A,ctx
from pathlib import Path
ctx.prec=160
def row(*args):print(*(x.str(11) if isinstance(x,A) else x for x in args))
a0=A('106.75')
K=43*A(1)/7*(A('10.75')/a0)**(A(1)/3)
z=A(3)/4*(a0/(a0+1))**(A(4)/3)
P=z*K/(K+A('.226')*z)
budget=A('.1874414')
loss=A('.0091')
cap=(4*budget).exp()/P
row('K zmin P loss_of_shift Smax',K,z,P,-P.log()/4,cap)
# Either S_final >= 4 or sqrt(S) <= 2 right through release.
assert cap<4
X=84**2-1
def retained(g):return 1-(-g*X/2).exp()
Jmax=(4*loss*(cap**A('1.5')-1)/(3*retained(loss))).sqrt()
row('largest_J_at_nominal_ceiling',Jmax)
print('spectrum J min_shift min_s gamma_test gamma_test/ceiling min_removed_J_fraction')
for tag in ['base640','fine640','base1600','fine1600']:
    rows=[list(map(A,line.split())) for line in Path('waves/'+tag+'.dat').read_text().splitlines()[1:]]
    J=sum(r/(1+k*k).sqrt() for k,u,r,_ in rows if k>0)/sum(u+r for k,u,r,_ in rows)
    def floor(g):return (1+3*J**2*retained(g)/(4*g)).log()/6
    def s(g):return floor(g)+P.log()/4
    # To test any candidate ceiling g assume the strongly suppressed endpoint
    # from the comparison function, even when actual number loss is smaller.
    assert J>Jmax and s(loss)>budget and floor(loss)<A(4).log()/4
    lo=910;hi=5000
    while hi>lo+1:
        mid=(lo+hi)//2
        if s(A(mid)/100000)>budget:lo=mid
        else:hi=mid
    g=A(lo)/100000
    assert s(g)>budget and s(A(hi)/100000)<budget
    row(tag,J,floor(loss),s(loss),g,g/loss,1-Jmax/J)
