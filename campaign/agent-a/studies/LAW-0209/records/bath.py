import csv
R=list(csv.DictReader(open('hann.csv')))
print('Hann rotatingOnly n lapse agree false joint maxReadability coordinateCenter199 coordinateCenter150')
for h in ['0','1']:
    for a in ['0','1']:
        V=[q for q in R if q['hann']==h and q['rotatingOnly']==a]
        P=[q for q in V if q['key']!='-1']; ref=V[-1]
        assert len(P)==21 and ref['key']=='-1'
        n=sum(q['agree']=='1' for q in P)
        k=sum(q['lapse']=='1' and q['agree']=='1' for q in P)
        print(h,a,len(P),sum(q['lapse']=='1' for q in P),n,n-k,k,max(float(q['pReadable']) for q in P),ref['ratio199'],ref['ratio150'])
