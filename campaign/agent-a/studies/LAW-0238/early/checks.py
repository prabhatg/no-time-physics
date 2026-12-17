import sympy as s
import z3 as z
A,B,c=s.symbols('A B c')
C=1-2*A+B
L=A-B
y,n,rho,X,D=s.symbols('y n rho X D')
def U(d,A,B):return 3*d+3*A*d*d+B*d**3
def J(d,A,B):return 1+2*A*d+B*d*d
def V(t,d,A,B):return U(d,A,B)+(t-d)*J(d,A,B)
def zero(e):
    assert s.cancel(e)==0
f=U(y-1,1-A,C)
g=-U(1/y-1,A,B)
j=J(1/y-1,A,B)
W=j+(1/n-1/y)*(A+B*(1/y-1))
r=n/y
zero(f-(C*(y**3-1)+3*L*(y*y-1)+3*B*(y-1)))
zero(g-(3*C*(1-1/y)+3*L*(1-1/y**2)+B*(1-1/y**3)))
zero(j-C-2*L/y-B/y**2)
zero(r*W-r*C-(1+r)*L/y-B/y**2)
d0=(f-3*V(n-1,y-1,1-A,C))/2
zero(d0+f-3*y**3*j*(1-r)/2)
zero(s.diff(f,y)-3*y*y*j)
zero(s.diff(d0,n)+3*y*y*j/2)
zero(s.diff(d0,y)-3*y*y*(j-2*r*W)/2)
Xi=rho-g
Di=(Xi+rho-3*V(1/n-1,1/y-1,A,B))/2
E=2*W*(Xi-X/y**2)-2*j*(Di-D/(n*y))
zero((2*y*n*Di-2*D).subs(rho,X/y**2+g)-(r*(2*X+4*y*y*g+3*y*j)-3*y*j-2*D))
# Hold proper stress and hub fixed for diagonal contributions.
def shell(e):
    return e.subs(rho,X/y**2+g).subs(D,(r*(2*X+4*y*y*g+3*y*j)-3*y*j)/2)
zero(shell(-n*y**3*s.diff(E,n)-y*j*X*(3*y*j/X+2*D/X)/r))
zero(shell(-n*y**3*s.diff(E,y)/3-y*j*X*((y*j/X)*(4*r*W/j-r)-4*r*W/(3*j)+2*D/(3*X))))
# Off-diagonals via differentiated hub contributions.
v,l=s.symbols('v l')
k=j.subs(y,v)
Uj=W.subs({y:v,n:l})
zero(-n*y**3*s.diff(E,D)*s.diff(d0,n).subs({y:v,n:l})-3*y*y*v*v*j*k)
zero(-n*y**3*(s.diff(E,X)*s.diff(f,y).subs(y,v)+s.diff(E,D)*s.diff(d0,y).subs({y:v,n:l}))/3-y*y*v*v*j*k*(2*r*W/j+2*l*Uj/(v*k)-1))
print('hub, lapse, diagonal and crossed matrix formulae exact')
def rule(label,*conds):
    sol=z.SolverFor('QF_NRA')
    sol.add(*conds)
    sol.set(timeout=10000)
    status=sol.check()
    print(label,status)
    if status==z.sat:print(sol.model())
    assert status==z.unsat
d,r,R,F,V,q,b,t=z.Reals('d r R F V q b t')
rule('limiting closure',2*(d+1)==3*(1-d),5*d!=1)
rule('empty-leaf lapse',5*d==1,r*(2-4+3)==2*d+3,5*r!=17)
rule('equal-asymptotic K sign',t>0,b>=0,2*t+3*b<=0)
rule('empty-asymptotic G sign',t>0,b>=0, -3*t/5-b/5>=0)
# If d too low or too high, bound each r and apply closure.
leaf=[r>0, R>0, R<=.01,F>=-.01,F<=.01,r*(2+4*F+3*R)==2*d+3*R]
weight=[q>=.99,q<=1.01]
rule('low d implies small individual r',*leaf,d<=.18,r>=.20)
rule('low d contradicts closure',*weight,d<=.18,2*(1+d)>=3*q*.80)
rule('high d implies large individual r',*leaf,d>=.22,r<=.21)
rule('high d contradicts closure',*weight,d>=.22,2*(1+d)<=3*q*.79)
window=leaf+[d>.18,d<.22,V>=r-.01,V<=r+.01]
rule('r bounds',*window,z.Or(r<=.17,r>=.24))
rule('V bounds',*window,z.Or(V<=.16,V>=.25))
rule('positive K diagonal',*window,3*R+2*d<=0)
rule('G diagonal margin',*window,R*(4*V-r)-4*V/3+2*d/3>=-.05)
# Quadratic form of rank terms: b=sum q_i z_i, t=sum q_i (V_i−.2) z_i.
# For ||z||=1, t²≤1.01*.05². 4bt−.2 b² ≤20t² may exceed .05 slightly.
rule('sharper G diagonal margin',*window,R*(4*V-r)-4*V/3+2*d/3>=-.055)
rule('combined G negative',t*t<=1.01*.05*.05,4*b*t-.2*b*b>=.055)
