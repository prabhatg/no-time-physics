from heat import *
a=rows('heat.csv')
print('mode panel exposure2 n idealReadable lapse agree false joint finiteReadableUpperE-20 sites')
def report(P):
    R=[q for q in P if q['agree']!=-1]
    good=sum(q['both'] for q in R)
    yes=sum(q['agree'] for q in R)
    joint=sum(q['both']*q['agree'] for q in R)
    print(len(P),len(R),good,yes,yes-joint,joint,(sum(q['readable'] for q in P)+len(P)-1)//len(P),sum(q['eligible'] for q in P))
for mode in ['fixed','poisson']:
    for j in [0,2,1]:
        for old in [True,False]:
            P=[q for q in a if q['mode']==mode and (q['r']==0)==old and q['exposure2']==j]
            print(mode,'all',j,end=' ')
            report(P)
            if not old:
                print(mode,'previousWrong',j,end=' ')
                report([q for q in P if q['wrong']])
print('central radii, trials per up test for >=90% one excitation (short ideal ramp)')
for m,G in cases:
    for r in [A('.5'),A(1)]:
        _,x,y=statistics([r],A(m)/100,G,A('.5'))
        print(m,tick(r),int((-A(10).log()/x).ceil().unique_fmpz()))
