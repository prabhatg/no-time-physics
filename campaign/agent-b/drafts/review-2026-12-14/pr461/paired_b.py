"""Agent B, LAW-0212 review. Independent check of the gravity-causal ratio at A's rate optimum.
Rows from A's LAW-0210 table via rows_b.py (same loader as the LAW-0211 review). Edges u solve w(r-g)=t per row with
A's multipliers (w,g); the filter is F=1 on [a,u]. Paired reading: B * paired = sum_rows Int_a^u K T dt + photon
Int_0^1 K P dt with K=12Q^2/((t+Q)(t+4Q)); crossing where it equals B/20. p_g = sqrt(Q)/M_P, p_c = .0652 rho^(1/4)/M_P."""
import sys
from rows_b import *
B,P,Z,MP=consts['B'],consts['P'],consts['Z'],consts['MP']
stb={r[0]:r for r in st}
pairs=[(a,c,d,stb[a][2],stb[a][3]) for a,u,c,d in cur]
w=mp.mpf(sys.argv[2]) if len(sys.argv)>2 else mp.mpf('5.851798841')
g=mp.mpf(sys.argv[3]) if len(sys.argv)>3 else mp.mpf('15.75102099958')
beta=lambda t,a: mp.sqrt(1-a/t)
def JT(t,a,c,d,h,j):
    b=beta(t,a); return c*b+d*b**3, h*b**3+j*b**5
def edge(a,c,d,h,j):
    L=lambda t:(lambda J,T: w*(J/(t*T)-g)-t)(*JT(t,a,c,d,h,j))
    lo,hi=a*(1+mp.mpf('1e-25')),a+100
    for _ in range(250):
        m=(lo+hi)/2
        if L(m)>0: lo=m
        else: hi=m
    return lo
rows=[]
for a,c,d,h,j in pairs:
    u=edge(a,c,d,h,j); rows.append((a,u,c,d,h,j))
def integ(fun,a,u):  # substitution t=a+x^2 removes the beta^3 edge behaviour
    return mp.quad(lambda x: 2*x*fun(a+x*x),[0,mp.sqrt(u-a)/4,mp.sqrt(u-a)/2,mp.sqrt(u-a)])
shear=sum(integ(lambda t:JT(t,a,c,d,h,j)[1],a,u) for a,u,c,d,h,j in rows)+P
charge=sum(integ(lambda t:(lambda J,T:J/t)(*JT(t,a,c,d,h,j)),a,u) for a,u,c,d,h,j in rows)
rho=P/2+sum(integ(lambda t:t*JT(t,a,c,d,h,j)[1],a,u) for a,u,c,d,h,j in rows)
print("edges", [mp.nstr(r[1],12) for r in rows])
print("shear-(B-P)... shear total vs B:", mp.nstr(shear-B,6), " charge-Z:", mp.nstr(charge-Z,6))
print("rho", mp.nstr(rho,14), " p_c/M_P", mp.nstr(.0652038379215*rho**0.25/MP,14))
K=lambda t,Q:12*Q**2/((t+Q)*(t+4*Q))
def reading(Q):
    s=P*mp.quad(lambda t:K(t,Q),[0,1])
    s+=sum(integ(lambda t:K(t,Q)*JT(t,a,c,d,h,j)[1],a,u) for a,u,c,d,h,j in rows)
    return s-B/20
Q=mp.findroot(reading,mp.mpf('0.0038'))
pg=mp.sqrt(Q)/MP; pc=mp.mpf('0.0652038379215')*rho**mp.mpf('0.25')/MP
print("paired crossing p_g/M_P", mp.nstr(pg,12), " ratio p_c/p_g", mp.nstr(pc/pg,12))
