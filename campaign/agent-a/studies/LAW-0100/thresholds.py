from production import *
from stress import weight
from collections import Counter
from math import log
d=json.load(open('inputs.json'))['NuFIT_6.0_IC19_NO']
# label, mass in GeV, real bosons, Weyl fermions, spin-one species, logarithmic mass slope
def fields(k=0):
    yield 'h',h,1,0,0,k
    yield 'W',p['W'],6,0,2,k-1
    yield 'Z',p['Z'],3,0,1,k-1
    yield 's_portal',m,N,0,0,k
    yield 'photon_gluons',0,18,0,9,0
    yield 'TeV',1000,100,56,0,0
    for f in ['u','d','s','c','b','top','electron','muon','tau']:
        yield f,p[f],0,(2 if f in ['electron','muon','tau'] else 6),0,k
    for i,mu in enumerate([0,sqrt(d['d21'][0])*1e-9,sqrt(d['d31'][0])*1e-9]):
        yield 'nu'+str(i),mu,0,2,0,k
def count(gluons=True):
    diff=Counter()
    for i,x,b,f,w,k in fields():
        diff[x]+=b-2*f
    if not gluons:diff[0]-=16
    print('signed at each mass',sorted(diff.items()))
    plus=sum(max(a,0) for a in diff.values())
    if not gluons:
        assert sum(diff.values())==-16
        print("unmatched total -16, impossible for chiral additions alone")
        return
    assert sum(diff.values())==0
    # each new Weyl contributes two entries at one mass. Odd unmatched slots need scalar padding.
    new={x:(a+1)//2 for x,a in diff.items() if a>0}
    needed={x:2*new.get(x,0)-a for x,a in diff.items()}
    print('positive states, min extra Weyl, extra real scalars',plus,sum(new.values()),sum(needed.values()))
    assert sum(needed.values())==2*sum(new.values()) and min(needed.values())>=0
def logdet(k,mu):
    V=grad=trace=0.
    for i,x,b,f,w,a in fields(k):
        if not x:continue
        z=(b-2*f)*x**4/(64*pi**2)
        l=2*log(x/mu)-(5/6 if w else 1.5)
        V+=z*l;grad+=a*z*(4*l+2);trace+=64*pi**2*z
    return V,grad,trace
def spectral(E):
    out=np.zeros(3)
    for label,x,b,f,w,_ in fields():
        a=weight(x/E)
        out+=a*np.array([b if not w else 0,f/2,w])
    return out
if __name__=='__main__':
    print('lambdaH g2 gY topY',h*h/(2*v*v),2*p['W']/v,2*sqrt(p['Z']**2-p['W']**2)/v,sqrt(2)*p['top']/v)
    print('tree false to true',-h*h*v*v/8)
    for flag in [True,False]:count(flag)
    for mu in [h/2,h,2*h]:
        for k in (0,1,-1):
            V,G,S=logdet(k,mu)
            tree=-k*h*h*v*v/2
            # Canonical real coordinate sqrt(6) Mp Re u.
            stiff=6*M*M*p['m32']**2
            print('mu k V slope StrM4 tree_slope displacement with/without loop tadpole subtraction',
                mu,k,V,G,S,tree,-(G+tree)/stiff,-tree/stiff)
    print('single h tadpole in m2 at mu=h relative tree',-L*h*h/(32*pi*pi*m*m))
    for a,b in zip(B['basin_e3'],B['basin_d21']):
        print('profile central ratios',a/d['s13'][0],b/d['d21'][0],'constant Yukawa dln gap2 per dln v',2)
    # Three families. y=6Y. Sum over left Weyl representations.
    y=np.array([1,-4,2,-3,6,0]);n=np.array([6,3,3,2,1,1])
    print('per family Y,Y3,SU3Y,SU2Y',n@y,n@y**3,2*y[0]+y[1]+y[2],3*y[0]+y[3])
    print('Witten doublet count',3*4+2,'R6 phases before breaking',6%6,(4-2)%6,
        'after R2',6%2,(4-2)%2)
    rows=[]
    for E in sorted(set([10.,100.,200.,300.,500.,1000.,2500.,3000.,*np.geomspace(10,3000,220)])):
        z=spectral(E)
        rows.append([E,*z,sum(z)])
        if E in [10,100,200,300,500,1000,2500,3000]:print('E scalar Dirac vector total',E,z,sum(z))
    np.savetxt('response.csv',rows,fmt='%.11g',delimiter=',',header='E_GeV,scalar,fermion,vector,total',comments='')
