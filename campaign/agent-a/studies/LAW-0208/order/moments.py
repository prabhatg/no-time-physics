from measure import *
from model import cases
if __name__=='__main__':
    for tag,G in cases:
        ctx.prec=192
        M=line(tag)
        ctx.prec=138
        Z=integral(tag,'.02').real
        scale=G*Z*sum(c.rho(M.n) for c in M.channels)/(4*M.m)
        moments=[integral(tag,'.02',order=j).real/Z for j in range(1,7)]
        assert max(x.rad() for x in moments)<A('1e-12')
        print(tag,*[int((x.mid()*10**13).floor().unique_fmpz()) for x in [scale*10**9,*moments]])
