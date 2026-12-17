"""Wick representation of the leaf-frame tidal block including radial drift."""
import sympy as s
import z3 as z
A,B,t,r,d,j=s.symbols('A B t r d j',real=True)
L=s.Matrix([[t,s.I*j,0,0],[s.I*j,r,0,0],[0,0,d,0],[0,0,0,d]])
U=s.Matrix(4,4,lambda i,k:[0,-2,1,1][k]*(1 if i==0 else -1))
D=s.zeros(4)
f=0
for i in range(4):
    for k in range(1,4):
        if k==i:continue
        axes=[q for q in range(4) if q not in (i,k)]
        M=L.extract(axes,axes)
        f+=U[i,k]*(1+A*s.trace(M)+B*M.det())
        H=A*s.eye(2)+B*M.adjugate()
        for a,u in enumerate(axes):
            for b,v in enumerate(axes):
                D[u,v]+=U[i,k]*H[a,b]/4
D=s.simplify(D)
f=s.factor(f)
print('static vacuum leading scalar constraint',f)
print('Wick principal form',D)
assert s.expand(f+2*B*((t-d)*(r-d)+j**2))==0
assert s.trace(D).expand()==0
assert s.expand(D[:2,:2].det()+B*f/8)==0
assert s.simplify(D[0,0]-B*(d-r)/2)==0 and s.simplify(D[1,1]-B*(d-t)/2)==0
assert s.simplify(D[0,1]-s.I*B*j/2)==0
assert s.simplify(D[2,2]-B*(r+t-2*d)/4)==0
assert D.subs({t:0,r:-s.Rational(1,2),d:-s.Rational(1,2),j:0,B:4})==s.diag(0,-1,s.Rational(1,2),s.Rational(1,2))
print('quartic static check passed')
A,B,t,r,d,j,J,W=z.Reals('A B t r d j J W')
def test(name,*claims,expected=z.unsat):
    m=z.SolverFor('QF_NRA')
    m.add(*claims)
    result=m.check()
    print(name,result)
    assert result==expected
constraint=B*((t-d)*(r-d)+j*j)==0
sign=[B*(d-r)<=0,B*(d-t)<=0,B*(r+t-2*d)<=0]
nontrivial=z.Or(t!=d,r!=d,j!=0)
test('healthy tilted unequal tidal map excluded at order T',constraint,*sign,B!=0,nontrivial)
test('tilt makes leading radial-time form singular',constraint,B*B*((t-d)*(r-d)+j*j)!=0)
test('conformal leading exception',constraint,*sign,B==1,t==d,r==d,j==0,expected=z.sat)
test('zero B leading exception',constraint,*sign,B==0,A==1,d==0,t*2==-1,r==0,j==0,expected=z.sat)
boost=[J==1+2*A*d+B*d*d,W==1+A*(d+t)+B*d*t,J>0,2*W==J]
test('cold regular root cannot be conformal',*boost,t==d)
test('initial reversed gradient sign control',*boost,A+B*d>0,B*(d-t)>0,B>=0,expected=z.sat)
test('cold positive central directions need B negative',*boost,A+B*d>0,B*(t-d)>0,B>=0)
test('tuned B=0 has no leading cold gradient',*boost,B==0,2*A*t!=-1)
