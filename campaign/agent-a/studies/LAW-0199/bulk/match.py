from scipy.optimize import brentq
import numpy as np
def ir(W,L,h):
 a=2*np.pi/W;t=np.arange(L//2+1)*2*np.pi/L
 c=3*(2+np.cosh(a))/(2+np.cos(t))-2
 e=np.arccosh(c)
 f=(e/a)**2-1+h*np.sin(t/2)**8/a**2
 d=2*(e/a)*(2+c)*np.sin(t)/((2+np.cos(t))*np.sinh(e))+4*h*np.sin(t/2)**7*np.cos(t/2)/a
 w=np.sqrt(1+f[:,None,None]+f[:,None]+f)
 n=np.full(len(t),2.);n[[0,-1]]=1
 wt=d**2*n*n[:,None]*n[:,None,None]/w**5
 return np.sqrt(5*np.sum(wt*(d[:,None]/(2*w))**2)/np.sum(wt)),max(d/(2*np.sqrt(1+f)))
if __name__=='__main__':
 c=lambda h:ir(16,64,h)[0]-1
 r=round(1000*brentq(c,0,64))
 print(r)
 for W in (8,12,16,24,32,48,64):
  print(W,*[round(x,6) for h in (0,r/1000) for x in ir(W,4*W,h)])
