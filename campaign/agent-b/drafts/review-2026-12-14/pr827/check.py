"""Agent B checks for LAW-0391 (#827). Independent code; mpmath."""
import mpmath as mp
mp.mp.dps=30
hbar=mp.mpf('6.582e-25')   # GeV s
t0=mp.mpf('4.35e17')       # s
# 1. Leo T recast: f n_H 3k/(m hbar) <= C
mH=mp.mpf('0.938'); nH=mp.mpf('0.07')
for C in ('7e-30','1.46e-29'):
    print('1 cooling %s GeV/cm^3/s -> f k_H <= %s GeV^3'%(C,mp.nstr(mp.mpf(C)*mH*hbar/(3*nH),4)))
# 2. self-consistency of the relic-neutrino ceiling: heating 3k/m over t0 vs the .01 eV it was meant to cap
mnu=mp.mpf('0.05e-9')
gain=3*mp.mpf('1e-61')/mnu/hbar*t0
print('2 at k = 1e-61 GeV^3, m = .05 eV: heating over a Hubble time %s eV (%s times the rest energy)'%(mp.nstr(gain*1e9,4),mp.nstr(gain/mnu,4)))
kself=mp.mpf('0.01e-9')*mnu*hbar/(3*t0)
print('2 a self-consistent cap of .01 eV over t0 needs k <= %s GeV^3, %s times below the nominal ceiling'%(mp.nstr(kself,3),mp.nstr(mp.mpf('1e-61')/kself,3)))
# rough share of rho_Lambda moved by relic heating, constant-rate, today's density (order of magnitude only)
nnu=mp.mpf('3.36e8'); rhoL=mp.mpf('3.28')   # per m^3, GeV/m^3
for k in (mp.mpf('1e-61'),kself):
    print('2 k=%s: relic energy moved ~ %s of rho_Lambda (today density, constant rate, no redshift)'%(mp.nstr(k,3),mp.nstr(nnu*3*k/mnu/hbar*t0/rhoL,3)))
# 3. onset bins: one positive pole matches any two point readings of F, not three
a=mp.mpf('.25')
rho=lambda s: 2*mp.sqrt((s-a)*(mp.mpf('2.25')-s))/(3*mp.pi*s)
F=lambda S: mp.quad(lambda s:(S-s)*rho(s),[a,S])
S1,S2,S3=mp.mpf('.27'),mp.mpf('.29'),mp.mpf('.31')
w=(F(S2)-F(S1))/(S2-S1); s0=S1-F(S1)/w
print('3 pole through S=.27,.29: weight %s at s0 = %s (> .25); predicts F(.31) = %s vs band %s'%(mp.nstr(w,6),mp.nstr(s0,8),mp.nstr(w*(S3-s0),8),mp.nstr(F(S3),8)))
# 4. guaranteed discrepancy tau* for N = 1, 2, 5, 10
A,B=mp.mpf('.26'),mp.mpf('.31')
rmin=2*mp.sqrt((A-a)*(mp.mpf('2.25')-B))/(3*mp.pi*B)
for N in (1,2,5,10):
    h=(B-A)/(4*N+1)
    print('4 N=%2d: bins %2d, tau* = %s ppm (first term %s ppm)'%(N,2*N+1,mp.nstr(1e6*min(2*F(A)/B,rmin*h*h/(2*B)),4),mp.nstr(1e6*2*F(A)/B,4)))
