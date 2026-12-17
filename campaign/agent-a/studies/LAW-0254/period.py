from scipy.integrate import solve_ivp
import numpy as np
for k in [.4]+[np.sin(2*np.pi/n)*.4*n/(2*np.pi)*np.sqrt(1+np.sin(2*np.pi/n)**2/3) for n in [12,24,48,96]]:
 # fourth-order scalar dispersion on box fundamental .2
 def rhs(t,w):
  y,p,a,b,c,d=w
  s=k*k+(7*y**6-3*y*y)/4
  return p,y**3*(1-y**4)/4,b,-s*a,d,-s*c
 y,p,a,b,c,d=solve_ivp(rhs,(0,7.863290280011414),[1,np.sqrt(2)/8,1,0,0,1],method='DOP853',rtol=1e-12,atol=1e-14,max_step=.04).y[:,-1]
 print('k trace det gain',k,a+d,a*d-b*c,(a+d+np.sqrt((a+d)**2-4))/2)
