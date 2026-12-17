from z3 import Reals, SolverFor, sat, unsat
from sympy import symbols, Matrix, cancel, I
def chk(label,*cs,want=unsat):
    s=SolverFor('QF_NRA')
    s.add(*cs)
    r=s.check()
    print(label,str(r))
    assert r==want
q,j,k,H,D,L,T,U,V,d,x,a,w=Reals('q j k H D L T U V d x a w')
chk('positive block inverse',k>0,H>0,k*H>j*j,D*(k*H-j*j)==H,D*k<1)
chk('fixed linear derivative source cannot decay',a>0,q>0,j==1+a*q,j*j<1)
chk('negative derivative source at large Q',a>0,q>0,a*q>=2,j==1-a*q,j*j<1)
# A real positive 2 by 2 example with q-scaled kernel diag(1/(1+q)).
# Probe on mixed channel: transfer can vanish though diagonals diverge.
chk('mixed cancellation at a point',q==1,k==1/(q+1),H==k,j==0,k*H>j*j,
    D*(k*H-j*j)==H,d*(k*H-j*j)==-j,D>1,d==0,want=sat)
# D = QD and L = divided slope. Copying the same X means (Dinf-1)=L*T.
chk('1% simultaneous gate incompatible',T>0,L>0,H>0,99*L*T>101*H,
    d>=0,100*d>=99*L,100*d*T<=101*H)
chk('rescaled endpoint matching',L>0,T>0,H>0,w>0,w*T*L==H,
    V==L*T*w,V!=H)
chk('Stieltjes pole split',q>0,T>0,U>0,V>0,w>0,
    D==w/(U+q*V*T/(q+T)),a==U*T/(U+V*T),
    D!=w/(U+V*T)+(w/U-w/(U+V*T))*a/(q+a))
# Direct inversion including imaginary BF, before and after both link eliminations.
p,m,t,u,b,v,g=symbols('p m t u b v g',positive=True)
q=p**2
K=Matrix([[u*b,I*p*g,-u*b,0],[I*p*g,m+v*t,0,-v*t],
          [-u*b,0,b*(q+u),0],[0,-v*t,0,v*(q+t)]])
D=K.inv(method='DM')[0,0]
assert cancel(1/(q*D)-b*u/(q+u)-g**2/(m+v*q*t/(q+t)))==0
R=K.extract([0,2,3],[0,2,3])-K.extract([0,2,3],[1])*K.extract([1],[0,2,3])/(m+v*t)
assert cancel(R[0,0]-u*b-q*g*g/(m+v*t))==0
assert cancel(R[-1,-1]-q*v-v*t*m/(m+v*t))==0
assert cancel(R[0,-1]-I*p*g*v*t/(m+v*t))==0
print('symbolic BF full inverse and local Schur determinants passed')
