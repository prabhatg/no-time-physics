"""Agent B: independent rebuild of A's line-bundle benchmark (PR #336 benchmark.py) from the paper's own data,
arXiv:1202.1757 section 3.1, CICY 6732: kappa (eq. 3.3), charge matrix (eq. 3.4), c2(V) and c2(TX) as printed.
Index of a line bundle L = O(k) on a CY3: chi(L) = kappa(k,k,k)/6 + c2(TX).k/12."""
import itertools, sympy as s
t=s.symbols('t1:6')
kap=(12*(t[0]*t[1]*t[2]+t[0]*t[1]*t[3]+t[0]*t[2]*t[3]+t[1]*t[2]*t[3]+t[0]*t[1]*t[4])
     +24*(t[0]*t[2]*t[4]+t[1]*t[2]*t[4]+t[0]*t[3]*t[4]+t[1]*t[3]*t[4]+t[2]*t[3]*t[4])
     +12*t[0]*t[4]**2+12*t[1]*t[4]**2+24*t[2]*t[4]**2+24*t[3]*t[4]**2+8*t[4]**3)
d=[[[s.diff(kap,t[i],t[j],t[k])/6 for k in range(5)] for j in range(5)] for i in range(5)]  # d_ijk with kappa = d_ijk t^i t^j t^k
Kmat=s.Matrix([[1,1,0,0,-2],[1,1,0,-2,0],[1,-1,-2,1,1],[0,1,1,-1,-1],[-1,-1,0,1,1]])  # rows i, columns a
ks=[list(Kmat[:,a]) for a in range(5)]
c2TX=[24,24,24,24,56]
cub=lambda u,v,w: sum(d[i][j][k]*u[i]*v[j]*w[k] for i,j,k in itertools.product(range(5),repeat=3))
print('c1(V) = sum k_a =',list(Kmat*s.ones(5,1)))
ind=[cub(k,k,k)/6+sum(c*x for c,x in zip(c2TX,k))/s.Integer(12) for k in ks]
print('chi(L_a) =',ind,' total index =',sum(ind),' on Z2 quotient =',sum(ind)/2)
c2V=[-sum(sum(d[i][j][kk]*k[j]*k[kk] for j in range(5) for kk in range(5)) for k in ks)/2 for i in range(5)]
print('c2(V) =',c2V,' paper (12,12,12,12,32)')
print('c2(TX) - c2(V) =',[a-b for a,b in zip(c2TX,c2V)],' (all >= 0: anomaly cancels with effective five-branes or hidden bundle)')
mu=lambda k,tt: sum(d[i][j][kk]*k[i]*tt[j]*tt[kk] for i in range(5) for j in range(5) for kk in range(5))
pt=(4,4,9,1,4)
print('slopes at t =',pt,':',[mu(k,pt) for k in ks])
