from flint import arb as A,ctx
from pathlib import Path
ctx.prec=100
for i,line in enumerate(Path('bounds36.txt').read_text().splitlines()):
    a=list(map(A,line.split()))
    sign=1 if i%2 else -1
    # For E>=16 the delta kernel is bounded by 2 and the filtered kernel by 1/16.
    assert a[0]*sign>sum(2*abs(v)*A(-16*j).exp() for j,v in enumerate(a[1:],1))+(2 if i>=2 else A(1)/16)
    def check(l,h):
        x=A((h+l)/2,(h-l)/2)
        u=(-x).exp()
        y=sum(val*(u**j+u**(36-j)) for j,val in enumerate(a) if not val.is_zero())/(1+u**36)
        K=(18*x).tanh()*((x*x.cos()+x.sin()/2)/(x*x+A('.25')) if i<2 else 2*x.sin())
        if (y-K)*sign>0:return 1
        assert h-l>1e-10
        return check(l,(h+l)/2)+check((h+l)/2,h)
    print(i,'verified',check(0.,16.))
