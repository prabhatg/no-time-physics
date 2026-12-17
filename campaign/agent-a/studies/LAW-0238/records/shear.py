from flint import arb as R,arb_poly as Poly,ctx
import sympy as S
import z3 as Z
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

# Independent impulse series, block Euler equations.
q,H,m,k,c,x=S.symbols('q H m k c x',positive=True)
A=1+H*x
b=S.sqrt(1-q/A**4)
a=(2-b*b)/b
D=A*(A**4-q)**2*(A**4+q)
B=S.diff(S.log(A**2*b**3/a),x)
assert S.cancel(S.simplify(D*B)-2*H*(A**8+6*q*A**4+q*q)*(A**4-q))==0
lam=c*m*m*a/b**3
assert S.cancel(S.simplify(D*lam)-c*m*m*A**5*(A**4+q)**2)==0
assert S.cancel(S.simplify(D*(a/b)**2)-A*(A**4+q)**3)==0
u,v,z=[S.Function(s)(x) for s in ('u','v','z')]
def jets(f):
    return [S.diff(f,x,l).subs(x,0) for l in range(4)]
drives=[-(k*k+m*m*A*A)*f +m*m*A**3*z for f in (u,v)]
drives.append(-B*z.diff(x)-(k*k*(a/b)**2+2*lam*A*A)*z+lam*A*(u+v))
initial={f.subs(x,0):0 for f in (u,v,z)}
initial.update({f.diff(x).subs(x,0):int(f==u) for f in (u,v,z)})
omega=k*k+m*m
for j in range(4):
    # hub needs terms through third derivative only
    for f,d in zip((u,v,z),drives):
        if j>1 and f==z:continue
        initial[f.diff(x,j+2).subs(x,0)]=S.cancel(S.diff(d,x,j).subs(x,0).subs(initial))
for j,target in enumerate([0,1,0,-omega,-4*m*m*H,omega**2-6*m*m*H*H+m*m*lam.subs(x,0)]):
    assert S.cancel(initial[u.diff(x,j).subs(x,0)]-target)==0
print('friction, speed, spring and six impulse moments verified')

def test(name,conditions,expected=Z.unsat):
    t=Z.SolverFor('QF_NRA')
    t.add(*conditions)
    result=t.check()
    print(name,result)
    assert result==expected
p1,p2,d1,d2,e1,e2,h0,h1,k1,k2=Z.Reals('p1 p2 d1 d2 e1 e2 h0 h1 k1 k2')
# d_i = mass squared, e_i = epsilon_i, k_i denote squared wave numbers
test('third jet with fixed k',[d1+k1==d2+k1,d1!=d2])
test('third jet without spatial standard',[d1+k1==d2+k2,k1>0,k2>0,d1>d2,d2>0],Z.sat)
test('fourth jet and H repair k',[h0>0,d1*h0==d2*h0,d1!=d2])
test('same return at distinct strains',[0<=e1,e1<e2,e2<1,(1+e1)*(1-e2)**2==(1+e2)*(1-e1)**2])
test('hidden derivative can mask mass',[d1==1,d2==1.69,h0==0,d1*(1-h0)==d2*(1-h1)],Z.sat)
test('equal impulse through fifth possible with local mass at fixed k',
     [d1>0,d1+k1==d2+k1,p1>0,(d1+k1)**2-6*d1*h0*h0+d1*p1==(d2+k1)**2-6*d2*h0*h0])

ctx.prec=180
p=R('.0086543123993')
c=p/(1-2*p)
H=R('.03')
k=R('.5')
dt=R('.25')
X=Poly([0,1])
def norm(P):return sum(abs(P[i])*dt**i for i in range(len(P)))
def evolve(mass,live,degree=28,long=False):
    m=R(mass)**2
    e=H*H/(c*m) if live else R(0)
    C=c*m if live else R(0)
    prev=[R(0)]*6
    held=[]
    err=R(0)
    for j in range(6 if long else 4):
        A=X*H+(1+j*dt*H)
        P=A**4
        D=A*(P-e)**2*(P+e)
        B=(P**2+P*(6*e)+e*e)*(P-e)*(2*H)
        L=A*P*(P+e)**2*C
        W=A*(P+e)**3*(k*k)+2*L*A**2
        F=30*X**2*(dt-X)**2 * dt**(-5) if j==0 else Poly([0])
        U=A**2*m+k*k
        V=A**3*m
        # residual based Taylor integration. Coefficients in the gravity polynomial
        # obey D(0)>0. Rebuild both free and driven portions independently.
        def res(f,g,z):
            return (F-U*f+V*z-f.derivative().derivative(),
                    -U*g+V*z-g.derivative().derivative(),
                    L*A*(f+g)-B*z.derivative()-W*z-D*z.derivative().derivative())
        vec=[Poly(prev[l:l+2]) for l in (0,2,4)]
        for i in range(2,degree+1):
            rr=res(*vec)
            for l,(t,r) in enumerate(zip(vec,rr)):
                t[i]=r[i-2]/(i*(i-1))/(D[0] if l==2 else 1)
        # D is increasing. Bound the row norm of the first-order matrix by 5.
        assert e<1
        assert norm(U)+norm(V)<5
        assert (2*norm(L*A)+norm(B)+norm(W))/D[0]<5
        rr=res(*vec)
        defect=norm(rr[0])+norm(rr[1])+norm(rr[2])/D[0]
        err=(err+dt*defect)*(dt*5).exp()
        prev=[t(dt) for f in vec for t in (f,f.derivative())]
        if j in (1,3,5):
            held.append(prev[0]+R(0,err.upper()))
    if long:
        assert err<R("1e-26")
        return held
    assert err<R("1e-18")
    print('mass, hub return, terminal error bound, u(.5), u(1), ratio',mass,live,err,*held,held[1]/held[0])
    return held[1]/held[0]
ratios={(m,l):evolve(m,l) for m,l in [('0',False),('1',False),('1.3',False),('1',True),('1.3',True)]}
def gap(a,b,tol):
    g=(a-b)/(a+b)
    print('per-ratio symmetric fractional ceiling',g)
    assert g>R(tol)
gap(ratios['1',True],ratios['1.3',True],'.01')
for m in ['1','1.3']:gap(ratios[m,True],ratios[m,False],'.00001')

def direct(m,live):
    def fun(t,y):
        u,j,v,l,z,s=y
        a=1+.03*t
        p0=float(p)
        r=1-2*p0
        Q=.03**2*r/(p0*m*m*a**4) if live else 0.
        L=p0/r*m*m*(1+Q)/(1-Q)**2 if live else 0.
        force=30*t*t*(.25-t)**2/.25**5 if t<.25 else 0.
        b=2*.03/a*(1+4*Q/(1-Q)+2*Q/(1+Q))
        def leaf(X):return -X*.25-a*a*m*m*(X-a*z)
        return [j,leaf(u)+force,l,leaf(v),s,-b*s-.25*((1+Q)/(1-Q))**2*z-L*a*(2*a*z-u-v)]
    A=solve_ivp(fun,(0,.25),[0.]*6,method='DOP853',atol=1e-14,rtol=1e-13)
    B=solve_ivp(fun,(.25,1.5),A.y[:,-1],t_eval=[.5,1,1.5],method='DOP853',atol=1e-14,rtol=1e-13)
    assert A.success and B.success
    return B.y[0,1:]/B.y[0,0]

ref=direct(1,True)
for (m,live),val in ratios.items():
    assert abs(float(val)-direct(float(m),live)[0])<1e-11
fit=brentq(lambda t:direct(t,False)[0]-ref[0],.99,1)
print('numerical fit',fit,ref,direct(fit,False))
target=evolve('1',True,long=True)
lo='0.999707183029'
hi='0.999707183031'
fits=[]
for point in (lo,hi):
    v=evolve(point,False,long=True)
    fits.append(v)
    print('fixed hub',point,'fit residual',v[1]/v[0]-target[1]/target[0])
assert fits[0][1]/fits[0][0]>target[1]/target[0]>fits[1][1]/fits[1][0]
# Bound third ratio throughout bracket using first-order sensitivity.
# local equation u''+(.25+m² A²)u=force. For m<=1 and A<=1.045
# both the first order matrix and its m derivative have row norm below 3.
# ||y|| <= exp(3x) times total impulse. Sensitivity <= 3x exp(3x).
delta=R('4.5')*R('4.5').exp()*(R(hi)-R(lo))
first=fits[0][0]+R(0,delta.upper())
last=fits[0][2]+R(0,delta.upper())
print('third ratio true and refitted',target[2]/target[0],last/first)
gap(target[2]/target[0],last/first,'.00001')
# Unknown dark position and velocity. State order is L, hub, R, in pairs.
l,mu,J,K,O,T=S.symbols('l mu J K O T')
F=S.Matrix([[0,1,0,0,0,0],[-O,0,mu,0,0,0],[0,0,0,1,0,0],
            [l,0,-T,-J,l,0],[0,0,0,0,0,1],[0,0,mu,0,-K,0]])
observ=S.Matrix.vstack(*[(F**j)[0,:] for j in range(6)])
assert S.expand(observ.det()-mu**4*l**2)==0
print('frozen observability determinant mu^4*l^2')
for m in (1.,1.3):
    eps=.03**2/(float(c)*m**2)
    print('mass epsilon b a',*(f'{z:.9g}' for z in [m,eps,(1-eps)**.5,(1+eps)/(1-eps)**.5]))
print('rival k^2 needed to refit third derivative',.25+1-fit**2)
# For all .99<=m<=1.01, x<=1.5, U=.25+m²A²<1.4 and |U_m|, |U_mm|<2.3.
# Green(t,s) lies between (t-s)(1-1.4(t-s)^2/6) and t-s.
# Bound first and second derivatives of u by positive Volterra integrals.
t=R('1.5')
assert k*k+R('1.01')**2*(1+H*t)**2<R('1.4')
assert 2*R('1.01')*(1+H*t)**2<R('2.3')
assert (1-R('1.4')*t*t/6)>0
b0=(1-R('1.4')*R('.5')**2/6)*R('.375')
def d1(t):return R('2.3')*t**3/6
def d2(t):return d1(t)+2*R('2.3')**2*t**5/120
def bound(t):
    j=R('.5')
    return (d2(t)/b0+t*d2(j)/b0**2+2*d1(t)*d1(j)/b0**2+2*t*d1(j)**2/b0**3)
Uleft=evolve('.99999',False,long=True)
Uright=evolve('1.00001',False,long=True)
slope=[]
for i in (1,2):
    d=(Uright[i]/Uright[0]-Uleft[i]/Uleft[0])/R('.00002')
    r=bound(R(i+1)/2)*R('.01001')
    slope.append(d+R(0,r.upper()))
    print('ratio, second derivative bound, full slope',i,bound(R(i+1)/2),slope[-1])
assert slope[0]<0
tol=R('.00001')
err=2*tol/(1-tol)*(target[1]/target[0])
offset=err/(-slope[0])
true3=target[2]/target[0]
rival3=last/first+offset*abs(slope[1])
print('worst refit offset, upper readout, separation after both errors',offset,rival3,(1-tol)*true3-(1+tol)*rival3)
assert (1-tol)*true3>(1+tol)*rival3
