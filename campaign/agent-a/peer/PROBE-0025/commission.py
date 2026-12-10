"""Reconstruct each motor from the public bit masks, least significant bit first.
No import from either implementation of the generator or the reader.
The input hash prevents accidental application to any held case.
"""
import csv,collections,sys,hashlib
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else 'commissioning/units.csv')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='8894361faea7680e92a292140070e61bd3d037400810055df7f1f85ac436a00c'
tot=collections.Counter()
hist=collections.Counter()
rc=[collections.Counter(),collections.Counter()]
def energy(a,b):
    return ((3*a-2*b+6)%12-6)**2
for n,w,o,c,e,f in list(csv.reader(p.open()))[1:]:
    n,c,e,f=map(int,(n,c,e,f))
    w,o=int(w,16),int(o,16)
    a=b=off=0
    for k in range(n):
        side=w>>k&1
        unplug=o>>k&1
        if unplug!=off:
            assert energy(a,b)==0
        off=unplug
        if unplug or energy(a+1-side,b+side)-energy(a,b)<=(14,11)[side]:
            a+=1-side;b+=side
    s=w.bit_count(); r=s-b
    assert 0<=b<=s<=25 and n-s<=17
    mc=(b-c)%7;me=(b-e)%5;mf=(r-f)%11
    # 15 and 21 are the two idempotents for moduli 7 and 5.
    deficit=(15*mc+21*me)%35
    hist[deficit]+=1
    if mc and me:
        tot['common']+=deficit<=b
        tot['free']+=deficit<=b and o==0
        tot['gain']+=35-deficit<=r
    elif mc or me:tot['single']+=1
    tot.update(units=1,losses=deficit,acc=b,ref=r,floss=mf,denom=b*(b-1),pairs=deficit*(deficit-1))
    for i in (0,1):
        vals=[v for v in range(b%6,s+1,6) if v%7==c and v%5==e and (not i or (s-v)%11==f)]
        if vals:
            v,=vals
            tot['errors'+str(i)]+=v!=b
            rc[i][min(v//6,3),min((s-v)//6,3)]+=1
assert tot['units']==60000 and not tot['errors0'] and not tot['errors1']
assert max(hist)==5 and tot['single']==hist[5]
assert all(v>=0 for v in hist.values())
print('Units, advances, refusals:',tot['units'],tot['acc'],tot['ref'])
print('Common, uninterrupted common, single, gain:',tot['common'],tot['free'],tot['single'],tot['gain'])
print('Losses 0 to 5:',*[hist[i] for i in range(6)])
print('Total lost advances and refusal residues:',tot['losses'],tot['floss'])
print('V then VF: cells, covered cells, decoded, covered')
for cells in rc:
    print(len(cells),sum(c>=1500 for c in cells.values()),sum(cells.values()),sum(c for c in cells.values() if c>=1500))
q=tot['losses']/tot['acc']
print('q',q,'qF',tot['floss']/tot['ref'],'pairs obs / expected common',tot['pairs']/2,tot['denom']*q*q/2)
