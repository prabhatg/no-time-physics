"""Held-out response at both slopes and an exploratory check of published data."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from power import profile,arb,Q,ew
from flint import arb as R,ctx
ctx.prec=200
def sh(name,*args):print(name,*[v.str(11) for v in args])
for H,d in [(R(0),R('1e-6')),(2*R.pi()/(7*R('.02')),R('1e-8'))]:
    g=lambda s:R(s)+H*(1-R(s))
    E,S=g('.28533517'),g('.28')
    B,T,A=g('.28116975495033'),g('.28675752301669'),g('.28524611034903')
    rows=[B-T,B-A,g('.28667192089274')-g('.28888919448594'),
          -R(66899)/90000*(1-H),R('.003099')*(1-H),R('.71205483')*(1-H),R(0)]
    M=[[r*2*d*d*s for s in (E,S)] for r in rows]
    for name,y in zip(['BeTi','BeAl','TiPt','SrCs','Yb','recoil','alpha'],M):sh(name,*y)
    pred=M[0][1]*M[1][0]/M[0][0]
    sh('BeAlSun pred relerr flipped relerr',pred,pred/M[1][1]-1,-pred/M[1][1]-1)
    assert abs(pred/M[1][1]-1)<R('1e-9') and abs(-pred/M[1][1]-1)>1
# Wagner et al. Table 3, units 1e-13. Exploratory, no blind data claim.
obs=tuple(map(Q,['.3','-3.1','-.7','-5.2']))
err=tuple(e*10**13 for e in ew)
sh('zero distance',arb(sum((x/y)**2 for x,y in zip(obs,err))).sqrt())
for rho in [Q(0),Q(1,2),Q(-1,2)]:
    sh('rank one distance rho '+str(rho),profile(obs,err,rho))
sh('naive quotient and observed',arb(obs[1]*obs[2]/obs[0]),arb(obs[3]))
