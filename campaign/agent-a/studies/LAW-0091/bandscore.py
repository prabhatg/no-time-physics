import json
locked=json.load(open('band-lock.json'))
rows=json.load(open('chains.json'))
print('L J u left right trapped bound-error far-error full-right return-rise')
for i,r in enumerate(rows):
    j,u,a,b,p=locked[i%9]
    assert abs(a+b+p-1)<1e-9
    assert j==r['J'] and u==r['u']
    obs=r['shots'][0]
    print(r['N'],j,u,*[round(x,9) for x in (a,b,p,abs(p-r['trapped']),max(abs(a-obs[0]),abs(b-obs[4])),obs[3],r['returnRise'])])
for k in range(0,9,3):print('split',locked[k][0],abs(locked[k][3]-locked[k+2][3]))
