import csv
d=list(csv.DictReader(open('thermal.csv')))
assert len(d)==1056
print('mode r0 rwa priorWrongOnly total readable lapse agree false joint')
for mode in ('fixed','poisson'):
    for old in [True,False]:
        for c in (0,1):
            for filt in ([0] if old else [0,1]):
                P=[q for q in d if q['mode']==mode and (q['r']=='0')==old and int(q['rwa'])==c and (not filt or q['oldwrong']=='1')]
                a=[q for q in P if q['agree']=='1']
                j=sum(q['lapse']=='1' for q in a)
                print(mode,int(old),c,filt,len(P),sum(q['lapse']!='-1' for q in P),sum(q['lapse']=='1' for q in P),len(a),len(a)-j,j)
