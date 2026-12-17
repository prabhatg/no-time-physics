"""Generalize the vacuum tide of LAW-0237 to a smooth density and radial motion."""
import sympy as s
import z3 as z
A,B,t,r,d,j,f=s.symbols('A B t r d j f',real=True)
L=s.Matrix([[t,s.I*j,0,0],[s.I*j,r,0,0],[0,0,d,0],[0,0,0,d]])
D=s.zeros(4)
E=0
for i in range(4):
    for k in range(1,4):
        if k==i:continue
        axes=[q for q in range(4) if q not in (i,k)]
        M=L.extract(axes,axes)
        u=(3*f-2 if k==1 else 1)*(1 if i==0 else -1)
        E+=u*(1+A*s.trace(M)+B*M.det())
        H=A*s.eye(2)+B*M.adjugate()
        for a,x in enumerate(axes):
            for b,y in enumerate(axes):
                D[x,y]+=u*H[a,b]/4
J=1+2*A*d+B*d*d
X,Y=A+B*d,A+B*t
W=J+(t-d)*X
h=d-t
c=-B
for val in [E-3*f*(J-2*W)-2*c*(j*j-h*(r-d)),
            2*D[0,0]+3*f*X+B*(r-d),2*D[1,1]+Y-X,
            4*D[2,2]-(1-3*f)*(Y-X)-B*(r-d),D[3,3]-D[2,2],
            2*D[0,1]-s.I*B*j,s.trace(D)+3*f*Y/2]:
    assert s.expand(val)==0,val
print('cold density, radial tilt, equation, all axial Hessians and trace verified')
for aa,bb,dd,tt in [(1,-1,-s.Rational(1,100),None),(s.Rational(1,4),-4,-s.Rational(1,4),-s.Rational(1,2)),(1,0,0,-s.Rational(1,2))]:
    q={A:aa,B:bb,d:dd,r:dd,j:0}
    if tt is None:tt=dd-J.subs(q)/(2*X.subs(q))
    q[t]=tt
    assert s.simplify(E.subs(q))==0
    print('A B a b',aa,bb,float(tt+1),float(dd+1))
    for v in [1,s.Rational(1,3),s.Rational(1,5),0]:
        m=D.subs(q).subs(f,v)
        print('f, Dtt Drr Daa',v,*[round(float(m[p,p]),9) for p in range(3)])
        assert s.sign(m[2,2])==s.sign((1-3*v)*(-bb))
u,X,J,h,P,L,slope=z.Reals('u X J h P L slope')
def check(name,*args,expected=z.unsat):
    q=z.SolverFor('QF_NRA')
    q.add(*args)
    r=q.check()
    print(name,r)
    assert r==expected
# A=1, B=-1, P=s-d, L=tilt
E=3*u*(2*h*X-J)+2*(L*L-h*P)
ang=(1-3*u)*h-P
base=[X>=.9,X<=1.1,J==2-X*X,u>=.05,u<=.07,h>=0,ang<=0,E==0]
check('fixed tilt lower margin',*base,L*L<=.04)
check('static root through one-third',3*u<1,h>0,P==0,ang<=0)
check('moving regular point',*base,X==1,u==.06,h==.1,P==.1,L>0,P<3*u*X,expected=z.sat)
check('vacuum exception',X==J,J==1,h==0,u==0,P==L,L==0,E==0,ang<=0,expected=z.sat)
check('conformal angular degeneracy',*base,h==0,L==0)
check('critical radial balance',u>=0,X>0,h>0,P<3*u*X,ang<=0,3*u*(X+h)<=h)
check('short signed drift',slope>=.2,u>=1,h>=.9,h+slope*u<1.1)
check('both packet errors below threshold',u>=200000,60*u*u-210*u*u/4-530*260000000<=0)
check('small packet localization control',u==10000,60*u*u-210*u*u/4-530*260000000<0,expected=z.sat)
check('both source limits at high end',u>=200000,110*1.03*u*u-140*4*u*u>=0)
