"""Rational consistency gates, rounded input boxes specified in units.md."""
from z3 import Reals, RealVal as Q, SolverFor, sat, unsat
def test(label,expect,*cs):
    s=SolverFor("QF_NRA")
    s.add(*cs)
    r=s.check()
    print(label,r)
    assert r==expect
def box(x,l,h):return [Q(l)<=x,x<=Q(h)]
u,r,m,t,k,v=Reals("u r m t k v")
test("units",unsat,k>0,r>0,k**4*r*v!=r*(k**4*v))
test("unmoved phase",unsat,k>0,u*k==m,u*(k*t)!=m*t)
test("physical ratio changes",sat,m==1,u==2,v==1,u/v!=m/v)
A,C,P,D,bb,rec,M,N,E,H,U=Reals("A C P D bb rec M N E H U")
dr=box(-Q('6.95')*A,'-4.8','2.4')+box(C-Q('2.77')*A,-108,24)+box(C-Q('8.78')*A,-99,37)
test("alpha lower",unsat,*dr,A< -Q(48)/139)
test("alpha upper",unsat,*dr,A> Q(96)/139)
test("mass can hide in g",sat,*dr,M==10**6,C==M-N)
for j,(a,b,g,h,q,ceiling) in enumerate([
    ('-.0012653322819','.16422782956','-.003188773519','.16204962726','.2853351715','2.436e-6'),
    ('6.2967370581','2087.3192802','15.868455009','2098.1587785','32.359417672','2.676e-8')]):
    # d^2 = D. Apply the same response map to a separate solar material.
    sun=Q('.26') if not j else Q('.26')+Q('.74')*Q('44.8798950513')
    us=2*sun*Q(q)*D
    cs=[D>=0,*dr,A==0,U==us]
    for top,bot,lo,hi in [(a,b,'-7.508e-15','4.508e-15'),(g,h,'-3.228e-13','3.828e-13')]:
        cs += [Q(lo)*(1+Q(bot)*D)<=Q(top)*D,Q(top)*D<=Q(hi)*(1+Q(bot)*D)]
    cs += [2*U<=Q('2.408e-5')*(1+U)]
    if not j:
        cs += [90000*C==-66899*P,bb**2<=Q('56.402')**2*D,rec**2<=Q('17.154')**2*D,
               *box(bb,'-.02597','.07491'),*box(rec,'-.0011','.01715')]
        test("drift below",unsat,*cs,P < -Q(24)*90000/66899)
        test("drift above",unsat,*cs,P > Q(99)*90000/66899)
        test("one percent log change",unsat,*cs,rec>=Q('.01'))
        test("nonzero response",sat,*cs,D==Q('1e-12'),P==10,rec==Q('1e-6'),bb==Q('2e-6'))
    else: cs += [C==0]
    test("zero-field "+str(j),sat,*cs,D==0,C==0)
    test("small "+str(j),sat,*cs,D==Q('1e-16'))
    test("benchmark "+str(j),[sat,unsat][j],*cs,D==Q('1e-12'))
    test("above "+str(j),unsat,*cs,D>=Q(ceiling)**2)
F,I,X,Y,Z=Reals("F I X Y Z")
test("excursion times force",unsat,D>=0,I>=0,F>=1,X>0,Y>=0,Z<=D*I*(F-1),D*X<=Y,Z*X>Y*I*(F-1))
test("null contrast with lens",sat,F>1,D>0,Z==0,I==9,Z<=D*I*(F-1))
test("source blind",sat,E==0,D>1,H!=0,E*D*H==0)
test("trace trial",unsat,v>0,k>=0,t>0,t<=v-k,(v+k)*t>v**2)
test("two polarizations",unsat,A+C>0,A+C<=2*H,A*C-P**2>H**2)
test("same count law, different charges",sat,r>0,k>0,E!=H,E*0==H*0,r*v==1)
