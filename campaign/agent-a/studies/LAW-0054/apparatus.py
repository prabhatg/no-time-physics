"""Explore enabled moves and measure strip positions, independent of predictions."""
import csv
def walk(f,x,w,brake,drain,strip,path,dark):
    moved=False
    if f and x<=3:
        moved=True
        yield from walk(f-1,x+2,w+1,brake,drain,strip,path+'F',dark)
    if x>=2:
        moved=True
        yield from walk(f,x-2,w-1,brake+2,drain,strip,path+'R',dark)
    if x>=3:
        moved=True
        for tag in ('LD' if dark else 'L'):
            yield from walk(f,x-3,w,brake,drain+3,strip+tag,path+tag,dark)
    if not moved:
        assert f==0 and len(strip)<=9
        yield path,x,w,brake,drain,strip
def end(strip,interact):
    # Free end implies zero force at every bond in the series.
    nodes=[0]
    prev='.'
    for s in strip.ljust(9,'.'):
        rest={'.':10,'L':11,'D':12}[s]
        if interact and prev==s=='D':
            rest-=1
        nodes.append(nodes[-1]+rest)
        prev=s
    return nodes[-1]
with open('observations.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('kind fuel path X winding brake drain strip bright span'.split())
    for kind in ('clean','bypass','neighbour'):
        for n in (0,1,2,3,5,7,9):
            for p,x,a,b,d,s in walk(n,0,0,0,0,'','',kind!='clean'):
                w.writerow([kind,n,p,x,a,b,d,s,s.count('L'),end(s,kind=='neighbour')])
