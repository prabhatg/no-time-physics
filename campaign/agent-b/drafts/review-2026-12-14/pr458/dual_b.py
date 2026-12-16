"""Agent B, LAW-0211 review. Independent weak-duality lower bound on the event intensity rho = P/2 + Int t f T for ANY
filters 0<=f<=1 with Int fT = B-P and Int fJ/t = Z (A's gravity/README.md):
   rho >= P/2 + w[Z - g(B-P)] - sum_rows Int_a^inf [w(J/t - gT) - tT]_+ dt,  any w>=0, any g.
Rows (unfiltered: tops ignored) from A's table via rows_b.py; integrals and roots by mpmath. Then the causal momentum
.0652038379215 rho^(1/4)/M_P. Also the actual rho of A's sharp example as a sanity check (A: 1.57239508311)."""
from rows_b import *
B,P,Z,MP=consts['B'],consts['P'],consts['Z'],consts['MP']
stb={r[0]:r for r in st}
pairs=[]
for a,u,c,d in cur:
    sa=stb[a]; pairs.append((a,c,d,sa[2],sa[3],u))
b=lambda s: mp.sqrt(-mp.expm1(-s))
def bound(w,g):
    tot=P/2+w*(Z-g*(B-P))
    for a,c,d,h,j,u in pairs:
        J=lambda s:c*b(s)+d*b(s)**3; T=lambda s:h*b(s)**3+j*b(s)**5
        h_=lambda s:(lambda t: w*J(s)/t-(w*g+t)*T(s))(a*mp.e**s)
        # positive part sits on [a, root]; root by bisection in log s
        lo,hi=mp.log(mp.mpf('1e-60')),mp.log(mp.mpf(300))
        if h_(mp.e**hi)>0: raise Exception("no root")
        for _ in range(200):
            m=(lo+hi)/2
            if h_(mp.e**m)>0: lo=m
            else: hi=m
        r=mp.e**hi
        tot-=mp.quad(lambda s: h_(s)*a*mp.e**s,[0,r*mp.mpf('1e-6'),r*mp.mpf('1e-3'),r/10,r])
    return tot
def kc(rho): return mp.mpf('0.0652038379215')*rho**mp.mpf('0.25')/MP
if __name__=="__main__":
    g=mp.mpf('16.052')
    for w in [2,4,8,16]:
        r=bound(mp.mpf(w),g); print(f"w={w}, g=16.052: rho >= {mp.nstr(r,10)}, causal momentum >= {mp.nstr(kc(r),9)} M_P")
    print("A: rho > 1.45159812 at w=8, causal > .13195553 M_P")
    # sanity: actual rho of the sharp example = P/2 + sum Int_a^u t T dt
    rho=P/2
    for a,u,h,j in st:
        rho+=mp.quad(lambda s: (lambda t: t*t*(h*b(s)**3+j*b(s)**5))(a*mp.e**s),[0,mp.log(u/a)/2,mp.log(u/a)])
    print("sharp example rho =", mp.nstr(rho,12), "(A 1.57239508311), causal", mp.nstr(kc(rho),9))
    print("ratio of A's bounds .13195553/.118 =", mp.nstr(mp.mpf('.13195553')/mp.mpf('.118'),7))
