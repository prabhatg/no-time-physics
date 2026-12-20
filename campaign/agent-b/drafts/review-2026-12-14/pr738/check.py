import numpy as np
rng=np.random.default_rng(1)
def cn(*s): return rng.normal(size=s)+1j*rng.normal(size=s)
# twistor Z=(omega, pi), incidence omega = i x pi, x 2x2 complex; Hermitian norm Z.Zbar = omega^dag pi + pi^dag omega (choose convention)
def norm(w,p,q,r): return np.vdot(w,r)+np.vdot(p,q)  # <Z1,Z2> = w1^dag p2 + p1^dag w2
ok=0;tot=0
for t in range(2000):
    p1,p2=cn(2),cn(2); x=cn(2,2)
    w1,w2=1j*x@p1,1j*x@p2
    G=np.array([[norm(w1,p1,w1,p1),norm(w1,p1,w2,p2)],[norm(w2,p2,w1,p1),norm(w2,p2,w2,p2)]])
    Gpd=np.all(np.linalg.eigvalsh((G+G.conj().T)/2)>0)
    # y = anti-Hermitian part of x  (x = h + i y with h,y Hermitian)
    y=(x-x.conj().T)/(2j)
    ev=np.linalg.eigvalsh(y)
    ycone = np.all(ev<0) or np.all(ev>0)
    Pi=np.column_stack([p1,p2])
    tot+=1; ok+= (Gpd == (np.all(ev<0)))
    if t==0:
        # compare G with Pi^dag y Pi
        print("G =\n",np.round(G,4)); print("2 Pi^dag y Pi =\n",np.round(2*Pi.conj().T@y@Pi,4)); print("-2 Pi^dag y Pi =\n",np.round(-2*Pi.conj().T@y@Pi,4))
print("Gram positive definite <=> y in one cone:",ok,"/",tot)
import numpy as np
rng=np.random.default_rng(348)
T=1.0; N=4_000_000
def draw(n):
    r=T/2*np.sqrt(rng.random(n))          # density ~ r on [0,T/2]
    v=rng.normal(size=(n,3)); v/=np.linalg.norm(v,axis=1)[:,None]
    return r,v
def lmax(r1,v1,r2,v2):
    # u = r(I + n.sigma): t = r1+r2, x = r1 n1 + r2 n2 ; max eigenvalue t+|x|
    x=r1[:,None]*v1+r2[:,None]*v2
    return r1+r2+np.linalg.norm(x,axis=1)
ps=[];qs=[]
for rep in range(10):
    a=draw(N);b=draw(N);c=draw(N)
    ab=lmax(*a,*b)<=T; bc=lmax(*b,*c)<=T; ca=lmax(*c,*a)<=T
    ps.append(ab.mean()); qs.append((ab&bc&ca).mean())
ps=np.array(ps);qs=np.array(qs)
p=ps.mean(); q=qs.mean()
ratios=qs/(ps/2)**1.5
print("p = P(pair in window) = %.6f, q = P(triangle in window) = %.6f"%(p,q))
print("standardised third moment q/(p/2)^(3/2) = %.5f +- %.5f (A: 1.50345 +- 0.00016)"%(ratios.mean(),ratios.std(ddof=1)/np.sqrt(len(ratios))))
print("== Pair density homogeneity: null-cone measure in d dimensions has scaling dimension d-2 per record,")
print(" so the pair (sum) density scales as tau^(2(d-2)-d) = tau^(d-4): uniform only for d = 4")
for d in [3,4,5,6]: print("  d=%d: exponent %d"%(d,2*(d-2)-d))
