from instrument import measure
from device import ports, rules, route
import csv, json


def partitions(n):
    # Mask bit k indicates a cut after unit n-1-k.
    for mask in range(1<<(n-1)):
        path = []
        start = 0
        for i in range(1,n):
            if mask & (1<<(n-1-i)):
                path.append(i-start)
                start=i
        yield path+[n-start]

legacy = {(16,x) for x in range(8)}|{(15,x) for x in range(7)}|{(n,0) for n in range(2,17)}
summary = {}
with open('links.csv','w') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['rule','q','memory','N','x','residue_R_minus_L','dark','work','quadrature'])
    for rule in rules:
        for n in range(17):
            assert {route(rule,m,[n])[0] for m in range(17)}==set(range(17))
            assert route(rule,0,[n])==(n,n)
            assert route(rule,n,[0])==(n,0)
        failures=[0,0,0]
        for m in range(17):
            for n in range(2,17):
                for x in range(n):
                    for q in (1,2,3):
                        result = measure(*ports(rule,q,m,[x,n-x],[x+1,n-x-1]))
                        d = result[0]
                        if d:
                            failures[0]+=int(m==0 and (n,x) in legacy)
                            failures[1]+=int(m==0 and x<n-1)
                            failures[2]+=int(x==0)
                        # Sparse table. Store every nonzero and both diagnostic links.
                        if d or (m,n,x) in [(0,4,1),(2,2,0),(0,2,0)]:
                            w.writerow([rule,q,m,n,x,d,*[round(t,12) for t in result[1:]]])
        summary[rule]=dict(legacy_reset_fail=failures[0],ordered_reset_fail=failures[1],
                           every_input_empty_first_fail=failures[2])
        summary[rule]['ABC']=[q*route(rule,0,seq)[1]%17 for q,seq in enumerate([[4],[2,2],[1]*4],1)]
        summary[rule]['initial15_minus_initial0']=[q*(route(rule,15,[2])[1]-route(rule,0,[2])[1])%17 for q in (1,2,3)]

with open('streams.csv','w') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['total','first_mask','last_mask_inclusive',*[f'{r}_{q}' for r in rules for q in (1,2,3)]])
    misses = [0]*9
    for n in range(1,17):
        last=None
        for mask,seq in enumerate(partitions(n)):
            row = [measure(*ports(r,q,0,[n],seq))[0] for r in rules for q in (1,2,3)]
            for j,v in enumerate(row):
                misses[j]+=bool(v)
            if row!=last:
                if last is not None: w.writerow([n,start,mask-1,*last])
                last,start=row,mask
        w.writerow([n,start,mask,*last])
for j,r in enumerate(rules):
    summary[r]['misses']=misses[j*3:j*3+3]
print(summary)
open('result.json','w').write(json.dumps(summary,indent=2)+'\n')
