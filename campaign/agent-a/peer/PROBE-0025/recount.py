"""Independent Agent A reconstruction. Supply Agent B PROBE-0025 directory as argv[1]."""
import sys,math,os,io,tarfile,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(sys.argv.pop(1))
sys.path.insert(0,str(root))
from verify_public import Counter,rows,sha,hashlib,json,csv,rc
assert sha('reveal/ledger.csv')=='9507fd7d41e56a9dbe70fb6e9d99ffd3fb3406ed982c54f6e9dbb060b7b8d0c6'
assert sha('reveal/hidden.json')=='1c366012df3b3f73bfbc2dec6a7c520bc6b2c775676f6152601ed31fcd3ea6dc'
assert sha('escrow/sealed-escrow.tar.enc')=='6a157662222704ce013b26474ad5044df2d198bfa7a041b489c63154fff01233'
b=bytes.fromhex(Path('reveal/seed-b.txt').read_text())
assert hashlib.sha256(b).hexdigest()=='92a25c4b37ec0428d4e13c9d134cb7c91fb10d52dd4dfe74d36851f9ec4af756'
seeds=json.load(open('held/seeds.json'))
assert seeds['agent_a_seed_hex']=='9e214a788a7c231d5a6f405ac6c6c8aafe834d0d25f7ec3755242b86b430e798'
assert hashlib.sha256(b+bytes.fromhex(seeds['agent_a_seed_hex'])).hexdigest()==seeds['joint_seed_hex']
tar=subprocess.check_output('openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in escrow/sealed-escrow.tar.enc -pass file:reveal/escrow-key.txt'.split())
with tarfile.open(fileobj=io.BytesIO(tar)) as t:
    for name in ['hidden.json','seed-b.txt']:
        e=next(x for x in t if Path(x.name).name==name)
        assert t.extractfile(e).read()==Path('reveal',name).read_bytes()
cfg=json.load(open('reveal/hidden.json'))
assert cfg['law']=='common'
print('Verified config, seed B, joint seed in B then A order, ledger, public, calls, summary, escrow hash and escrow contents.')
def u(a,b):
    angle=abs(3*a-2*b)%12
    return min(angle,12-angle)**2
def reconstruct(l):
    order=int(l['w'],16)
    switch=int(l['o'],16)
    count=int(l['n'])
    assert order.bit_length()<=count and switch.bit_length()<=count
    steps=[0,0]
    fuel=[17,25]
    heat=[0,0]
    no_contact=0
    for j in range(count):
        side=(order>>j)&1
        off=(switch>>j)&1
        assert fuel[side]>0
        fuel[side]-=1
        if off!=no_contact:assert u(*steps)==0
        no_contact=off
        cost=(14,11)[side]
        before=u(*steps)
        steps[side]+=1
        diff=0 if off else u(*steps)-before
        if diff>cost:
            diff=0
            steps[side]-=1
        heat[side]+=cost-diff
    a,b=steps
    ra,rb=17-fuel[0]-a,25-fuel[1]-b
    assert (a,b,ra,rb)==tuple(int(l[x]) for x in ('a','b','ref_a','ref_b'))
    assert sum(heat)+(0 if no_contact else u(a,b))==14*(a+ra)+11*(b+rb)
    loss=int(l['miss_c']);f=int(l['miss_f'])
    assert 0<=loss==int(l['miss_e'])<=b and 0<=f<=rb and int(l['slips'])==0
    return (a%4,b%6,*fuel,*heat,(b-loss)%7,(b-loss)%5,(rb-f)%11),b,loss,f,rb
total=Counter()
group={label:Counter() for label in ('primary','shifted')}
cells=Counter()
with open('reveal/ledger.csv') as stream:
    for p,r,l in zip(rows('public'),rows('calls'),csv.DictReader(stream),strict=True):
        public,b,loss,f,rb=reconstruct(l)
        assert public==tuple(map(int,p.values()))
        arm=l['arm'];ct=group[arm]
        ct['units']+=1
        total.update(units=1,loss=loss,accepted=b,f=f,refused=rb)
        ct['R1_wrong']+=int(r['R1'])!=b
        for name in ('V','VF','V25','R2'):
            status=r[name]
            ct[name,status]+=1
            ct[name,'wrong']+=status=='C' and int(r['t'])!=b
            ct[name,'wrong_decoded']+=status!='I' and int(r['t'])!=b
            if status=='C':
                t=int(r['t'])
                cells[arm,name,min(3,t//6),min(3,(25-int(p['fuel_b'])-t)//6)]+=1
print('Reconstructed',dict(total))
assert total['units']==36000
for arm,ct in group.items():
    n=ct['units']
    print(arm,n,'R1 errors',ct['R1_wrong'])
    for i,name in enumerate(('V','VF','V25','R2')):
        print(name,'called, wrong, inconclusive, uncovered, uncertified, wrong before coverage',
              *[ct[name,k] for k in ('C','wrong','I','O','U','wrong_decoded')])
        if i>1:continue
        assert ct[name,'wrong']==0 and ct[name,'wrong_decoded']==0 and ct[name,'C']>0
        upper=-math.expm1(math.log(.01)/ct[name,'C'])
        print('One-sided pooled 99%% upper bound on risk among calls %.8f'%upper)
        if arm=='primary':
            train=60000-sum(rc[i].values())
            test=ct[name,'I']
            pooled=(train+test)/(60000+n)
            z=(test/n-train/60000)/math.sqrt(pooled*(1-pooled)*(1/n+1/60000))
            assert abs(z)<3.2905
            print('Inconclusive z %.6f'%z)
print('PASS for both primary instruments. Zero decoded errors implies zero in every certified cell.')
