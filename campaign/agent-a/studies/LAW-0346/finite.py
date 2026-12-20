from math import exp
from itertools import combinations, product
def W(v):return exp(-v)*(1-9*v+8*v*v-4*v**3/3)
def W2(v):return exp(-v)*(35-49*v+16*v*v-4*v**3/3)
def allorders(n):
    pairs=list(combinations(range(n),2))
    for bits in product((0,1),repeat=len(pairs)):
        E={p for p,b in zip(pairs,bits) if b}
        if all((i,k) in E for i,j in E for b,k in E if b==j): yield sorted(E)
def intervals(E):
    return {(a,b):[j for i,j in E if i==a and (j,b) in E] for a,b in E}
def action(w,I):
    return sum(w)-sum(w[a]*w[b]*W(sum(w[t] for t in L)) for (a,b),L in I.items())
def mixed(w,I,i,j):
    # i,j incomparable, hence neither is an endpoint of any common contributing term
    return -sum(w[a]*w[b]*W2(sum(w[t] for t in L)) for (a,b),L in I.items() if i in L and j in L)
with open('finite.dat','w') as out:
    print('dose n order_index left right common_intervals Hessian',file=out)
    for dose in [.01,.1]:
        for n in range(1,6):
            w=[dose]*n
            hits=0
            seen=0
            inc=0
            for r,E in enumerate(allorders(n)):
                I=intervals(E)
                nonzero=0
                for i,j in combinations(range(n),2):
                    if (i,j) in E:continue
                    inc+=1
                    h=mixed(w,I,i,j)
                    pairs=sum(i in L and j in L for L in I.values())
                    assert (h<0)==bool(pairs)
                    if pairs:
                        print(dose,n,r,i,j,pairs,'%.12g'%h,file=out)
                        nonzero+=1
                hits+=nonzero
                seen+=int(nonzero>0)
            print('dose n orders incomparable hits affected',dose,n,r+1,inc,hits,seen)
            if n==4:assert hits==1
        D=intervals([(0,1),(0,2),(0,3),(1,3),(2,3)])
        w=[dose]*4
        target=mixed(w,D,1,2)
        errors=[]
        for step in [1e-4,1e-5,1e-6]:
            fd=sum(i*j*action([dose,dose+i*step,dose+j*step,dose],D) for i,j in product([-1,1],repeat=2))/(4*step**2)
            errors.append(abs(fd/target-1))
        print('diamond',dose,'%.9g'%target,*['%.5g'%x for x in errors])
        assert min(errors)<1e-5
        # Incomparable simultaneous endpoints above one isolated precursor cell.
        # Each sees exactly its precursor count, with the root itself planted.
        for past,top in [(dose,dose),(dose,0),(0,dose)]:
            probs=[exp(-past)]
            for n in range(1,24):probs.append(probs[-1]*past/n)
            mean=sum(p*(1-n) for n,p in enumerate(probs))
            cov=sum(p*(1-n-mean)**2 for n,p in enumerate(probs))
            assert abs(cov-past)<1e-14
            print('past top covariance H12',past,top,'%.10g %.10g'%(cov,-past*top*W2(2*dose)))
