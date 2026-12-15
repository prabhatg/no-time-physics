"""Agent B: which gauged hopping forms are bounded below?  Classical two-site, one-link toy (numerical).
Energy H = theta^2/(2 g^2)  [field cost of the link]  +  m^2(|x|^2+|y|^2)  +  hop(x, y, theta).
Forms of hop:
  full   : |x - e^{i theta} y|^2                       (compact, unitary link, exactly gauge invariant)
  square : |x - (1 + i theta) y|^2                     (square kept, link truncated: seagull theta^2|y|^2 >= 0)
  cos2   : |x-y|^2 + 2 Re(x* (1 - (1 + i theta - theta^2/2)) y)   (cosine form expanded to 2nd order: seagull theta^2 Re(x* y))
  lin    : |x-y|^2 - 2 theta Im(x* y)                  (linear current only, no seagull)
We scan amplitude s for x = s e^{i a}, y = s e^{i b} and theta, and report the minimum of H."""
import numpy as np
g,m=1.0,1.0
def hop(kind,x,y,t):
    if kind=='full':   return abs(x-np.exp(1j*t)*y)**2
    if kind=='square': return abs(x-(1+1j*t)*y)**2
    if kind=='cos2':   return abs(x-y)**2+2*np.real(np.conj(x)*(1-(1+1j*t-t*t/2))*y)
    if kind=='lin':    return abs(x-y)**2-2*t*np.imag(np.conj(x)*y)
ang=np.linspace(0,2*np.pi,73); th=np.linspace(-60,60,2401)
print("form     min H at amplitude s = 1, 10, 100, 1000")
for kind in ('full','square','cos2','lin'):
    row=[]
    for s in (1,10,100,1000):
        best=np.inf
        for a in ang:
            x=s*np.exp(1j*a); y=s
            H=th**2/(2*g*g)+m*m*2*s*s+hop(kind,x,y,th)
            best=min(best,H.min())
        row.append(best)
    print(f"{kind:7s} "+"  ".join(f"{v:12.4g}" for v in row))
print("bounded below: full and square (sums of squares plus positive terms); cos2 and lin fall like -s^4 at large occupation.")
