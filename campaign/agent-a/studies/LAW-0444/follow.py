"""Exploratory only. Include the original evaluator after the primary score."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from dynamics import calc
for b in [1.,.64]:
    for N in [16,32,64]:
        pair=[calc(N,1.,.5,e,b,.2,1e-4)[1] for e in (1,-1)]
        odd=(pair[0]-pair[1])/2
        print('odd part N,b,positive,negative,odd',N,b,*(f'{x:.7f}' for x in pair+[odd]))
        assert abs(odd-(1-b))<1e-5
