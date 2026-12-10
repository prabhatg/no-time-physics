"""Post-primary check. Find an endpoint potential without supplying Z as the answer."""
from collections import deque
from fractions import Fraction
import csv,itertools
from device import attempt,PORTS

def plus(p,q):
    return p[0]+q[0],p[1]+q[1]

def solve(shunt,gross,out):
    potential={(2,2,2):(0,0)}
    queue=deque(potential)
    required=set()
    conflict=False
    edges=0
    while queue:
        src=queue.popleft()
        for i,d in itertools.product(range(3+shunt),(1,-1)):
            dst,t=attempt(src,i,d)
            if not t:continue
            edges+=1
            amount=abs(t) if gross else t
            weight=[(amount,0),(-amount,0),(0,0),(0,-t)][i]
            candidate=plus(potential[src],weight)
            if dst not in potential:
                potential[dst]=candidate
                queue.append(dst)
            c,h=[a-b for a,b in zip(candidate,potential[dst])]
            if h:required.add(Fraction(-c,h))
            elif c:conflict=True
            out.writerow([shunt,int(gross),*src,*dst,PORTS[i],d,c,h])
    assert len(potential)==19
    result='none' if conflict or len(required)>1 else str(next(iter(required))) if required else 'any'
    print('projected graph, bypass / gross / vertices / directed edges / k:',shunt,int(gross),len(potential),edges,result)
    assert result==('none' if gross else '1' if shunt else 'any')
    if not gross:
        assert all(c+h==s[1]-2 for s,(c,h) in potential.items())

with open('cycles.csv','w') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow('bypass gross X Z Y nextX nextZ nextY port sign constant slope'.split())
    for bypass,absolute in itertools.product((0,1),repeat=2):
        solve(bypass,absolute,writer)
