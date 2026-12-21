# Agent B independent checks of LAW-0378
import sympy as sp, itertools, random
# 1 unimodular FRW sign: Friedmann 3H^2 = 8piG rho + Lambda, acceleration -2H' - 3H^2 = 8piG p - Lambda
G,H,rho,p,rhod,Ld,Lam=sp.symbols('G H rho p rhodot Lambdadot Lambda')
Hd=sp.solve(sp.Eq(-2*sp.Symbol('Hd')-3*H**2,8*sp.pi*G*p-Lam),sp.Symbol('Hd'))[0].subs(Lam,3*H**2-8*sp.pi*G*rho)
Ldot=sp.solve(sp.Eq(6*H*Hd,8*sp.pi*G*rhod+Ld),Ld)[0]
Q=rhod+3*H*(rho+p)
print("1 H' =",sp.simplify(Hd),"; Lambda' =",sp.factor(Ldot),"; equals -8 pi G Q:",sp.simplify(Ldot+8*sp.pi*G*Q)==0,"-> heating (Q>0) lowers Lambda")
# 2 cyclic identity: quartic moments invariant under 120-degree rotation of (U, V/sqrt3) are isotropic
x,y,z=sp.symbols('x y z'); U=x-y; V=x+y-2*z
cyc=lambda f: f.subs({x:y,y:z,z:x},simultaneous=True)
diff=sp.expand(U**4-U**2*V**2); orbit=sp.expand(diff+cyc(diff)+cyc(cyc(diff)))
print("2 sum over cyclic orbit of U^4 - U^2 V^2 =",orbit,"(identically zero => E[U^4]=E[U^2V^2] for any cyclically invariant law)")
# random non-cyclic law violates it, random cyclic law satisfies it
random.seed(3); pts=[(random.gauss(0,1),random.expovariate(1),random.uniform(-1,2)) for _ in range(5)]
def mom(sample):
    return sum(float((U**4-U**2*V**2).subs({x:a_,y:b_,z:c_})) for a_,b_,c_ in sample)/len(sample)
cs=[q for P in pts for q in (P,(P[1],P[2],P[0]),(P[2],P[0],P[1]))]
print("2 cyclic-symmetrized sample: %.3e ; unsymmetrized: %.3f"%(mom(cs),mom(pts)))
# 3 three-photon counts
eta=[sp.Rational(3,4),sp.Rational(4,5),sp.Rational(17,20)]
e210=sum(eta[i]**2*eta[j] for i in range(3) for j in range(3) if i!=j)/6
EH=sp.sqrt(3)/12; N=100000
print("3 route-averaged efficiency for 210 patterns:",e210,"; signed sum %.1f"%float(N*EH*e210))
var=sp.Rational(2,3)*e210-(EH*e210)**2
print("3 single-setting standard error %.2f"%float(sp.sqrt(N*var)))
