# Agent B independent checks for LAW-0183 (PR #401)
import numpy as np, itertools
def a_of(m): return 8*np.arcsinh(m/2)
def bface(m): return 1/(np.cosh(a_of(m))-1)
mob=.0422909
print("== 1. Was one correction factor enough? ==")
q=lambda m: 4*np.pi*(bface(m)+mob)
for m,meas,err,lab in [(.0668,143.03,5.58,"force"),(.0668,145.83,.80,"twist"),(.10652,53.55,1.86,"force"),(.10652,54.93,None,"twist")]:
    s="" if err is None else ", B's prediction 137.036 is %.1f errors away"%(abs(meas-137.036)/err) if m==.0668 else ""
    print("m=%.5f quadratic %.3f, measured %s %.2f, Z=%.4f%s"%(m,q(m),lab,meas,q(m)/meas,s))
print("A: Z = 5.32 at .215; local curvature correction 1.44")
print("Z rises from about 2.4 to 2.56 to 5.32 as the square mass approaches the stiffness loss")
print("\n== 2. Axis permutations plus one reflection ==")
def gen_group(gens):
    G={tuple(np.eye(4,dtype=int).flatten())}; frontier=list(G)
    while frontier:
        new=[]
        for g in frontier:
            M=np.array(g).reshape(4,4)
            for h in gens:
                P=tuple((M@h).flatten())
                if P not in G: G.add(P); new.append(P)
        frontier=new
    return G
perms=[np.eye(4,dtype=int)[list(p)] for p in [(1,0,2,3),(1,2,3,0)]]   # transposition and 4-cycle generate S4
R=np.diag([-1,1,1,1])
print("|<S4>| =",len(gen_group(perms)))
print("|<S4, one reflection>| =",len(gen_group(perms+[R])),"(hyperoctahedral group B4 has 2^4*4! = 384)")
S3=[np.eye(4,dtype=int)[list(p)] for p in [(0,2,1,3),(0,2,3,1)]]  # permute space only
print("|<S3 on space, time reflection>| =",len(gen_group(S3+[R])),"-> time stays distinct without permutations that move it")
print("\n== 3. The causal cone of a product of d chains ==")
for d in [2,3,4]:
    # orthant x_i>=0; time = sum x_i / sqrt(d) along (1..1)/sqrt(d); spatial reach at unit time is a regular (d-1)-simplex
    n=np.ones(d)/np.sqrt(d)
    V=np.eye(d)*np.sqrt(d)            # vertices of the section sum x = sqrt(d)*... at time 1
    V=V/ (V@n)[:,None]                # put each generator at unit time
    sp=V-np.outer(V@n,n)              # spatial parts
    vmax=np.linalg.norm(sp,axis=1).max()
    c=sp.mean(axis=0)
    # inradius of the simplex: distance from centroid to a facet (centroid of the other vertices)
    if d==2: vmin=vmax
    else:
        facet=np.array([np.delete(sp,i,axis=0).mean(axis=0) for i in range(d)])
        vmin=np.linalg.norm(facet-c,axis=1).min()
    print("d=%d chains: fastest/slowest signal speed in the orthant cone = %.4f (generator speed %.4f)"%(d,vmax/vmin,vmax))
print("Two chains give exactly the 1+1 Minkowski cone in null coordinates; four chains give a tetrahedral cone with speeds differing by 3.")
