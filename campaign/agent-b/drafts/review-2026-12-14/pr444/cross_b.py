"""Agent B, LAW-0204 review. Independent check of A's gravity crossover.
With one free common slope, both waves k and 2k can pass a 1% gate on A only if |O(k)| <= 5 x 1% = 0.05,
since A(2k)-4A(k)+3A(0) = e2 - 4 e1 with |e1|,|e2| <= .01 A(0), and the bound is reached by balancing e2 = -e1.
So the crossover is the root of O(k) = 0.05. M_P = 1/sqrt(G) with 6 pi/G = 8 log 2 (tower units)."""
import mpmath as mp
mp.mp.dps=25
xs=[mp.mpf(1)/2,1,2,4,8]; S=[64,0,84,0,2]; D=[0,64,0,11,0]
def R(Q):
    tot=0
    for x,s,d in zip(xs,S,D):
        f=lambda v: (s*(1-2*v)**2 + d*(1-2*(1-2*v)**2))*((x+Q*v*(1-v))*mp.log(1+Q*v*(1-v)/x) - Q*v*(1-v))
        tot+=mp.quad(f,[0,mp.mpf(1)/2,1])
    return tot
A0=8*mp.log(2)/3
O=lambda k:(R(4*k*k)-4*R(k*k))/A0
MP=mp.sqrt(8*mp.log(2)/(6*mp.pi))
k=mp.findroot(lambda k:O(k)-mp.mpf('0.05'),0.28)
print("M_P =",mp.nstr(MP,12),"(A: .542384365744)")
print("crossover k =",mp.nstr(k,10)," = %s M_P (A: .52601150), upper 2k = %s M_P (A: 1.05202300)"%(mp.nstr(k/MP,9),mp.nstr(2*k/MP,9)))
print("infrared O/k^4 at k=1e-3:",mp.nstr(O(mp.mpf("0.001"))/mp.mpf("0.001")**4,8),"(A: 7.79055)")
