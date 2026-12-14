"""Run with cwd and PYTHONPATH in LAW-0148/charts, with assertions enabled."""
from puiseux import *
# r=K3^T F at all free leading cubic coordinates. Eliminate the 10 and 21 rows.
normal=[X[10],t]
C=s.Matrix([r[5],r[13]])
minor=s.factor(C.jacobian(normal).det().xreplace(q4))
assert s.cancel(minor+4*x**4*y**2)==0
# Direct linearization on H=0, after first 11 exact eliminations.
slope=simp(r.jacobian([X[i] for i in ind]).xreplace(q4).subs(z,0))
zero(slope-P)
# Combine the remaining 13 rows by the derivative of the order-four parametrization.
qcols=s.Matrix([i.xreplace(q4) for i in [X[j] for j in ind]]).jacobian(free)
# The two further eliminated variables can shift the fifth projection only by C2.
C2=simp(qcols.T*slope[:,[5,13]])
zero(C2)
assert s.cancel(dd+18*x**4*y**4/275)==0
# Check the full fifth projection after both regular eliminations on the family.
zero((qcols.T*R).xreplace(sub5))
print('VERIFIED second minor',minor)
print('VERIFIED projected differential equals P at H=0, annihilates eliminated shifts after pullback')
print('VERIFIED fifth projection vanishes identically for H=S=B=J1=0')
print('VERIFIED B,J1 determinant',dd)
