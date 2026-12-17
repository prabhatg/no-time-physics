from flint import arb as A,ctx
from fractions import Fraction as F
import z3 as z
ctx.prec=180
def out(k,*vs):print(k,*[x.str(10) for x in vs])
def test(k,ans,*args):
    s=z.Solver();s.add(*args);assert s.check()==ans;print(k,ans)
d,u,x,y,l=z.Ints('d u x y l')
q=x+y
eq=[2*(1+d)+8*u+q+3*l==5,3*q+l==1,1+d+u+2*q==1,
    *(t*t<=1 for t in (d,u,x,y,l))]
test('DDUQQL',z.unsat,*eq,z.Or(q!=0,u!=0,d!=0,l!=1))
test('DDUQQLbare',z.sat,*eq,x==0,y==0)
test('DDUQQLphase',z.sat,*eq,x==1,y==-1)
test('DDQL',z.unsat,*eq,y==0,u==0,z.Or(d!=0,x!=0,l!=1))
test('DDQLbare',z.sat,*eq,y==0,u==0,x==0,d==0,l==1)
P=A.pi();M=A('2.435e18');f=(M*A('.938272')).sqrt();G=A(1555850)
# extra coherent contributions to heavy-gauge amplitudes
# D, L, D_2, (Q + Q)
for lpow in [1,3]:
    for dp,qp in [(0,0),(2,0),(0,1),(0,3)]:
        ysum=F(4,9)*(3+dp)+F(2,3)*lpow+F(4,9)*qp
        wsum=F(2,3)*lpow+4*qp
        gsum=F(2,3)*(3+dp)+F(8,3)*qp
        rate=A(0)
        for a,w,n in [('.011',ysum,1),('.032',wsum,3),('.08',gsum,8)]:
            rate+=n*(A(a)*w.numerator/w.denominator)**2/(8*P**2)
        out(f'pL {lpow} pD2 {dp} pQ {qp} visibleRatio gluonGain',rate,(A(gsum.numerator)/gsum.denominator/2)**2)
# Shape derivative, with ln(m_i^2/mu^2)=0 at vacuum
for mi,p,dim in [(f,2,3),(G,3,6),(G,1,6),(A(60000),3,3)]:
    r=dim*(mi/G)**4/(16*P*P)
    out('mass p deltaV/G4 slopeRatio curvatureRatio',mi,A(p),3*r/2,4*p*r,4*p*(2*p-1)*r/32)
# late entropy
for m in [A(60000),G,f]:
    width=A('1e-16')*m/(32*P)
    td=(width*M/(P*(A(110)/90).sqrt())).sqrt()
    out('mass decayT time',m,td,A('6.582119569e-25')/width)
    if m>G:continue
    t=m/40
    # one particle sign, one weak component. includes color and spin.
    h=P*(A(200)/90).sqrt()*t*t/M
    s=2*P**2*80*t**3/45
    y=A('1.2')*6*(m*t/(2*P))**A('1.5')*A(-40).exp()/s
    for b in ['.001','.000001']:
        yr=y+2*h*m*m/(s*A(b))
        out('sigma*m² '+b+' Ycap rDecay',yr,8*m*yr/(3*td))
# Follow-up after B #562. Two Dirac components, equal mass, pL=1.
x=A(1100)/A('9059.32')
out('odd L1100 direct',8*x*x*(1-4*x*x)**A('1.5'))
