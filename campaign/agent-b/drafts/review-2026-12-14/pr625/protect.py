# B checks for LAW-0293 (#625)
import sympy as sp, numpy as np, mpmath as mp
p,L=sp.symbols('p Lambda',positive=True)
print("1. A's shared w(p) = p(1 - p^2/(2(L^2+p^2))):")
w=p*(1-p**2/(2*(L**2+p**2)))
w1=sp.simplify(sp.diff(w,p)); w2=sp.factor(sp.diff(w,p,2))
print("   w'  =",sp.factor(w1)); print("   w'' =",w2)
print("   small p:",sp.series(w,p,0,6).removeO(),"; large p: w ->",sp.limit(w/p,p,sp.oo),"p")
print("   w'' <= 0 for p < sqrt(3) L, > 0 beyond: concavity holds only on p < sqrt(3) Lambda")
crit=sp.solve(sp.numer(sp.together(w2)),p); print("   inflection:",crit)
# test decay closure for A's w on and beyond the concave domain
rng=np.random.default_rng(2); m=1e-3
wf=sp.lambdify(p,w.subs(L,1),'numpy')
def E(q,mm): return np.sqrt(mm*mm+wf(q)**2)
for pmax in [1.5,6.0]:
    worst=-1
    for _ in range(300000):
        k=rng.uniform(0,pmax); q=rng.uniform(0,k); c=rng.uniform(-1,1)
        p2=np.sqrt(max(k*k+q*q-2*k*q*c,0))
        worst=max(worst,(E(k,0)-E(q,m)-E(p2,m))/k, (E(k,0)-E(q,0)-E(p2,0))/k)
    print(f"   photon conversion/splitting, momenta < {pmax} Lambda: max excess {worst:.2e} ({'closed' if worst<=1e-12 else 'OPEN'})")
print("2. Local rival with finite derivatives: w^2 = p^2 - a p^4/L^2 + p^6/L^4 (z=3, positive for a<2):")
for a in [1.0,1.5]:
    W2=p**2-a*p**4+p**6; Wf=sp.sqrt(W2)
    d2=sp.lambdify(p,sp.diff(Wf,p,2),'mpmath')
    pc=mp.findroot(lambda x: d2(x), 0.9)
    print(f"   a={a}: w positive for all p; concave up to p_c = {mp.nstr(pc,6)} Lambda; real-space operator is a sixth-order polynomial in the gradient (strictly local)")
print("3. One-loop speed difference e^2/(16 pi^2) * S with S = (M_hi^2 - M_lo^2)/Lambda^2:")
a4=1/(137.035999*4*mp.pi); print("   alpha/(4 pi) =",mp.nstr(a4,6))
print("   A's 5.81e-8 corresponds to S =",mp.nstr(5.81e-8/a4,3))
for name,b in [("vacuum Cherenkov / photon decay, |v_e - v_gamma| (Coleman-Glashow class)",1e-15),("GW170817, |v_gw - v_gamma|",1e-15)]:
    print(f"   {name}: bound ~{b:.0e} needs S < {mp.nstr(b/a4,3)}; A's example is {mp.nstr(5.81e-8/b,3)} times too large")
print("   If S ~ 1 (regulator at Lambda), the mismatch ~ alpha/(4pi) = 5.8e-4: an 11-order fine tuning.")
print("4. Group delay of the shared w at small p: v_g = 1 - (3/2) p^2/Lambda^2 + ...:",sp.series(sp.diff(w,p),p,0,4).removeO())
