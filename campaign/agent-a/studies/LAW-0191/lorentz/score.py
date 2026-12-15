import csv,numpy as np
def read(f):return list(csv.DictReader(open(f+'.csv')))
o=read('open')
s=read('state')
c=read('completion')
assert len(o)==76 and len(c)==624 and len(s)==36
assert all(float(r['stiff'])==float(r['bubbleMax'])==0 for r in o)
print('dense relative change range',*['%.7g'%f(float(r['fieldChange']) for r in o if r['test']=='dense') for f in (min,max)])
print('Ward error %.6g FD error %.6g'%(max(abs(float(x['stiff'])) for x in c if x['axis']=='grad'),max(float(x['fdError']) for x in c)))
print('N lambda Emean Bmean opposite magmatch allNeg allAxisOpp allAxisMatch bubbleOff bubbleSpace')
for n in (128,256,512):
    for lam in (.0,.01,1.,100.):
        rows=[x for x in c if int(x['N'])==n and float(x['lam'])==lam and x['axis']!='grad']
        groups=[{x['axis']:float(x['stiff']) for x in rows if int(x['rep'])==r} for r in range(12)]
        E=[x['E01'] for x in groups]
        B=[x['B12'] for x in groups]
        pairs=list(zip(E,B))
        def opposite(e,b):return e*b<0 and min(abs(e),abs(b))>1e-10
        def match(e,b):return opposite(e,b) and abs(abs(e/b)-1)<.05
        def total(f):return sum(f(e,b) for e,b in pairs)
        def allaxis(x,f):
            return all(f(e,b) for i,e in x.items() if i[0]=='E' for j,b in x.items() if j[0]=='B')
        def avg(key):return np.mean([float(x[key]) for x in rows])
        print('%d %g %.8g %.8g'%(n,lam,np.mean(E),np.mean(B)),total(opposite),total(match),
              sum(max(x.values())< -1e-10 for x in groups),sum(allaxis(x,opposite) for x in groups),
              sum(allaxis(x,match) for x in groups),'%.7g %.7g'%(avg('offNorm'),avg('spaceFrac')))
    u=[x for x in s if int(x['N'])==n]
    print('SJ N',n,'mean bubble/line %.7g Wspace %.7g max leakage %.7g'%(
        np.mean([float(x['bubbleRatio']) for x in u]), np.mean([float(x['WspaceFrac']) for x in u]),
        max(float(x['spaceLeak']) for x in u)))
