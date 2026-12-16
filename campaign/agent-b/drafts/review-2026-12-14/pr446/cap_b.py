"""Agent B, LAW-0205 review. Independent recomputation of A's electric-coefficient cap, then the same optimisation with light charged
states added below the tower. NUMERICAL (mpmath quadrature + root finding), using A's stated densities:
  T = [S b^5 + D b^3 (5-2b^2)]/30,  J = [S b^3 + 2D b (3-b^2)]/3,  b = sqrt(1-a/t),  a = 4 m^2,
  budget  sum int f T dt <= B = 8 log2 / 3,  charge  sum int f J/t dt,  target z0 = sum (S+4D) E1(m^2/16)/3.
Optimal filter (A's Lagrange argument): keep row i for a < t < t_i where J/(tT) = g, with g fixed by the stress budget."""
import mpmath as mp
mp.mp.dps=20
B=8*mp.log(2)/3
tower=[(mp.mpf(1)/2,64,0),(1,0,64),(2,84,0),(4,0,11),(8,2,0)]
z0=sum((S+4*D)*mp.e1(mp.mpf(x)/16)/3 for x,S,D in tower)
print("z0 =",mp.nstr(z0,13),"(A: 316.018149876)")
def dens(t,a,S,D):
    b=mp.sqrt(1-a/t); return (S*b**5+D*b**3*(5-2*b**2))/30, (S*b**3+2*D*b*(3-b**2))/3
def upper(a,S,D,g):
    r=lambda t: (lambda TJ: TJ[1]/(t*TJ[0]))(dens(t,a,S,D))-g
    lo,hi=a*(1+mp.mpf('1e-12')),a+1
    while r(hi)>0: hi=a+2*(hi-a)
    return mp.findroot(r,(lo,hi),solver='bisect') if True else None
def alloc(rows,g):
    st=ch=0; ends=[]
    for x,S,D in rows:
        a=4*mp.mpf(x); tu=upper(a,S,D,g); ends.append(tu)
        Ls=mp.log(tu/a); pts=[0]+[Ls*j/8 for j in range(1,9)]   # log variable t = a e^s resolves tiny thresholds
        st+=mp.quad(lambda s: dens(a*mp.e**s,a,S,D)[0]*a*mp.e**s,pts); ch+=mp.quad(lambda s: dens(a*mp.e**s,a,S,D)[1],pts)
    return st,ch,ends
def best(rows):
    g=mp.findroot(lambda g: alloc(rows,g)[0]-B,(mp.mpf(1),mp.mpf(100)),solver='bisect',tol=1e-18)
    st,ch,ends=alloc(rows,g); return g,ch,ends
g,ch,ends=best(tower)
print("tower alone: g = %s  z = %s  fraction = %s%%  (A: 6.3671642214, 20.864926, 6.60245%%)"%(mp.nstr(g,11),mp.nstr(ch,9),mp.nstr(100*ch/z0,7)))
print("  endpoints:",[mp.nstr(e,7) for e in ends])
print("Add K light unit-charge hypermultiplets (2 complex scalars + 1 Dirac, so S-2D = 0 keeps the vacuum counts) at mass mu, same budget B:")
for K in (1,8):
    for mu in (mp.mpf('0.1'),mp.mpf('0.01'),mp.mpf('1e-4'),mp.mpf('1e-8')):
        rows=tower+[(mu**2,2*K,K)]
        g,ch,ends=best(rows)
        print("  K=%d mu=%-6s induced z = %8.3f   fraction of z0 = %6.2f%%"%(K,mp.nstr(mu,2),float(ch),float(100*ch/z0)))
