"""Check the rank criterion over all integer dominant weights in the listed ranks."""
import z3 as z
tot=[0,0]
def check(label,status,*assumptions):
    s=z.Solver()
    s.add(*assumptions)
    found=s.check()
    assert found==status
    print(label,found)
    tot[int(found==z.sat)]+=1
for n in range(2,13):
    weight=z.Ints(' '.join('w%d'%i for i in range(n)))
    k=n//2
    shift=weight[k]
    dominant=[weight[i]>=weight[i+1] for i in range(n-1)]
    # At most k strictly positive and k strictly negative entries after the median shift.
    check('median n=%d'%n,z.unsat,*dominant,
          z.Or(z.Sum([z.If(w>shift,1,0) for w in weight])>k,
               z.Sum([z.If(w<shift,1,0) for w in weight])>k))
    delta=z.Int('delta')
    # The staircase highest weight defeats every smaller k.
    check('insufficient n=%d'%n,z.unsat,
          z.Sum([z.If(i>delta,1,0) for i in range(n)])<k,
          z.Sum([z.If(i<delta,1,0) for i in range(n)])<k)
    if n>=4:
        check('no Alt2 n=%d'%n,z.unsat,
              z.Sum([z.If(int(i<2)>delta,1,0) for i in range(n)])<=1,
              z.Sum([z.If(int(i<2)<delta,1,0) for i in range(n)])<=1)
r,x,y,d,f=z.Reals("r x y d f")
check('positive Wilson spatial block',z.unsat,x>0,d==1/(8+2*x),1-6*d<=0)
check('rounded 1/3 spuriously admissible',z.sat,0<r,r<1,3*f==r,f>=z.RealVal('0.3333333333333333'))
check('SU3 contact vs concentration',z.unsat,0<r,r<1,3*f==r,3*f>=1)
check('adjoint rival',z.sat,3*r==2,d==r/3,x==r*r/8,y==d*d,x!=y)
check('screening sign with one Dirac',z.unsat,x>=2,y==2-11*x,y>=0)
print('totals',tot)
