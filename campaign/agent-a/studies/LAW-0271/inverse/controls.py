"""Independent algebra, positivity, phase and finite-spectrum controls."""
from balance import *
from flint import arb as B, ctx
from z3 import SolverFor,Reals,sat,unsat
ctx.prec=150
def control(name,conditions,verdict=unsat):
    s=SolverFor('QF_NRA')
    s.add(*conditions)
    assert s.check()==verdict
    print(name,verdict)
r,x,y,E,q,k,F,s,dl,da,dw,rd,ad=Reals('r x y E q k F s dl da dw rd ad')
control('balance-expansion',[r*(1+x)*(1+y)-(1+r)*x*y!=r*(1+x+y)-x*y])
control('thermal-product',[r>0,x>0,y>0,(1+r)*x*y==r*(1+x)*(1+y),r*(1+x+y)!=x*y])
control('vacuum',[r>0,x==0,y==0,r*(1+x+y)-x*y!=r])
flux=[dl==-F,da==2*F,dw==-E*F+q*F+k*F,E==q+k]
control('energy',[*flux,dw!=0])
control('weighted-number',[*flux,2*dl+da!=0])
control('both-falling',[*flux,dl<0,da<0])
control('phase-blind',[r>0,x>0,y>0,s*s==r*x*y,F*F==r*x*y,F>0,s<0],sat)
# An additional radial+radial -> angular+angular process lowers the
# weighted invariant, with the reverse 1↔2 reaction net creating radial.
control('extra-pair-channel',[rd>0,ad<0,dl==-ad-2*rd,da==2*ad+2*rd,
                             dl==-594,da==-1008],sat)
def cert(name):
    rows=[list(map(B,row.split())) for row in (Path('inputs')/(name+'.dat')).read_text().splitlines()[1:]]
    assert rows[0][0]==0
    s=sum(a+r for p,a,r,d in rows)
    j=(rows[0][1]+sum(r/(1+p*p).sqrt() for p,a,r,d in rows))/s
    a=sum(a/p for p,a,r,d in rows[1:])/s
    w=2*j+a
    e=(rows[0][1]+sum(r for p,a,r,d in rows))/s
    print(name,'J A W radialEnergy',*(v.str(11) for v in [j,a,w,e]))
    return j,a,w,e
A=cert('base640')
B0=cert('base1600')
X=cert('fine640')
Y=cert('fine1600')
Z=cert('fine4800')
for u,v in [(A,B0),(X,Y),(Y,Z),(X,Z)]:
    dj,da,dw,de=[a-b for a,b in zip(u,v)]
    assert dj>0 and da>0 and dw>0 and de<0
    # If σσ↔aa supplements σ↔aa, (1,2) event losses are fixed in this example.
    print('dropW net1to2 net2to2',*((dw/u[2]).str(9),(dj-dw).str(9),(dw/2).str(9)))
assert 1-Z[2]/X[2]>B('.122')
# Independent energy and collision controls use an isotropic ultrarelativistic
# continuum and one thermal test, not the field trajectory.
q=np.array([.1,.4,1,3,8,10]);k=.25/q+.2
r,x,y=[1/np.expm1(a) for a in (q+k,q,k)]
assert max(abs(r*(1+x+y)-x*y))<1e-13
# Inverse pair atomic angle reduction checked by independent dense contraction
for tag in ['base640','fine4800']:
    p,E,R,x,A=data(tag)
    a=A/x**2
    M=(x[:,None]*x[None,:]>.25)
    assert not np.any(x[:,None]*x[None,:]==.25)
    i=P*Gamma*((a@M)@a)/R.sum()
    assert abs(i/run(tag,0)[3]-1)<1e-11
    print('dense inverse',tag,'%.9g'%i)
