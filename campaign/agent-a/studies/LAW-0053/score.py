from collections import Counter
import csv
def read(name):
    with open(name+'.csv') as f:
        for row in csv.DictReader(f):
            yield {k:int(v) if v.lstrip('-').isdigit() else v for k,v in row.items()}
def estimate(meters,n):
    if '' in meters[:n]:
        return None
    return sum([10000,8000,8000][:n])-sum(meters[:n]) # units of 1/3 mark
pred={(r['mode'],r['j']):r for r in read('forecast')}
counts=Counter()
contrast=set()
with open('scores.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['trial','one_x3','two_x3','three_x3','one','two','three'])
    for i,r in enumerate(read('observations'),1):
        m,j=r['mode'],r['j']
        a=pred[m,j]
        assert (r['B']-r['A'],r['C']-r['A'],r['heat']+r['load'])==(200,0,70000)
        assert all(r[k]==a[k] for k in 'UVZ')
        if m=='bare' and j==1200:
            contrast.update(10000+e-r['u'] for e in (-6,6))
        values,labels=[],[]
        for n,label in enumerate(['one','two','three'],1):
            assert estimate([r[k] for k in 'UVZ'],n)==3*a[label]
            value=estimate([r[k] for k in 'uvz'],n)
            status='lost' if value is None else 'pass' if abs(value-3*j)<=6*n else 'fail'
            if status!='lost':
                assert (status=='pass')==(a[label]==j)
            counts[m,n,status]+=1
            values.append(value)
            labels.append(status)
        w.writerow([i,*values,*labels])
assert i==1200 and (min(contrast),max(contrast))==(3588,3612)
print('mechanism meters pass fail lost')
for m in sorted({k[0] for k in counts}):
    for n in range(1,4):
        print(m,n,*(counts[m,n,s] for s in ['pass','fail','lost']))
print('contrast',min(contrast),max(contrast))
