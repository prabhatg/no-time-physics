from model import *
from functools import lru_cache
from scipy.optimize import brentq
def midpoint(M):
 return np.array([[float(M[i,j]) for j in range(M.ncols())] for i in range(M.nrows())])
def spd(M):
 n=M.nrows()
 W=arb_mat(np.linalg.inv(np.linalg.cholesky(midpoint(M))).tolist())
 Y=W*M*W.transpose()
 for j in range(n): assert Y[j,j]>sum(abs(Y[j,k]) for k in range(n) if j!=k)
def susceptibility(H,f,e,both):
 h=arb_mat(H)
 for i in range(H.nrows()):h[i,i]-=e
 spd(h)
 def val():return (f.transpose()*h.solve(f))[0,0]
 b=val()
 if both:
  for i in range(H.nrows()):h[i,i]+=2*e
  b+=val()
 return b
def pole_energy(H,f,c,both):
 h=midpoint(H);ev,j=np.linalg.eigh(h);w=(j.T@midpoint(f).ravel())**2
 def pred(x):return np.sum(w*(1/(ev-x)+(1/(ev+x) if both else 0)))-float(c)
 x=brentq(pred,0,ev[0]-1e-11,xtol=1e-14)
 y=A(str(x)); eps=A('1e-12')
 assert susceptibility(H,f,y-eps,both)<c<susceptibility(H,f,y+eps,both)
 return y+A(0,eps)
def tick(x):
 return [int((x*10**9).lower().floor().unique_fmpz()),int((x*10**9).upper().ceil().unique_fmpz())]
@lru_cache(None)
def get(n,N,P,k,R):
 return construct(n,N,P,A(0) if k==0 else 1/A(k),A(R))
def interactions(data,mod):
 H,C,T,f=data
 if mod=='free':return H,f
 if mod=='static':return H+C,f
 if mod=='reverse':return H+C-T,f
 return H+C+T,f
def trial(n,N,k,R,mod,mass):
 a=A(0) if k==0 else 1/A(k)
 m=A(mass)
 both=mod!='forward'
 H,f=interactions(get(n,N,0,k,R),mod)
 c=susceptibility(H,f,m,both)
 H,f=interactions(get(n,N,2,k,R),mod)
 y=pole_energy(H,f,c,both)
 T=2*pole((A(0),A(0),A(1)),a)
 gap=A(8).sqrt()-(m*m+4).sqrt()
 S=(T-y)/gap;speed=((y*y-m*m)/4).sqrt()
 assert (abs(S-1)>A('.01') or abs(S-1)<A('.01'))
 print(n,N,k,R,mod,mass,*[b for z in [c,y,T,S,speed] for b in tick(z)],int(abs(S-1)<A('.01')),int(abs(speed-1)<A('.01')),sep=',',flush=True)
if __name__=='__main__':
 print('n,N,k,R,mode,m,cLow,cHigh,poleLow,poleHigh,TLow,THigh,Slo,Shi,vlo,vhi,gapPass,speedPass')
 for n in (6,10,14):
  for N in (6,14,26):
   for k in ([8,16,32,64,128,0] if (n,N)==(6,14) else [64,0]):
    for mod in ['free','static','forward','retarded']:
     for m in ['1.50','1.99']:trial(n,N,k,2,mod,m)
