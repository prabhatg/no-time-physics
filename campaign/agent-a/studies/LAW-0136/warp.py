"""Parallel D3 positive control. Exact Hessians, series and color counting."""
import sympy as s
T,H,X,B,w,K,r,q,a,N,m,gs,ap=s.symbols('T H X B w K r q a N m gs ap',positive=True)
S,P,Y,t=s.symbols('S P Y t')
def check(label,f):
    assert s.simplify(f)==0,(label,s.factor(f))
    print(label,'ok')
U=-K*s.sqrt(1-2*S/K-P**2/K**2)
L=U+K-T
vac={S:0,P:0}
check('reference',L.subs(vac)+T)
def mag(f):return s.factor(f.subs({S:-X/2,P:0}))
rho=-mag(U)
p=mag(U+X*U.diff(S))
for label,f in [('y',1-X*mag(U.diff(S,2)/U.diff(S))),
                ('z',1/(1+X*mag(U.diff(P,2)/U.diff(S)))),
                ('pressure',p.diff(X)/rho.diff(X)),
                ('normal',-p/rho)]:
    check(label,f-K/(K+X))
check('shifted product',rho*p+K**2)
print('incorrect unshifted ratio at T=2 K=1 X=3',
      (-p+T-K).subs({T:2,K:1,X:3})/(rho+T-K).subs({T:2,K:1,X:3}))
# One transverse displacement of physical size Y. Covector (w,1,0,0).
v=s.Matrix([w,1,0,0])
M=s.diag(-1,1,1,1)
M[1,2]=B/s.sqrt(K)
M[2,1]=-M[1,2]
density=-K*s.sqrt(-(M+H*Y**2*v*v.T).det())
hess=density.diff(Y,2).subs(Y,0)
check('tilt cone',hess-K*H*s.sqrt(1+B**2/K)*(w**2-K/(K+B**2)))
check('kinetic',hess.subs({B:0,K:T/H})-T*(w**2-1))
check('radial variation',s.series(mag(L).diff(K),X,0,3).removeO()+X**2/(8*K**2))
inc=s.simplify(4*s.pi*gs*N*ap**2/(2*s.pi*ap*m)**4 * (2*s.pi)**3*gs*ap**2)
check('warp increment',inc-8*N*(gs/2)**2/m**4)
kap=8*N*a**2/m**4
D=s.expand(s.series(L.subs({S:t*S,P:t*P}),t,0,5).removeO().subs(K,1/kap))
for i,f in [(2,4*N*a**2/m**4),(3,32*N**2*a**4/m**8)]:
    check('order '+str(2*i),D.coeff(t,i)-f*S**(i-2)*(S**2+P**2))
check('BI octic',D.coeff(t,4)-kap**3*(5*S**4+6*S**2*P**2+P**4)/8)
ratio=s.cancel(8*N*a**2*(4*s.pi*a)**2/m**12/kap**3)
check('color at fixed charge',4*ratio.subs(N,2*N)-ratio)
check('color at fixed lambda',ratio.subs({N:2*N,a:a/2})-ratio)
print('amplitude ratio',ratio,'BI 5:6:1 vs W 1:2:1')
