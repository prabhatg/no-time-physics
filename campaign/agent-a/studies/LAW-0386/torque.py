"""Exploratory conditional torque ceilings. J. G. Lee UW dissertation (2020),
Tables 4.1-4.5, 4.8, 8.1, 11.3 and App. A.1 run6276. No torque-template refit.
Only the arithmetic is interval-certified. Apparatus envelopes are assumptions.
"""
from flint import arb as R,ctx
ctx.prec=160
pi=R.pi()
n=120
ell=R(6).sqrt()*105/400
B=8*(pi*pi/24).sqrt()*101/100
A=8*pi*108/100
assert ell*B*9<31 and ell*A*(1+B/9)<31
print('Jensen B and H envelope',B.str(10),A.str(10),'C < 31')
# Gram ambiguity with the 50,56 micron Gaussian summaries, no row product
m,t,s,u=map(R,['.179','.124','.142','.104'])
for rho in (R('.5'),R('.99')):
 chi0=R('274.99')
 a,b=m/s,t/u
 assert chi0*(1-rho**2)>a*a-2*rho*a*b+b*b
 for w in (R(1)/6,R(1)/4):
  delta=w*w*(1/s**2+1/u**2+2*rho/(s*u))-2*w*(m/s**2+t/u**2)
  print('rho weight dchi2 LR',rho.str(3),w.str(5),delta.str(8),(-delta/2).exp().str(8))
# Ideal aligned 120-fold Newton amplitude lower, not the processed observation.
# c_n=(rr')^(-1/2) sum d_k d_(k+n) exp(-(2k+n+1/2) eta).
# Uniform independent depth envelopes in microns; mean-square z by end depths.
# Square-root Jensen and exp Jensen. r and r' integrated on mirrored strips.
d=[R(1)]
for k in range(n+100):d.append(d[-1]*(2*k+1)/(2*k+2))
D=R(0)
for i in range(12):
 a=13020+830*i
 for j in range(1,101):
  h=j*10
  z2=R((185+78)**2)+R(100**2+56**2)/12
  u=(R(h*h)+z2).sqrt()/a
  q=(-u).exp()
  r=(-u*(R(2*n+1)/2)).exp()
  b=R(0)
  for k in range(101):
   b+=d[k]*d[k+n]*r
   r*=q*q
  D+=8*a*max(0,min(a+830,22980-h)-a)*10*b*10**6/(23010**2-12990**2)**2
# The ideal annular slots are at most half of the annulus area.
# Even 1.2 g/cm^3 glue cannot remove 10% of either chosen mass ceiling.
for depth,mass in [(100,1198),(56,657)]:
 glue=R('1.2')*pi/2*(23010**2-12990**2)*depth/10**9  # mg
 assert glue<mass/10
T=2*n*R('6.67e-11')*R('.000657')*R('.001198')*R('.9')**2*(2/pi)**2*D*10**15
print('integral lower /m, ideal lower fNm',D.str(12),T.str(12))
assert T*R('.90')>R('.49')
# Independent analyst choices. Assume total residual in true-torque units,
# net mechanical-to-reported gain, actual to ideal in-phase Newton projection,
# G bracket, and Gaussian covariance operator <= reported sigma^2.
# Simultaneous for 95 120th harmonic readings and any in-phase projections.
# S >= 2.699, Q <= 60 for kappa=1 from moments.py numbers.
c=(2*R(1900).log()).sqrt()
q=(2*R('6.675e-11')*R('.00090')*R('.00162')*R('.028')*10**15)/(pi*R(n*(n-1)).sqrt())
y,sigma=R('.808'),R('.0107')
print('Rayleigh threshold and geometry prefactor fNm m^2',c.str(12),q.str(12))
for dg,noise,eta in [('.10','.05','.90'),('.20','.10','.80')]:
 gain,e,att=map(R,[dg,noise,eta])
 # Round the lower Newton signal down in each trial envelope.
 N=R('.49') if eta=='.90' else R('.44')
 assert T*att>N
 for name,M,Z in [('finite',31,(y-c*sigma)/(1+gain)-e),
                  ('completed',60,R('2.699')*N-(y+c*sigma)/(1-gain)-e)]:
  print(name,'gain variation',dg,'residual',noise,'attenuation floor',eta,
        'margin',Z.str(9),'conditional mm',
        (1000*(q*M/Z).sqrt()).str(12) if Z>0 else 'no bound')
# Conditional fixed-phase profile upper versus unrestricted fit to this datum
for mm in [20,30,50,60,100]:
 L=R(mm)/1000
 finite=(1+R('.1'))*(31*q/L**2+R('.05'))
 repaired=R('.90')*(R('2.699')*R('.49')-60*q/L**2-R('.05'))
 def envelope(t):
  return (-(t.max(R(0))/sigma)**2/2).exp()
 print('mm',mm,'one run likelihood upper F, K+',envelope(y-finite).str(6),envelope(repaired-y).str(6))
