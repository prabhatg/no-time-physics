"""Independent checks of the compact decisions cited in the report."""
from ast import literal_eval
import json
from flint import arb as A,ctx
ctx.prec=126
with open('witness.json') as src:
    data,_=json.load(src)
assert sum(r['edges'] for r in data)==37249
assert sum(r['n'] for r in data)==3840
assert 'total 37249 53' in open('deck.log').read().splitlines()
assert len(open('coherent.log').readlines())==4
assert open('coherent.log').readlines()[-1].strip()=='large row bound 2'
for r in open('cost201.log'):
    t=r.split()
    if t[1]!='all':continue
    # Reconstruct outward overlap from the lower 10^-24 tick.
    t0=int(t[8])
    miss,hit=int(t[-3]),int(t[-1])
    hi=A(t0+1)/10**24;lo=A(t0)/10**24
    assert (1-hi)**(2*(miss*9999//10000))>A(19)/100
    assert 37249*180*(1-lo)**(hit*10001//10000+1)<A(45)/1000
bath=[s.split(maxsplit=3) for s in open('bath.log') if s.startswith('10000000 ')]
assert len(bath)==8
assert sum(s[3].strip()=='empty' for s in bath)==1
for N,d,n,q in bath:
    if q.strip()=='empty':continue
    x,y,z,a,b=literal_eval(q)
    assert not a and b and 100*(max(x,y,z)+1)<101*min(x,y,z)
    assert max(x,y,z)+1<18*10**6 or min(x,y,z)>22*10**6
print('Agreed on the event count, cover count, family budget and all three thermometers')
