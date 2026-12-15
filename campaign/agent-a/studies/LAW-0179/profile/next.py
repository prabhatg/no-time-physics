import evaluate as E,sys,json,numpy as np
n=1536
cases=[]
for i,(k,p) in enumerate([('flat',None),('thinned',.8),('biased',.8),('thinned',.95)]):
    rng=np.random.default_rng(179396+i)
    for j in range(8):
        A=E.cloud(n,rng) if p is None else E.blocks(n,p,k,rng)
        r,c=E.score(A)
        cases.append((k+str(p),j,r,c))
rows=E.trial(cases)
with open(sys.argv[1],'w') as f:
    for case,row in zip(cases,rows):
        h=[v for i,v in case[2][2].items() if i>0]
        passes=bool(row[0][3] and n*max(h)**2>=9*sum(h)**2)
        print(case[0],case[1],'%d %.6f %d %d'%(row[0][3],row[1]*np.sqrt(n),passes,row[0][4]))
        print(json.dumps([case,row,passes],separators=(',',':')),file=f)
