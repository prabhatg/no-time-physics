# Agent B independent checks of the LAW-0254 return filter (#546)
from mpmath import mp, mpf, beta, quad, sqrt, pi, besselj, inf, diff, log, exp
mp.dps=30
r=mpf(2)**mpf('0.25')
p=lambda Y: Y**2*sqrt(2-Y**4)/4
I_direct=2*quad(p,[0,r]); J_direct=2*quad(lambda Y: Y**6*p(Y),[0,r])  # int p^2 dz = 2 int |p| dY
I_beta=mpf(2)**mpf('1.25')*beta(mpf(3)/4,mpf(3)/2)/8; J_beta=mpf(2)**mpf('2.75')*beta(mpf(9)/4,mpf(3)/2)/8
print("I direct", I_direct, " beta", I_beta)
print("J direct", J_direct, " beta", J_beta)
j2=lambda u: sqrt(pi/(2*u))*besselj(mpf(5)/2,u)
W=lambda u: 15*j2(u)/u**2 if u>mpf('1e-6') else 1-u**2/14
for u in [mpf('0.7'),mpf(3),mpf(11)]:
    res=u*diff(W,u,2)+6*diff(W,u)+u*W(u); print("ODE residual at u=%s: %.1e"%(u,float(res)))
M0=quad(lambda u:u*W(u)**2,[0,5,20,80,inf]); M1=quad(lambda u:u*diff(W,u)**2,[0,5,20,80,inf])
print("M0",M0," 25/8 =",mpf(25)/8," M1",M1," M0/M1",M0/M1)
mI=mpf('10.7819495619'); v0=mpf('1180484.28888'); G=mpf(1500); M=mpf('2.435e18')
print("mI^2 v0^2 / G^4 =", mI**2*v0**2/G**4)
A=32*I_beta*3*mI/(2*pi*v0*sqrt(8)); c=A*sqrt(mpf(25)/8)/1280
print("A =",A,"  rms coefficient =",c)
t25=(mpf('0.25')/c)**(mpf(1)/3); print("t at 25%:",t25," x2 seed:",t25/2**(mpf(1)/3)," /2 seed:",t25*2**(mpf(1)/3))
H=G**2/(sqrt(3)*M); gam=mI**2/(64*pi*v0**2)
print("homogeneous loss 32(3HI/mI+gamma J) =", 32*(3*H*I_beta/mI+gam*J_beta), " trace deficit 96I =",96*I_beta)
# Kernel check: Laplacian of 15(1-r^2/t^2)/(8 pi t^3) -> 15/t^2 (surface mean - ball mean); normalization
t=mpf(7); c0=15/(8*pi*t**3)
print("kernel normalization", quad(lambda rr: c0*(1-rr**2/t**2)*4*pi*rr**2,[0,t]))
print("coefficient check 32*15/1280 =", mpf(32*15)/1280, " = 3/8")
# B* branch: decay rate at which relic = 1 by log interpolation between m (.0901) and 10m (1.428)
s=log(mpf('1.428')/mpf('0.0901'))/log(10); print("B* log-slope in Gamma:",s," Gamma for relic 1: %.2f m"%float(10**(log(1/mpf('0.0901'),10)/s)))
# lattice demand: resolve mI (dx<=0.5) and contain fundamental .004-.005
for kf in ['0.005','0.004']:
    L=2*pi/mpf(kf); print("fundamental",kf,": side",L," cells per side at dx=.5:",L/mpf('0.5'))
