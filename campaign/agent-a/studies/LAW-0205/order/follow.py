from bounds import Poisson,countprob,armprob
from rate import A,rate,spec,tick
from shell import score
from math import ceil
from csv import DictReader
def slurp(path):
    return [{k:v if k=='mode' else int(v) for k,v in row.items()} for row in DictReader(open(path))]
def clock(d,t,x,y,u,v):
    if not x*y:return -1
    # Independent use of the physical volume readings
    a=(A(x)/u).root(t)
    b=(A(y)/v).root(t)
    e=abs(a/b/A(2).sqrt()-1)
    assert e<A('.1') or e>A('.1')
    return int(e<A('.1'))
def single(mu):
    law=Poisson(A(mu))
    return law.interval((9**4*mu+9999)//10000,(11**4*mu)//10000)
def bias(z):
    m=sum(z)/len(z)
    v=sum((x-m)**2 for x in z)/len(z)
    return [tick(m,10**6),tick(v.sqrt(),10**6)]
R=rate(spec,'T')
h=2*A.pi()*R/3
rows=slurp('original.csv')
print('mode sample countT radar spatial combined thermalWrong absolute4 blankT')
print('forced thermal',score(1,2,10**7))
for mode in ['fixed','poisson']:
    for original in [True,False]:
        p=[q for q in rows if q['mode']==mode and (q['r']==0)==original]
        flags=[]
        for q in p:
            d,t=q['d'],q['t']
            T=clock(d,t,q['S'],q['M'],q['hS'],q['hM'])
            radar=clock(d,t,q['C'],q['E'],q['hC'],q['hE'])
            assert T==q['countT'] and radar==q['radar']
            # Independent inverse tag estimate from the two marginal volumes.
            estimates=[]
            for key in ('inner','outer'):
                k=q[key]
                if k and k*2**t<=2*q['hE']:
                    estimates.append(A(0) if k*2**t==2*q['hE'] else (1-4*(A(k)/(2*q['hE'])).root(t//2)).sqrt())
            L=-1
            if len(estimates)==2:
                z=abs((estimates[1]-estimates[0])*25/6-1)
                assert z<A('.1') or z>A('.1')
                L=int(z<A('.1'))
            assert L==q['spatial']
            # Each common efficiency scales both near and far identically.
            for factor in [1,4,16,64]:
                report=score(q['near']*factor,q['far']*factor,10**7)
                assert report[-2:]==[q['lapse'],q['agree']]
            ok=False
            if d==4 and q['S']*q['M']:
                def absolute(k):
                    return (24*q[k]*q['N']/(A.pi()*R*q['h'+k])).root(4)
                ok=abs(absolute('S')*25/24-1)<A('.1') and abs(absolute('M')*25*A(2).sqrt()/24-1)<A('.1')
            flags.append([T==1,radar==1,L==1,min(T,L,q['dim'],q['lapse'],q['agree'])==1,
                          q['agree']==1 and q['lapse']==0,ok,T<0])
        print(mode,len(p),*map(sum,zip(*flags)))
print('bias ticks 1e-6 b mean/SDratioVol mean/SDratioChain mean/SDcalS mean/SDcalM')
for b in (1,4,16,64):
    p=[q for q in slurp('ladder.csv') if q['b']==b]
    assert all(q['S'] and q['M'] for q in p)
    v=[(A(q['S'])/q['M']).root(4)/A(2).sqrt()-1 for q in p]
    c=[A(q['HS'])/q['HM']/A(2).sqrt()-1 for q in p]
    y=b*h*(A(12)/25)**4
    print(b,*bias(v),*bias(c),*bias([A(q['HS'])/y.root(4) for q in p]),
          *bias([A(q['HM'])/(y/4).root(4) for q in p]))
z=1.6448536269514722
print('Gaussian diagnostic single and moving (station 4x)',ceil((z/.4)**2),ceil(1.25*(z/.4)**2))
for label,func in [('single',single),('pair',lambda m:countprob(4*m/(A(12)/25)**4))]:
    values=[func(m) for m in range(1,152)]
    first=next(i for i,p in enumerate(values,1) if p>A('.9'))
    assert all(p<A('.9') for p in values[:first-1])
    print(label,'first integer mean, probability ticks',first,tick(values[first-1]),'failures after through 151',
          [j for j in range(first+1,152) if values[j-1]<A('.9')])
# Chernoff bound on any larger real mean, including count zero
for label,factors in [('single',[(1,A(9)**4/10**4),(1,A(11)**4/10**4)]),
                      ('pair',[(1,A(8)/10),(1,A(12)/10),(4,A(84)/100),(4,A(116)/100)])]:
    def err(m):return sum((-m*k*(w*w.log()-w+1)).exp() for k,w in factors)
    assert (A(84)/120)>(A(9)/10)**4 and A(116)/80<(A(11)/10)**4
    n=next(i for i in range(1,500) if err(i)<A('.1'))
    print(label,'sufficient all larger means',n,'error upper ticks',tick(err(n))+1)
for b in (1,2,4):
    print('arm b and probability lower ticks',b,int((10**12*armprob(b*h)).lower().floor().unique_fmpz()))
J=rate(spec,'J')
# Omega=4/3, masses scale as 3/4, fixed cutoff.
shift=[(t0*9/16,s,d) for t0,s,d in spec]
T2,J2=[rate(shift,k) for k in ['T','J']]
print('fixed cutoff λT ratio, λJ ratio and J after common stress calibration ticks',tick(T2/R),tick(J2/J),tick((J2/J)/(T2/R)))
