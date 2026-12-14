"""Exact nonlinear controls, pulse collision equations and independent geometry."""
import sympy as s
from csv import writer
from itertools import product
R=s.Rational
X,d=s.symbols('X d', positive=True)
Y=X-R(1,2)+d
# formula on active side
P=X+3*Y**4/(4*d**2*(16-3*d))
Q=X+72*(X-R(1,4))**4*(X-R(1,2))**2
def roll(P):
    v=P.diff(X); w=v.diff(X)
    return [s.factor(t.subs(X,R(1,2))) for t in (P,v,w,2*X*v-P,v/(v+2*X*w))]
assert roll(Q)==[R(1,2),1,R(9,16),R(1,2),R(16,25)]
assert roll(P)[-1]==R(16,25)
with open('rolling.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['family','width','pressure','derivative','curvature','energy','speed_squared','energy_excess'])
    for j in [R(1,4),R(1,100),R(1,10000),R(1,10**9)]:
        m=roll(P.subs(d,j));wr.writerow(['convex',j,*m,float(m[-2]-R(1,2))])
    wr.writerow(['stress_match','local',*roll(Q),0])
print('P(X)',roll(P),roll(Q))
# Inverse Jacobian and divergence in smooth interiors, p=kfg
f,g,k,F2,G2=s.symbols('f g k F2 G2',real=True)
p=k*f*g
J=s.Matrix([[1,k*g*g],[k*f*f,1]])
U,V=map(s.factor,(s.Matrix([[f,g]])*J.inv()))
assert s.simplify(U-f/(1+p))==s.simplify(V-g/(1+p))==0
PX=(1+p)/(1-p)
assert s.factor((1-4*k*U*V)*PX**2)==1
def der(t,j):
    return t.diff(f)*F2*J.inv()[0,j]+t.diff(g)*G2*J.inv()[1,j]
assert s.factor(der(PX*V,0)+der(PX*U,1))==0
# Pull back conserved current one-form. Exact weak law at the kinks.
form=(s.Matrix([[-PX*U,PX*V]])*J).applyfunc(s.factor)
assert form==s.Matrix([[-f,g]])
# T00 dx - T01 dt with metric (+,-), pulled back on solution
den=(1-p)/(1+p)
L=4*U*V/(1+den)
E=PX*(U+V)**2-L; M=-PX*(U+V)*(U-V); T=PX*(U-V)**2+L
for a,b,target in [(E,M,(f**2,-g**2)),(M,T,(-f**2,-g**2))]:
    cur=s.Matrix([[(a-b)/2,(-a-b)/2]])*J
    assert cur.applyfunc(s.factor)==s.Matrix([target])
print('inverse map, weak scalar, energy and momentum currents verified')
# geometry of weak triangular packets with constant squared slopes
def mapUV(s0,r0,s1,r1,wf,wg,ef,eg,k):
    return (s1+k*eg*(r1-r0)/wg,r1+k*ef*(s1-s0)/wf)
def collision(L,df,dg,ef,eg,k,pump=False):
    wf=5 if ef==1 else 2;wg=5 if eg==1 else 2
    s0,r0=(4 if pump else L+df),dg
    jac=1-k*k*(ef/wf)*(eg/wg)
    assert jac>0
    uv=[mapUV(s0,r0,s0+R(j,2)*wf,r0+R(i,2)*wg,wf,wg,ef,eg,k) for j,i in product(range(3),repeat=2)]
    pos=[(u-v)/2 for u,v in uv]
    assert min(pos)>0 and max(pos)<L
    # propagate leading characteristics from far edge of interaction
    left=uv[2][0];right=L+uv[6][1]
    assert left==s0+k*eg and right==L+r0+k*ef
    assert (left-s0)*ef==(right-L-r0)*eg
    return jac,min(pos),max(pos),left,right
with open('collision.csv','w') as out:
    wr=writer(out,lineterminator='\n');wr.writerow(['test','k','F_energy','G_energy','dF','dG','jac','xmin','xmax','left_exit','right_exit','lead_of_stronger'])
    for k in [R(0),R(1),R(4,3),R(2)]:
        for left,df in product([0,1],repeat=2):
            ef,eg=(R(1),R(1,4)) if left else (R(1,4),R(1))
            z=collision(12,df,1-df,ef,eg,k)
            lead=(z[-1]-z[-2])*(2*left-1)
            wr.writerow(['reciprocal',k,ef,eg,df,1-df,*z,lead])
            assert lead==k*R(3,4)+(1-2*df)*(2*left-1)
        for L,dg in product([10,12],[0,1]):
            z=collision(L,0,dg,R(1),R(1,4),k,True)
            wr.writerow(['pump'+str(L),k,1,'1/4','NA',dg,*z,'NA'])
print('32 two-packet cases passed')
