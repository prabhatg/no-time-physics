"""Agent B, LAW-0213 review. Independent check of A's ratio-minimizing selector (optimization.md) from A's row table
only (rows_b.py loader, unchanged since the LAW-0211 review). Edges solve Phi(u)=K(u,Q)+L[u+w(g-r(u))]=0 with A's
(w,g,L,Q); F=1 on [a,u]. Then check the two budgets, compute rho, k_c=.0652 rho^(1/4)/M_P, the paired crossing k_g of
the same filter and R=k_c/k_g. Then perturb: random small feasible changes of the edges (budgets restored by moving
two edges) must not lower R."""
import sys, random
from rows_b import *
B,P,Z,MP=consts['B'],consts['P'],consts['Z'],consts['MP']
stb={r[0]:r for r in st}
pairs=[(a,c,d,stb[a][2],stb[a][3]) for a,u,c,d in cur]
w,g,L,Q0=[mp.mpf(x) for x in ('5.715642471976','15.72814616482','.029603712803','.00378296174683')]
def JT(t,a,c,d,h,j):
    b=mp.sqrt(1-a/t); return c*b+d*b**3, h*b**3+j*b**5
K=lambda t,Q:12*Q**2/((t+Q)*(t+4*Q))
def edge(a,c,d,h,j):
    Phi=lambda t:(lambda J,T: K(t,Q0)+L*(t+w*(g-J/(t*T))))(*JT(t,a,c,d,h,j))
    lo,hi=a*(1+mp.mpf('1e-25')),a+100
    for _ in range(250):
        m=(lo+hi)/2
        if Phi(m)<0: lo=m
        else: hi=m
    return lo
def integ(fun,a,u):
    # t=a+e^s: resolves the 1/t charge integrand of the near-massless rows (a ~ 1e-40) as well as the heavy rows
    top=mp.log(u-a); la=mp.log(a)
    pts=sorted(set([top-120,la-12,la-3,la,la+3,la+12,top-8,top-2,top]))
    pts=[x for x in pts if top-120<=x<=top]
    return mp.quad(lambda s_: fun(a+mp.e**s_)*mp.e**s_, pts)
def stats(edges):
    sh=P; ch=0; rho=P/2
    for (a,c,d,h,j),u in zip(pairs,edges):
        sh+=integ(lambda t:JT(t,a,c,d,h,j)[1],a,u)
        ch+=integ(lambda t:(lambda J,T:J/t)(*JT(t,a,c,d,h,j)),a,u)
        rho+=integ(lambda t:t*JT(t,a,c,d,h,j)[1],a,u)
    return sh,ch,rho
def kg(edges):
    def rd(Q):
        s=P*mp.quad(lambda t:K(t,Q),[0,1])
        s+=sum(integ(lambda t:K(t,Q)*JT(t,a,c,d,h,j)[1],a,u) for (a,c,d,h,j),u in zip(pairs,edges))
        return s-B/20
    return mp.sqrt(mp.findroot(rd,Q0))/MP
def ratio(edges):
    sh,ch,rho=stats(edges); kc=mp.mpf('0.0652038379215')*rho**mp.mpf('0.25')/MP; k=kg(edges)
    return sh,ch,rho,kc,k,kc/k
if __name__=="__main__":
    mp.mp.dps=20
    E=[edge(*p) for p in pairs]
    sh,ch,rho,kc,k,R=ratio(E)
    print("shear-B", mp.nstr(sh-B,5), " charge-Z", mp.nstr(ch-Z,5))
    print("rho", mp.nstr(rho,13), "(A 1.478778036760)  k_c", mp.nstr(kc,12), "(A .132568928067)  k_g", mp.nstr(k,12), "(A .113398892321)")
    print("R", mp.nstr(R,13), "(A 1.169049585533)")
    # perturbation test: move three random edges by +/-0.01% of their width, then restore shear and charge exactly by
    # moving the edges of rows 2 and 3 (damped Newton); keep only points whose budgets close to 1e-12.
    random.seed(1); idx=list(range(4,len(E)))
    def fix(Ep,i=2,j=3):
        for _ in range(30):
            sh,ch,_=stats(Ep)
            if abs(sh-B)<1e-13 and abs(ch-Z)<1e-11: return Ep,True
            hh=mp.mpf('1e-10'); out=[]
            for k_ in (i,j):
                Eq=list(Ep); Eq[k_]+=hh; s2,c2,_=stats(Eq); out.append(((s2-sh)/hh,(c2-ch)/hh))
            Jm=mp.matrix([[out[0][0],out[1][0]],[out[0][1],out[1][1]]])
            dx=mp.lu_solve(Jm,mp.matrix([B-sh,Z-ch])); lam=1
            while lam>1e-4:
                Eq=list(Ep); Eq[i]+=lam*dx[0]; Eq[j]+=lam*dx[1]
                if Eq[i]<=pairs[i][0] or Eq[j]<=pairs[j][0]: lam/=2; continue
                s2,c2,_=stats(Eq)
                if abs(s2-B)+abs(c2-Z)/100<abs(sh-B)+abs(ch-Z)/100: break
                lam/=2
            Ep=Eq
        return Ep,False
    base_sh,base_ch,_=stats(E); E,ok=fix(list(E)); R=ratio(E)[5]
    print("optimum re-closed to exact budgets:",ok," R*", mp.nstr(R,13))
    out=[]
    for trial in range(8):
        Ep=list(E)
        for k_ in random.sample(idx,3): Ep[k_]+=random.choice([-1,1])*mp.mpf('1e-4')*(E[k_]-pairs[k_][0])
        Ep,ok=fix(Ep)
        out.append((mp.nstr(ratio(Ep)[5]-R,3),ok))
    print("perturbation R-R* with budgets closed (should be >= 0):", out)
