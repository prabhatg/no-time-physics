"""Exact physical controls. No CKM or hadronic calibration inputs."""
import sympy as s
i=s.I
T=s.Matrix([[1,1,i],[0,2,1],[0,0,3]])
D=2*T.H
hu,hd=T*T.H,D*D.H
assert all(m.charpoly().discriminant()>0 for m in (hu,hd))
comm=(hu*hd-hd*hu).det()
assert comm==153600*i
a=s.symbols("a", real=True)
p=s.expand((T+a*D).det()*(D+a*T).det())
assert p.subs(a,0)==288
slope=s.expand(s.diff(p,a).subs(a,0)/p.subs(a,0))
assert slope==(T.inv()*D+D.inv()*T).trace().expand()==5-i/4
print("det product", p.subs(a,0), "weak commutator", comm)
print("phase slope",s.im(slope))
# The two possible links have identical charged left Gram matrices and opposite
# chirality overlap diagnostics. Use a second toy with rational singular frames.
L=s.eye(3)
R=s.Matrix([[s.Rational(4,5),s.Rational(3,5),0],[-s.Rational(3,5),s.Rational(4,5),0],[0,0,1]])
A=s.diag(1,9,13)
B=s.diag(2,3,5)
T=L*A*R.H
# real positive distinct eigenvalues ensure triangularizability by similarity
assert sorted(T.eigenvals())==[4-s.sqrt(7),4+s.sqrt(7),13]
D=R*B*L.H
E=R*B*R.H
assert D*D.H==E*E.H and D.det()==E.det()
assert R.H*D*L==R.H*E*R==B
print("intensity rival, same left masses and currents. off diagonal VR squared", (R.H*L)[0,1]**2,(R.H*R)[0,1]**2)
