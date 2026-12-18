from fractions import Fraction as F
import z3 as z
from pathlib import Path
import sys
def point(r):
    a,b,c=r,2*r*r-1,4*r**3-3*r
    x=[c,b,a,F(1),a,b,c]
    assert min(x)>0
    l=b/(2*c)-r
    norm=sum(u*u for u in x)
    h=1-7*c*c/norm
    v=sum(u*w for u,w in zip(x,x[1:]))/norm
    assert v==r+l*2*(1-h)/7
    return h,v,l
threshold=F(240,289)
for sign,inside,outside in [(1,F(924,1000),F(87,100)),(-1,F(924,1000),F(11,10))]:
    for j in range(45):
        r=(inside+outside)/2
        if point(r)[1]**2>threshold:inside=r
        else:outside=r
    ha,va,_=point(inside)
    hb,vb,l=point(outside)
    assert va**2>threshold>=vb**2 and sign*l>0 and 0<sign*(hb-ha)<F(1,10**12)
    print('sign inner outer',sign,format(float(ha),'.15f'),format(float(hb),'.15f'))
    print('inside r,h,v',inside,ha,va)
    print('plane r,l,outer h',outside,l,hb)
    h,v=z.Reals('h v')
    R=lambda f:z.RealVal(str(f))
    sol=z.SolverFor('QF_NRA')
    sol.add(sign*(h-R(hb))>=0,v>=0,v<=R(outside)+R(l)*2*(1-h)/7,289*v*v>240)
    assert sol.check()==z.unsat
    file=Path('smt','boundary'+str(sign)+'.smt2')
    if '--write' in sys.argv:file.write_text(sol.to_smt2())
    else:assert file.read_text()==sol.to_smt2()
    print(file.stem,'unsat')

