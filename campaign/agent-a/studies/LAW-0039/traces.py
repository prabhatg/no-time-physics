"""Instrument records for held cases. Each action references only a contact and one local fuel supply."""
import csv
from motor import contact,energy,CASES
first='ABBAB'*2
suffix='BABAB'*2

def trace(rec,name,program):
    i=j=a=b=wa=wb=refa=refb=t=0
    f,g=17,25
    prior=12
    for mode,word in program:
        rule=CASES[mode]
        p,qa,qb=rule
        switch=energy(p,i,j)-energy(prior,i,j)
        assert switch==0
        prior=p
        for idx,action in enumerate(word):
            t+=1
            (i,j),ok,waste=contact(rule,i,j,int(action=='B'))
            if action=='A':
                f-=1
                a+=ok
                wa+=waste
                refa+=not ok
            else:
                g-=1
                b+=ok
                wb+=waste
                refb+=not ok
            e=energy(p,i,j)
            assert f>=0 and g>=0 and e+wa+wb==(17-f)*qa+(25-g)*qb
            assert (i,j)==(a%4,b%6)
            rec.writerow([name,t,mode,action,int(ok),i,j,a,b,f,g,refa,refb,wa,wb,e,switch if idx==0 else 0])
    return (a,b,i,j,f,g,refa,refb,wa,wb)
with open('ledger.csv','w') as out:
    rec=csv.writer(out,lineterminator='\n')
    rec.writerow('run attempt contact action accepted i j teethA teethB fuelA fuelB refusedA refusedB wasteA wasteB field switching_work'.split())
    locked=trace(rec,'continuous',[('nominal',first),('nominal','B'*6),('nominal',suffix)])
    gap=trace(rec,'interrupted',[('nominal',first),('apart','B'*6),('nominal',suffix)])
    print('continuous',locked,'interrupted',gap)
    assert locked[:4]==(8,12,0,0) and gap[:4]==(8,18,0,0)
    assert locked[4:7]==gap[4:7] and locked[7]-gap[7]==6 and locked[8:]==gap[8:]
    for mode in ['nominal','alias','apart']:
        r=trace(rec,mode+'-AA',[(mode,'AA')])
        assert r[0]==(1 if mode=='nominal' else 2)
    for row in csv.DictReader(open('grid.csv')):
        for mode in ['hotA','hotB','alias','apart']:
            if tuple(map(int,[row[k] for k in ['period','QA','QB']]))!=CASES[mode]: continue
            vals=trace(rec,mode+'-positive',[(mode,row['positive'])])
            assert vals[:4]==((4,12,0,0) if mode=='hotB' else (8,6,0,0))
    with open('release.csv','w') as g:
        w=csv.writer(g,lineterminator='\n')
        w.writerow('A B remainingA remainingB wasteA wasteB'.split())
        adj={}
        for x in range(1,5):
            for y in range(1,5):
                r=trace(rec,f'release-{x}-{y}',[('nominal',first),('apart','A'*(4*x-4)+'B'*(6*y-6))])
                assert r[:4]==(4*x,6*y,0,0) and r[6:8]==(0,0)
                w.writerow([x,y,*r[4:6],*r[8:]])
                adj.setdefault(('A',x),set()).add(('B',y))
                adj.setdefault(('B',y),set()).add(('A',x))
        seen=set()
        todo=[('A',1)]
        while todo:
            v=todo.pop()
            if v not in seen:
                seen.add(v)
                todo.extend(adj[v])
        assert len(seen)==8
        print('separated support: 16 pairs, one component on',len(seen),'local readings')
