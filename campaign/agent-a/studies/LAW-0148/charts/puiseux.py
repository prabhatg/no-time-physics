"""Run in the chart release directory with classify.py and chart tables."""
from classify import *

# Extend the chart to varying z=X17 and t=X21 before reduction.
Cubic=s.Matrix([k.xreplace(sub) for k in X])
ind=[j for j in range(26) if j not in Piv]
K3=Cubic.jacobian([X[i] for i in ind])
zero(p.xreplace(sub))
zero(K3.xreplace({z:0,t:3*y})-K)
r=K3.T*F.xreplace(sub)
r=simp(r)
assert s.cancel(r[5]-2*x**2*y*(t-3*y))==0
assert s.cancel(r[13].subs(t,3*y)+x**2*g/3)==0
q4={t:3*y,**q}
r0=simp(r.xreplace(q4))
assert r0[13]==r0[5]==0
free=[X[i] for i in ind if i not in (21,10)]
P4=y**2*z**2*(A+C)
for i in free:
    assert s.cancel(r0[ind.index(X.index(i))]-P4.diff(i))==0
print('quartic after normal elimination is gradient of',P4)

# H=0. Project fifth-order gradient onto the remaining coordinates.
# Coordinate S=A+C, B=A-C, J=N-4V/(3y). D fixes X8.
SS,BB,JJ=s.symbols('S B J')
change={A:(SS+BB)/2,C:(SS-BB)/2,N:JJ+4*x*V/(3*y)}
Qgrad=s.Matrix([(R[1]+R[2]+W*R[5]/(3*y))/2,(R[1]-R[2])/2,R[12]])
zero(P[10,:].xreplace({A:-C}))
zero(P[12,:])
zero(P[5,:]-P[4,:])
Hgrad=s.cancel(R[10].xreplace(change))
Qgrad=simp(Qgrad.xreplace(change))
D0=Qgrad.jacobian((SS,BB,JJ))
zero(Qgrad-D0*s.Matrix([SS,BB,JJ]))
zero(D0-D0.T)
assert set().union(*(u.free_symbols for u in D0)) <= {x,y}
assert s.cancel(D0[0,0]+3*x**2*y**2/2)==0
assert D0[0,1]==D0[0,2]==0
dd=s.factor(D0[1:,1:].det())
assert dd.subs({x:1,y:1})!=0
assert Hgrad.subs(SS,0)==0
print('H=0 Hessian S, B, J',D0)
print('det transverse B,J',dd)
print('H derivative has S factor',s.factor(Hgrad))
print('all remaining gradients vanish at S=B=J=0 by the fifth projection and compensation in classify.py')
