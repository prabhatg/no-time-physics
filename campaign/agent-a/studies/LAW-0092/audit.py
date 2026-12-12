import numpy as np,math,json
from evolve import make,splitter
from fractions import Fraction as Q
Y=np.array(json.load(open('observed.json')))
L=np.array(json.load(open('locked.json')))
assert np.max(abs(Y[...,:10]-L))<1e-8
assert np.max(abs(Y[:,:,1,:,:5]-Y[:,:,2,:,:5]))<1e-8
assert np.max(abs(Y[:,:,0,:,10]-Y[0,0,0,0,10]))<1e-8
assert Y[:,:,:2,:,9].max()<2*math.log(15) and Y[:,:,2,-1,9].min()>2*math.log(15)
# Entire occupation transferred through a chain of otherwise empty modes.
def carry(n,steps,s):
    # Propagate local number permutations with a sign on one physical edge.
    slots=[n]+[0]*steps
    amp=1
    for j in range(steps):
        if j==steps//2:amp*=s**slots[j]
        slots[j+1],slots[j]=slots[j],slots[j+1]
    assert slots==[0]*steps+[n]
    return amp
for dx,dy in [(8,4),(1,3),(8,-4),(1,-3)]:
    assert (dx-5)**2+dy**2==25
    print('survey',dx,dy,'span squared',Q(dx*dx+dy*dy,25))
for j,n in enumerate([0,1,3,7]):
    for v,s in enumerate((1,-1)):
        lab,z,u=make(n,s);m=len(z)
        l,r,c=[splitter(lab,x) for x in ['left','right','source']]
        assert np.allclose(l@r,r@l)
        # For unequal physical link counts, only the signed link matters.
        for left,right in [(2,5),(6,1),(1,9)]:
            D=np.diag([carry(a,left,1)*carry(b,right,s)*carry(k,left+1,1)*carry(h,right+3,1) for k,h,a,b in lab])
            assert np.allclose(D@r@l@D@c,u)
        joint=np.diag([(-1)**(h+b) for k,h,a,b in lab])
        assert np.allclose(joint@D@l@r@D@joint@c,u)
        # Rephase internal modes, including the local gates; compare complete map.
        B=np.diag([np.exp(1j*(.331*k-.772*h+.04*a+.715*b)) for k,h,a,b in lab])
        assert np.allclose((D@B.conj().T)@(B@l@r@B.conj().T)@(B@D)@c,u)
        # First-shot parity including both boundaries.
        diag=np.array([(-1)**(a+b) for k,h,a,b in lab])
        obs=u.T@np.diag(diag)@u
        sector=[i for i,(k,h,a,b) in enumerate(lab) if a==1 and b==0]
        T=obs[np.ix_(sector,sector)]
        path=np.diag([.5]*n,1);target=s*(path+path.T)
        assert np.allclose(T,target)
        assert max(abs(T.diagonal()))<1e-10
        weighted=z@obs@z
        assert abs(weighted-Y[j,v,0,0,4])<1e-9
        # Mark left vs right. Tracing the marker or randomizing reference phase kills the cross term.
        split=c@z
        distinguish=np.array([b for k,h,a,b in lab])
        tagged=np.vstack([split*(distinguish==k) for k in [0,1]]).T
        forward=D@l@r@D
        assert abs(np.sum(diag[:,None]*(forward@tagged)**2))<1e-9
        assert abs((forward@tagged.sum(axis=1))**2@diag-weighted)<1e-9
        # Separate environment carries the divert flag. No signal branch lost from normalization.
        miss=np.sqrt(1/8);ok=np.sqrt(7/8)*(u@z)
        assert abs(miss**2+ok@ok-1)<1e-10
        print(n,s,'parity, launch control, sharp, marked, token upper bound',weighted,(ok**2)@diag,T[0,0],0,np.linalg.eigvalsh(T)[-1])
        for track in Y[j,v]:
            for row in track:
                a=row[2]+row[3];b=row[1]+row[3]
                assert abs(row[7]+a-b)<1e-8 and abs(row[8]+a+b-n-1)<1e-8
                assert abs(row[16]-.75*(a/5+b/7))<1e-8
                assert abs((8-.75/5)*a+(8-.75/7)*b+row[16]+8*row[8]-8*(n+1))<1e-8
# Exact positive pivots of 99 I - 50 adjacency prove no .99 at N<=20.
prev,det=1,99
for size in range(2,23):
    prev,det=det,99*det-2500*prev
    assert det>0 if size<=21 else det<0
print('determinants at N=20 and 21',prev,det)
# A constructive rational-amplitude witness at N=21.
x=[round(10000*math.sin(math.pi*k/23)) for k in range(1,23)]
a=sum(a*b for a,b in zip(x,x[1:]));b=sum(t*t for t in x)
assert 100*a>99*b
print('witness',x,a,b,a/b)
for n in range(60):
    C=[math.sqrt(math.comb(n,k)*.5**n) for k in range(n+1)]
    p=sum(x*y for x,y in zip(C,C[1:]))
    if p>.99:
        print('first supplied splitter above .99',n,p)
        break
print('max entropy deviation closed',np.max(abs(Y[:,:,0,:,10]-Y[0,0,0,0,10])))
print('largest copied vs returned, receipt four',np.max(abs(Y[:,:,0,3,4]-Y[:,:,1,3,4])))
print('max record error fresh vs logged',np.max(abs(Y[:,:,1,:,5]-Y[:,:,2,:,5])))
print('32nd pass closed vs logged',Y[1:,:,0,-1,4],Y[1:,:,1,-1,4])
