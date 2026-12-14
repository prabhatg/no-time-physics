"""Agent B check of the row-243 parity (S12, S21, S51 odd; all matter even).
Each of S12, S21, S51 changes the slot-1 charge by +1 or -1; no other listed singlet touches slot 1.
So the parity of any dressing word equals the slot-1 component of the mean-subtracted operator charge, mod 2.
Compute it for the five operators."""
def q(*fields,minus=()):
    v=[0]*5
    for f in fields:
        for c in f: v[int(c)-1]+=1
    for f in minus:
        for c in f: v[int(c)-1]-=1
    s=sum(v);assert s%5==0;m=s//5
    return [x-m for x in v]
ops={'up T2 T2 Hu(34)':q('2','2',minus=('34',)),'down T2 F12 Hd(34)':q('2','12','34'),
     'replacement F12 -> Hd(34)':q('12',minus=('34',)),'TFF T2 F12 F12':q('2','12','12'),'TTTF T2 T2 T2 F12':q('2','2','2','12')}
for k,v in ops.items():
    print(f'{k:28s} charge {v}  dressing parity {"odd (forbidden)" if (-v[0])%2 else "even (allowed)"}')
