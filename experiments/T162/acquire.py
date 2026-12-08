"""Short instrument acquisition. The generating parameters are excluded from inference."""
from common import *
from scipy.integrate import solve_ivp
TRUE_K=.00572;TRUE_TRAP=.50
def main():
 s=SHORT;m=s['m'];dm=drop(TRUE_K,s['q'],s);rng=np.random.default_rng(550321)
 raw=[]
 for zone,(l,h) in RADII.items():
  for label,mm in [('before',m),('after',m-dm*(1. if zone=='inside' else 1-TRUE_TRAP))]:
   # Independent signed bounded perturbations on each balance and each rod reading.
   def hit(L,r):return r[0]-h
   hit.terminal=True
   length=solve_ivp(lambda L,r:[math.sqrt(1-2*mm/r[0])],(0,1),[l],events=hit,rtol=2e-12,atol=1e-14,max_step=.012).t_events[0][0]
   lo=mm/l**2/math.sqrt(1-2*mm/l)+rng.uniform(-7e-8,7e-8)
   hi=mm/h**2/math.sqrt(1-2*mm/h)+rng.uniform(-7e-8,7e-8)
   raw.append(dict(meter=zone,state=label,force_per_mass_lo=lo,force_per_mass_hi=hi,arm=length+rng.uniform(-2e-7,2e-7)))
 write('short-meters.csv',raw)
 # Two ideal supported atomic oscillators integrate their actual local lapse difference.
 d0=diff(m);de=diff(m-dm)-d0
 def local(u):
  g=shape(u,'spread')
  mm=brentq(lambda w:diff(w)-(d0+g*de),m-dm-1e-10,m+1e-10)
  return OMEGA*(diff(mm)-d0)
 rows=[]
 for j in range(9):
  t=j/8;exact=quad(local,0,t,points=[i/8 for i in range(1,j)],epsabs=1e-13)[0]
  rows.append(dict(gate=j,u=t,phase_difference_rad=exact+(0. if j==0 else rng.uniform(-E_CLOCK,E_CLOCK))))
 write('short-clock.csv',rows)
if __name__=='__main__':main()
