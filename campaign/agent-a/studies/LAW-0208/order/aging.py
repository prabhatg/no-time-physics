from measure import *
from model import T
for tag in [199,150]:
    ctx.prec=192
    M=line(tag)
    ctx.prec=138
    u=(T/2-A('.96'))/(T-A('.96'))
    shifted=T/2+4*(T-A('.96'))*u*u*(1-u)**2
    for w in ['.02','.0004']:
        I=integral(tag,w).real
        A0,A1=[abs(integral(tag,w,A(0),v)/I)**2 for v in [T/2,shifted]]
        assert A0>A1
        N=(2*A(40).log()/(A0-A1)**2).ceil().unique_fmpz()
        print(tag,w,'midpoint difference ticks N',int(((A0-A1)*10**8).floor().unique_fmpz()),int(N))
