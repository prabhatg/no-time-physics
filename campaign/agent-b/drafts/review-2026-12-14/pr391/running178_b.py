"""B check: can the hidden count N=1/p grow as a power of resolution, given measured alpha?
Inputs: alpha^-1 = 137.036 near zero momentum, 127.95 at M_Z (PDG values, rounded)."""
import numpy as np
a0,aZ=137.036,127.95;me,MZ=0.000511,91.1876
decades=np.log10(MZ/me)
print(f'measured: alpha^-1 changes by {100*(a0-aZ)/a0:.1f}% over {decades:.2f} decades of scale (logarithmic running)')
for expo in (8,6,1):
    print(f' if alpha^-1 tracked N ~ (resolution)^-{expo}: change factor {(MZ/me)**expo:.3e}')
print(' fixed alpha with the circuit convention 1/g^2=N: N =',a0/(4*np.pi))
print(' fixed alpha with the log dictionary b=1/3, l=1.2: N =',a0*2*np.pi/(1/3*1.2))
