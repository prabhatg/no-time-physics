from flint import arb as A,ctx
from pathlib import Path
ctx.prec=160
a0=A('106.75')
K=43*A(1)/7*(A('10.75')/a0)**(A(1)/3)
g=A('.0091')
X=84**2-1
coef=3*(1-(-g*X/2).exp())/(4*g)
def row(*args):print(*(x.str(10) if isinstance(x,A) else x for x in args))
def shift(j):return (1+coef*j*j).log()/6
print('light Z_lower P Jmax min_s_at_J=.2136')
for massless in ['50','60','80','106.75']:
    a=A(massless)
    z=(a/a0)**(A(1)/3)*(a/(a+1))**(A(4)/3)
    p=z*K/(K+A('.226')*z)
    cap=(4*A('.1874414')).exp()/p
    jmax=((cap**A('1.5')-1)/coef).sqrt()
    row(massless,z,p,jmax,shift(A('.2136'))+p.log()/4)
    assert cap<4
    if a>=80:assert jmax<A('.2136')
for name in ['base640','fine640','base1600','fine1600','fine4800']:
    rows=[list(map(A,line.split())) for line in Path('waves/'+name+'.dat').read_text().splitlines()[1:]]
    J=sum(r/(1+k*k).sqrt() for k,u,r,_ in rows if k>0)/sum(u+r for k,u,r,_ in rows)
    row(name,'J shift lower_s fraction_needed',J,shift(J),shift(J)+p.log()/4,1-jmax/J)
    assert J>jmax and shift(J)<A(4).log()/4
print('run samples_with_UV_under_5pct crossings_weak_by_column')
for tag in ['base','fine','box','larger','other','late']:
    rows=[list(map(A,line.split())) for line in Path('waves/'+tag+'.num').read_text().splitlines()[1:]]
    valid=[r for r in rows if r[1]<A('.05')]
    counts=[sum(r[i]<A('.22736055969') for r in valid) for i in range(2,6)]
    assert all(r[i]>A('.2136') for r in valid for i in range(2,6))
    row(tag,len(valid),*counts)
