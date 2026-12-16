"""Agent B, LAW-0203 review. Independent recomputation of A's slope-free gravity observable
   O = [A(k=1) - 4 A(k=1/2) + 3 A(0)] / A(0)
for the five-mass tower x = 1/2,1,2,4,8 (mass^2), complex scalars S=(64,0,84,0,2), Dirac D=(0,64,0,11,0),
from A's stated remainder integrand [S u + D(1-2u)] g,  g=(x+w)log(1+w/x)-w,  w=Q v(1-v), u=(1-2v)^2,
normalised by A(0) = 8 log2 / 3 (8 pi^2 units). Linear slopes alpha*Q cancel in O by construction.
Also: the Q log L^2 coefficients -(S/30 + D/10) are in the ratio of the Weyl-anomaly c of a complex scalar (1/60) to a Dirac field (1/20)."""
import mpmath as mp
mp.mp.dps=30
xs=[mp.mpf(1)/2,1,2,4,8]; S=[64,0,84,0,2]; D=[0,64,0,11,0]
def R(Q):
    tot=0
    for x,s,d in zip(xs,S,D):
        f=lambda v: (s*(1-2*v)**2 + d*(1-2*(1-2*v)**2))*((x+Q*v*(1-v))*mp.log(1+Q*v*(1-v)/x) - Q*v*(1-v))
        tot+=mp.quad(f,[0,mp.mpf(1)/2,1])
    return tot
A0=8*mp.log(2)/3
O=(R(1)-4*R(mp.mpf(1)/4))/A0
print("O =",mp.nstr(O,14),"  (A: 0.44392331348 +- 6e-12)")
print("Weyl-c ratio check: (S/30)/(D/10) at S=D=1 =",mp.mpf(1)/30/(mp.mpf(1)/10)," vs c(complex scalar)/c(Dirac) =",(mp.mpf(2)/120)/(mp.mpf(1)/20))
print("Total shear log coefficient -sum(S/30+D/10) =",-(sum(S)/mp.mpf(30)+sum(D)/mp.mpf(10)),"  (A: -25/2)")
# deviation scale: smallest k at which |A(k)-A(0)-alpha Q|/A(0) reaches 1% for the best alpha, scanning k on a 2:1 pair
for k in [mp.mpf(1)/16,mp.mpf(1)/8,mp.mpf(1)/4,mp.mpf(1)/2,1]:
    Ok=(R(4*k*k)-4*R(k*k))/A0
    print("pair (k,2k)=(%s,%s): O = %s"%(mp.nstr(k,4),mp.nstr(2*k,4),mp.nstr(Ok,6)))
