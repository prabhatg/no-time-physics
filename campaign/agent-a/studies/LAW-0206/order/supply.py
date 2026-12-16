from counter import *
raw=source('original.csv')
high=source('ladder.csv')
read=source('readings.csv')
paid={}
for q in read:
    i=q['row'];B=q['B']
    if (i,B) in paid:continue
    x=(raw+high)[i]
    if i<len(raw):
        numbers=[x[k] for k in ('S','M','C','E','near','far')]+[len(original(x))]
    else:
        numbers=[x[k] for k in ('S','M','near','far')]+[x['Aonly']+x['Bonly']+x['AB']]
    assert sum(numbers)==q['attempts']
    cap=512*q['b']
    out=sum(min(cap,n) for n in numbers)
    missed=out-q['paid']
    assert missed>=0
    paid[i,B]=[cap*len(numbers),out,cap*len(numbers)-out,q['paid'],missed,max(numbers),cap]
print('group b runs budget incident unspent paid lost maxDemand individualCap')
for mode in ('fixed','poisson','ladder'):
    for b in ([1] if mode!='ladder' else [1,4,16,64]):
        cols=list(zip(*[p for (i,B),p in paid.items() if B==128*b and (raw+high)[i].get('mode','ladder')==mode and (raw+high)[i].get('b',1)==b]))
        print(mode,b,len(cols[0]),*map(sum,cols[:5]),max(cols[5]),min(cols[6]))
        assert max(cols[5])<=min(cols[6])
# Applicable at every b>=1. Eight independent phase ports across the two
# gaps and paths, and five masked channels. All means scale linearly.
p=(A(12)/25)**4
union=A(1279161+9801)/50000000-A(234639)/1250000000
far=(A(1)/4).atanh()/4/(2*A.pi()/3)
max_mu=max(h*p,h*p/4,2*h*union,2*h*far,A(128)*(1+A(98)/100))
assert max_mu<512
exponent=512*(512/max_mu).log()-512+max_mu
print('clip union bound at b=1,64 (ceil log10)')
for b in [1,64]:
    print(b,((A(13).log()-b*exponent)/A(10).log()).ceil().unique_fmpz())
