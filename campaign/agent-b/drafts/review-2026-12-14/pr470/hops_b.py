"""Agent B, LAW-0217 review: the stress spectrum as a hop expansion. For Q > t_max,
J(Q) = int t^2/(Q+t) dmu = sum_k (-1)^k M_{k+2} Q^-(k+1), and Q^-(k+1) is the transform of the (k+1)-fold
convolution of delta_+/(2pi). Check the truncations against the exact J on the 91-group tower at Q = 4, 10, 40."""
import sys; sys.path.insert(0,'.')
from paths import rows,B,P
import mpmath as mp; mp.mp.dps=30
f=lambda x: mp.mpf(x.mid().str(40,radius=False)) if hasattr(x,'mid') else mp.mpf(x)
def moment(g):          # int g(t) dmu with mu = (photon P on [0,1] + rows j beta^3)/B
    tot=f(P)*mp.quad(g,[0,1])
    for a,U,y,H,j,h in rows:
        a,U,j=f(a),f(U),f(j)
        if a<=0: continue
        G=lambda s: g(a+mp.e**s)*(1-a/(a+mp.e**s))**1.5*mp.e**s
        lo=mp.log(a)-40; hi=mp.log(U-a)
        tot+=j*mp.quad(G,[lo]+[p for p in [mp.log(a)-3,mp.log(a)+3] if lo<p<hi]+[hi])
    return tot/f(B)
M={k:moment(lambda t,k=k: t**k) for k in range(2,7)}
print("M2..M6:",[mp.nstr(M[k],10) for k in M])
print("support of mu ends at t = 1 (photon), so the series converges for Q > 1")
for Q in [4,10,40]:
    exact=moment(lambda t: t*t/(Q+t))
    s=0; out=[]
    for k in range(5):
        s+=(-1)**k*M[k+2]/mp.mpf(Q)**(k+1); out.append(mp.nstr((s-exact)/exact,3))
    print(f"Q={Q}: exact J={mp.nstr(exact,10)}; relative error after 1..5 hops: {out}")
