import sys; sys.path.insert(0,'.')
from paths import rows,B,P
import mpmath as mp; mp.mp.dps=30
f=lambda x: mp.mpf(x.mid().str(40,radius=False)) if hasattr(x,'mid') else mp.mpf(x)
tot=f(P)/3; tests={}
for a,U,y,H,j,h in rows:
    a,U,j=f(a),f(U),f(j)
    if a<=0: continue
    g=lambda s: (a+mp.e**s)**2*(1-a/(a+mp.e**s))**1.5*mp.e**s   # t=a+e^s
    lo=mp.log(a)-40; hi=mp.log(U-a)
    pts=[lo]+[p for p in [mp.log(a)-3,mp.log(a)+3] if lo<p<hi]+[hi]
    tot+=j*mp.quad(g,pts)
print("rows",len(rows),"  M2 = (P/3 + sum j int_a^U t^2 beta^3 dt)/B =",mp.nstr(tot/f(B),13),"  half:",mp.nstr(tot/f(B)/2,13))
