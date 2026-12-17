# Agent B: consistency of A's relic and radiation numbers from the reported ratios
from math import sqrt
rho_s_target=0.12*1.05375e-5/2891.2   # GeV per entropy today (Omega_c h^2=.12)
print('target rho_c/s = %.3e eV'%(rho_s_target*1e9))
# plasma rho/s = (3/4) T (g_rho/g_s); take g_rho/g_s=1 at 5 MeV
T=0.005; tgt=rho_s_target/(0.75*T); print('5 MeV: target cold/plasma %.3e, A 3.05e-4 -> %.0fx'%(tgt,3.05e-4/tgt))
T=0.155; tgt=rho_s_target/(0.75*T); print('155 MeV: target %.3e, A 9.22e-6 -> %.0fx (g_rho/g_s not applied)'%(tgt,9.22e-6/tgt))
print('Omega_c h^2 = %.0f, dark/baryon = %.0f'%(0.12*2611,5.36*2611))
# hidden radiation at 5 MeV -> Delta N_eff (g=10.75 plasma, one nu species = 7/4 of 10.75)
print('Delta N_eff from hidden/plasma .00408 at 5 MeV: %.4f'%(0.00408/(7/4/10.75)))
for n in (1,2): print('%d thermal vector(s) decoupled at g*=106.75: dNeff=%.5f'%(n,n*8/7*(10.75/106.75)**(4/3)))
Sc=sqrt(0.038/0.962*2.1e-9); print('RMS S_c allowed %.3e'%Sc, ' dlnu bounds', [ '%.2e'%(Sc/x) for x in (179,120,62)])
