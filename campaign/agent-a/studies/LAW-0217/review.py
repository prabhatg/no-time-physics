from sympy import Matrix, diag, symbols, simplify
import z3 as z
# null directions for four far Poisson patches
H=diag(1,-1,-1,-1)
D=Matrix([[1,1,0,0],[1,-1,0,0],[1,0,1,0],[1,0,0,1]])
assert all((D*H*D.T)[i,i]==0 for i in range(4)) and abs(D.det())==2
print('center normalized absolute determinant',abs(D.det()))
# Lift coordinates B C t x y z. Two middle points of an equal diamond.
G=diag(1,1,1,-1,-1,-1)
G[0,0]=G[1,1]=0
G[0,1]=G[1,0]=1
L=Matrix([[1,0,0,0,0,0],[0,-1,0,0,0,0],[0,0,1,1,0,0],[0,0,1,0,1,0]])
assert L*G*L.T==Matrix([[0,-1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,1,0]])
print('diamond Gram',L*G*L.T)
# 3-hop derivative and conditional reference density
a,b,c,d=symbols('a b c d',positive=True)
V=Matrix([2/(a*c),2/(b*d),6/(a*d)])
J=V.jacobian([c,d,b]).det()
assert simplify(J**2-(V[0]*V[1]*V[2]/(b*c*d))**2)==0
print('absolute Jacobian',J)
# explicit continuous family inversion, three shell constraints
a,b,c,d,A,B,C=z.Reals('a b c d A B C')
s=z.Solver()
s.add(a>0,b>0,c>0,d>0,A>0,B>0,C>A+B,a*c*A==2,a*d*C==6,b*d*B==2,3*b*B!=a*C)
assert s.check()==z.unsat
print('ratio inversion counterexample',s.check())
# cross checks of arm amplitude and common input loss
r,t,q=z.Reals('r t q')
s=z.Solver()
s.add((r*r+t*t+2*q*r*t)+(r*r+t*t-2*q*r*t)!=2*(r*r+t*t))
assert s.check()==z.unsat
print('two-port balance counterexample',s.check())
