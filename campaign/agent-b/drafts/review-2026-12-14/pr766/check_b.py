import mpmath as mp
mp.mp.dps=30
M=mp.mpf("6.831301870908275")
c=mp.pi/24
def k(t): x=mp.sqrt(t); return t/2*mp.besselk(2,x)
def J(z): return mp.quad(lambda y: k(z*y)*2*c*y*mp.exp(-c*y*y),[0,2,6,15,mp.inf])
print("3. P2, P3 and I_S for the exploratory local-curvature scalar")
def kp(t): x=mp.sqrt(t); return -x*mp.besselk(1,x)/4
def Jp(z): return mp.quad(lambda y: kp(z*y)*2*c*y*y*mp.exp(-c*y*y),[0,2,6,15,mp.inf])
mp.mp.dps=15
def p(z): return -z*Jp(z)/(1-J(z))
pts=[0,mp.mpf('0.01'),0.1,1,10,100,1000,1e4]
P2=sum(mp.quad(lambda z:p(z)**2,[pts[i],pts[i+1]]) for i in range(len(pts)-1))
P3=sum(mp.quad(lambda z:p(z)**3,[pts[i],pts[i+1]]) for i in range(len(pts)-1))
# tails beyond 1e4: p ~ 8pi/(z (F/a)) style decay; estimate with p(1e4)*1e4/z
pe=p(mp.mpf(1e4))*1e4
P2+=pe**2/1e4; P3+=pe**3/(2*1e8)
IS=-mp.mpf(3)/4*P2-P3/6
print("  P2 =",mp.nstr(P2,7),"(A 1.862463)  P3 =",mp.nstr(P3,7),"(A .949620)  I_S =",mp.nstr(IS,7),"(A -1.555117)")
print("  MSSM: 98 I_S + 13 M =",mp.nstr(98*IS+13*M,6),"(A's certified bound < -11.17)")
