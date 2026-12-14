"""Agent B: independent numerical rebuild of A's PR #334 seventh-order family test (chart 17-1).
Shares only A's homogeneous tables (cubic, full.dat, R5-R7.dat), which Agent B cross-checked against
its own streamed cochain rows (xcheck7.py, xcheck5.py). Everything else (lifts, pivots, sixth-order
solution, seventh projection, freedom tests) is rebuilt here from the formulas printed in gradient.md /
discriminant.md, at a rational-root point so no theta enters.
Point: x=y=1, r=2, v=3, W=3/23, k=4, u8=-1, u0=1/2, u6=1/5  ->  p0=27/4, root z=-3/2."""
import sympy as s, random, sys
from functools import lru_cache
R=s.Rational
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def rnd(): return R(random.randint(-9,9),random.randint(1,5))
X=s.symbols('s0:26')
pc=s.zeros(26,1)
for line in open('cubic0111.csv'):
    i,j,k,l,c=map(R,line.split()); pc[i]+=c*X[j]*X[k]*X[l]
cs=s.symbols('u0 u6 u8 W r k x v y')
u0,u6,u8,W,r,k,x,v,y=cs
asym=s.zeros(26,1)
for sl,e in {0:u0,6:u6,8:u8,10:-u8,11:W,9:-W,12:r,14:k,16:x,18:v,20:4*x*v/(3*y),21:3*y,24:y}.items(): asym[sl]=e
pt={u0:R(1,2),u6:R(1,5),u8:-1,W:R(3,23),r:2,k:4,x:1,v:3,y:1}
U=asym.jacobian(cs).subs(pt)
av=list(asym.subs(pt))
assert all(e==0 for e in pc.subs(dict(zip(X,av)))), 'p(a) != 0'
J=pc.jacobian(X).subs(dict(zip(X,av)))
Piv=[1,3,5,7,9,13,15,19,22,23,25]; free=[n for n in range(26) if n not in Piv]
Dm=J.extract(Piv,Piv); print('det pivot minor',Dm.det(),' A: -44000 x^10 y^12 =',-44000)
I=s.eye(26)[:,Piv]; L=I*Dm.inv()*I.T
K=(s.eye(26)-L*J)[:,free]; assert J*K==s.zeros(26,15) and J.rank()==11
assert J*U==s.zeros(26,9)
def coord(u):
    t=list(u); t[9]+=u[11]; t[10]+=u[8]; t[21]-=3*u[24]; return t
TAB={n:[(int(l.split()[0]),tuple(map(int,l.split()[1:-1])),R(l.split()[-1])) for l in open({3:'cubic0111.csv',4:'full.dat'}.get(n,f'R{n}.dat'))] for n in (3,4,5,6,7)}
def coeff(n,j,vecs):
    vv=[av]+[list(q) for q in vecs]
    if n>=5: vv=list(map(coord,vv))
    @lru_cache(None)
    def entry(m,t):
        if not m: return int(t==0)
        return sum(vv[l][m[0]]*entry(m[1:],t-l) for l in range(min(t+1,len(vv))) if vv[l][m[0]])
    out=[R(0)]*26
    for i,m,cf in TAB[n]:
        val=entry(m,j-n)
        if val: out[i]+=cf/(1 if n==3 else 12**n)*val
    return s.Matrix(out)
def residual(j,vecs):
    return sum((coeff(n,j,vecs) for n in range(4,j+1)),s.zeros(26,1))-coeff(3,j,vecs)
xv,yv,rv,vv_,Wv,kv,u8v,u6v=1,1,2,3,R(3,23),4,-1,R(1,5)
p0=R(23,18)*Wv*rv*vv_/yv**3-R(1,4)*(R(rv,xv)-R(u8v,yv))**2+R(kv**2,2*yv**2)
z=R(-3,2); assert z**3+p0*z+R(27,2)==0; print('p0',p0,'root z',z)
def build(flats,mu,e,lam):
    f=flats
    B=-yv*u6v; J0=-R(17,2)*yv*u6v
    S=R(2,3)*yv**2*(z**2+p0)-kv**2
    H=xv*yv*z+R(7*rv*yv-xv*u8v,2)
    N=J0+R(4,3)/yv*(vv_*f[6]+xv*f[7]-xv*vv_*f[8]/yv)
    h=s.Matrix([f[0],(S+B)/2,(S-B)/2,f[1],f[2]+Wv*S/(6*yv)+(9*Wv*kv**2*yv-80*xv**2*vv_**2)/(54*yv**2),-f[2],f[3],f[4],f[5],f[6],H,f[7],N,3*f[8],f[8]])
    F4=coeff(4,4,[])
    b=L*F4+K*h; assert J*b==F4
    Q=residual(5,[b]); assert K.T*Q==s.zeros(15,1),'order-5 projection'
    c=L*Q
    if lam is not None:   # extra third addition along D = K dh/dparams  (13 directions)
        dh=s.zeros(15,1)
        dh[0]=lam[0]; dh[3]=lam[1]; dh[4]=lam[2]; dh[5]=-lam[2]; dh[6]=lam[3]; dh[7]=lam[4]; dh[8]=lam[5]; dh[9]=lam[6]; dh[11]=lam[7]; dh[14]=lam[8]; dh[13]=3*lam[8]
        dS,dB,dN,dH=lam[9],lam[10],lam[11],lam[12]
        dh[1]+= (dS+dB)/2; dh[2]+=(dS-dB)/2; dh[4]+=Wv*dS/(6*yv); dh[10]+=dH; dh[12]+=dN
        c=c+K*dh
    r6=residual(6,[b,c]); g=K.T*r6
    adj=-(K[:,13]*g[4]+K[:,4]*g[13])/(2*xv*xv*yv)
    cfix=c+adj
    r6=residual(6,[b,cfix]); g=K.T*r6
    d4=L*r6+K*s.Matrix(mu)
    assert J*(L*r6)==r6
    r7=residual(7,[b,cfix,d4,s.Matrix(e)])
    return g,U.T*r7,r7
zero15=[0]*15
g,M,r7=build([0]*9,zero15,[0]*26,None)
print('K^T r6 after A sixth-order solution (all 15 rows):',list(g))
print('M = U^T R7 (u0,u6,u8,W,r,k,x,v,y):',list(M))
print('v M_v - W M_W =',vv_*M[7]-Wv*M[3],'  A predicts -8 r x^4 v^3/27 =',R(-8,27)*rv*xv**4*vv_**3)
# compare with A's potential P = x^2 y^6 F(z)/3, z held fixed
P_=None
xs,ys,rs,vs,Ws,ks,u8s,u6s,zs=s.symbols('xs ys rs vs Ws ks u8s u6s zs')
p0s=R(23,18)*Ws*rs*vs/ys**3-R(1,4)*(rs/xs-u8s/ys)**2+ks**2/(2*ys**2)
Cs=p0s**2-16*Ws*xs*vs/ys**3-R(8,27)*(rs/xs)*(xs*vs/ys**2)**3+21*rs/xs-6*ks/ys-27*u8s/ys-R(54,5)*(u6s/ys)**2
Ps=xs**2*ys**6*(zs**4+2*p0s*zs**2+54*zs+Cs)/3
vals={xs:xv,ys:yv,rs:rv,vs:vv_,Ws:Wv,ks:kv,u8s:u8v,u6s:u6v,zs:z}
grad=[0]+[Ps.diff(q).subs(vals) for q in (u6s,u8s,Ws,rs,ks,xs,vs,ys)]
print('M - dP (fixed z):',[M[i]-grad[i] for i in range(9)])
print('<a,R7> =',(s.Matrix(av).T*r7)[0],' 8P =',8*Ps.subs(vals))
# freedom tests: random flats (other jets on the same root), random fourth kernel addition mu,
# random fifth addition e, random third addition along D.  M must be unchanged only for mu,e,lam;
# flats change the jet but M must still satisfy the identity and match dP (P has no flat dependence).
for trial in range(2):
    fl=[rnd() for _ in range(9)]; mu=[rnd() for _ in range(15)]; e=[rnd() for _ in range(26)]; lam=[rnd() for _ in range(13)]
    g2,M2,_=build(fl,mu,e,lam)
    print('trial',trial,'K^T r6 zero:',all(q==0 for q in g2),' M unchanged:',M2==M)
