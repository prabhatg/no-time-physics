import z3 as z
def check(tag,expected,*conditions):
    s=z.SolverFor('QF_NRA')
    s.add(*conditions)
    res=s.check()
    print(tag,res)
    assert res==expected
    if res==z.sat:print('witness',*(f'{u.name()}={s.model()[u]}' for u in sorted(s.model(),key=str)))
x,y,d,e=z.Reals('arm armPrime offset offsetPrime')
# Common positive mean width normalized to unity.
check('two cross readings fix arm and offset',z.unsat,x>0,y>0,
      (1+d)**2-x*x==(1+e)**2-y*y,
      (1-d)**2-x*x==(1-e)**2-y*y,z.Or(x!=y,d!=e))
check('one crossing admits distinct arm',z.sat,x==z.Q(7,10),d==0,y==z.Q(14,25),
      (1+d)**2-x*x==(1+e)**2-y*y,1-e>y,1+e>y)
check('single timelike duration from a fixed-rate diamond',z.unsat,x>0,y>0,x**4==y**4,x!=y)
check('matched visible intensity',z.sat,x==1,y==z.Q(4,5),d==z.Q(2,5),0<e,e<=1,d*x**4==e*y**4)
check('bent clock with unchanged endpoints',z.unsat,1-z.Q(3,5)**2!=z.Q(4,5)**2)
check('arm excursion subluminal',z.unsat,2*(z.Q(7,10)-z.Q(14,25))>=z.Q(6,5))
P=2147483647;m=641308975
p=z.Q(m,P);q=z.Q((m*m+1)//2,P**2)
# No symmetry assumption on erasures. Each of eight words has its own surviving mass.
words=[z.Real('word'+str(i)) for i in range(8)]
def cells(t):return [1-3*p+3*p*p-t,p-2*p*p+t,p*p-t,t]
I=cells(p**3);L=cells(q)
def compatible(s,err=0,controls=True):
    conditions=[sum(words)==s]
    for i,w in enumerate(words):
        n=i.bit_count()
        conditions.extend([0<=w,w<=I[n],w<=L[n]])
    if controls:
        for j in (1,2,4,3,5,6):
            cell=sum(w for i,w in enumerate(words) if (i&j)==j)
            conditions.extend([cell>=s*(p**j.bit_count()-err),cell<=s*(p**j.bit_count()+err)])
    return conditions
s=z.Q(4,5);R=1-(q-p**3)/(p*p)
check('unobserved masks 80% delivery',z.sat,*compatible(s,controls=False))
check('exact controls 80%',z.unsat,*compatible(s))
rate=z.Real('rate')
check('above frontier',z.unsat,rate>R,*compatible(rate))
check('at frontier',z.sat,*compatible(R))
gap=(s-R)*p*p/s
check('minimum conditional drift',z.sat,*compatible(s,gap))
err=z.Real('error')
check('smaller conditional drift',z.unsat,err>=0,err<gap,*compatible(s,err))
