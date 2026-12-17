from therm import *
for gap in (1,2,3):
    for r in (A(1)/2,A(1)):
        z=2*A.pi()*r*gap
        n=int((A(10).log()/(1+(-z).exp()).log()).ceil().unique_fmpz())
        print('center gap',gap,'near' if r<1 else 'far','N for 90% one excitation',n)
print('center both 32768 ceiling ticks',int((read([A(1)/2])[2]*read([A(1)])[2]*10**10).upper().ceil().unique_fmpz()))
seq=[{k:v if k=='mode' else int(v) for k,v in row.items()} for row in csv.DictReader(open('data.csv'))]
print('mode panel N readable pooledLapse agree both false localLapse localFalse finiteMeanUpperTicks')
def result(rows):
    r=[x for x in rows if x['pooledLapse']>=0]
    y=sum(x['pooledLapse'] for x in r)
    a=sum(x['pooledAgree'] for x in r)
    z=sum(x['pooledAgree']*x['pooledLapse'] for x in r)
    k=sum(x['localLapse'] for x in r)
    print(len(rows),len(r),y,a,z,a-z,k,len(r)-k,(sum(x['readUpper'] for x in rows)+len(rows)-1)//len(rows))
for mode in ['fixed','poisson']:
    for old in [True,False]:
        x=[q for q in seq if q['mode']==mode and (q['r']==0)==old]
        print(mode,'main',end=' ');result(x)
        false=[q for q in x if q['priorAgree']==1 and q['priorLapse']==0]
        print(mode,'priorWrong',end=' ');result(false)
        if not old:
            for d in [2,4]:
                print(mode,d,end=' ');result([q for q in x if q['d']==d])
