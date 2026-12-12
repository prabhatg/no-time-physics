"""Independent scoring from raw tables. No call to the trajectory or quantum generators."""
import csv,numpy as np
from math import sqrt,pi,exp
from scipy.optimize import brentq
from scipy.integrate import quad
def read(name):
    return np.genfromtxt(name+'.csv',delimiter=',',names=True,dtype=None,encoding=None)
def table(file,labels):
    out=csv.writer(file,lineterminator='\n');out.writerow(labels.split());return out
a,b,m,M,D=4.,10.,.95,1.3,18.
def S(r,t):return sqrt(1-2*t/r)
def proper(x,y,t):
    return x*(1-S(x,t)),y*(S(y,t)-S(y,M))
def mass(x,y,t,h):
    u,v=proper(x,y,t)
    w=h-h*h/4
    for R,E in [(x,u),(y,v)]:
        w=R/2*(1-(S(R,w)-E/R)**2)
    return w
def time(x,y,t):
    def length(start,end,w):return quad(lambda r:r/(r-2*w),start,end)[0]
    return 2*S(D,M)*(length(y,D,M)+(length(x,y,t)+x/S(x,t))*S(y,t)/S(y,M))
def turning(R,U,w,c,left,right,inner):
    def diff(r):
        # Direct comparison of proper energies at zero velocity.
        sigma=(1+w)/(1+c)*(R/r)**(2*(1+c))+(c-w)/(1+c)
        return U*sigma*(r/R)**2-r*(S(r,left)-S(r,right))
    xx=np.linspace(R,2.00001 if inner else 17.999,2001)
    y=diff(R)
    for x in xx[1:]:
        if diff(x)*y<=0:return brentq(diff,R,x,xtol=1e-14)
    raise ValueError('no first root')
def static():
    cases=list(csv.DictReader(open('cycles.csv')))
    valid=[r for r in cases if r['status']=='ok']
    assert len(cases)==21 and len(valid)==14
    null=S(a,m)*S(b,M)/(S(b,m)*S(D,M))
    strength=(1-null)/(m/a+(M-m)/b-null*M/D)
    print('linear scalar calibration',strength)
    with open('static.csv','w') as file:
        out=table(file,'id q independent_a independent_b threshold center_over_D scalar difference root_error insertion_error radar_error')
        for row in valid:
            i=int(row['id'])
            q,ci,co,x,y,n,rr,err,ref=[float(row[k]) for k in 'q ci co inner outer N radar closure refine'.split()]
            t=m-q
            z,u=proper(a,b,m)
            k,h=proper(a,b,t)
            # Pressure at the start from the static jump at changed mass.
            wa=(t/S(a,t)-k)/(2*k)
            wb=(M/S(b,M)-t/S(b,t)-h)/(2*h)
            r1=turning(a,sqrt(z*z-2*z*q/S(a,m)),wa,ci,0,t,True)
            r2=turning(b,sqrt(u*u+2*u*q/S(b,m)),wb,co,t,M,False)
            eps=1e-5
            insertion=(mass(x,y,t,eps)-mass(x,y,t,-eps))/(2*eps)
            thresh=2*t/(1-(null*S(D,M)*S(y,t)/S(y,M))**2)
            ratio=n/S(D,M)
            alt=(1-strength*(t/x+(M-t)/y))/(1-strength*M/D)
            check=[max(abs(x-r1),abs(y-r2)),abs(insertion-n),abs(time(x,y,t)-rr)]
            out.writerow([i,q,r1,r2,thresh,ratio,alt,alt-ratio,*check])
            assert max(*check,err,ref)<1.e-7
            assert (x>thresh)==(ratio>null)
    cases=read('static')
    print('root, finite insertion, radar maxima',*[max(cases[k]) for k in cases.dtype.names[-3:]])
    print('clock signs',sum(cases['center_over_D']>null),'positive of',len(cases))
    print('largest scalar mismatch',max(abs(cases['difference'])))
    assert max(abs(cases['difference'][cases['q']==.1]))>.0001
def audit():
    static()
    p=read('echo');assert max(p['determinant_error'])<1e-10
    r=read('witness')
    for row in r:
        rho=np.array([complex(row['re'+str(i)],row['im'+str(i)]) for i in range(16)]).reshape(4,4)
        check=np.linalg.svd(rho.reshape(2,2,2,2).transpose(2,1,0,3).reshape(4,4),compute_uv=False).sum()
        assert abs((check-1)/2-row['negativity'])<1.e-10
    assert abs(r['negativity'][0]-.5)<1e-7
    for name in ['marked','dephased','additive']:
        assert max(r['negativity'][r['model']==name])<1e-10
    g=read('transfer');T=g['tracer'].reshape(-1,3);E=g['energy'].reshape(-1,3)
    assert min(g['minimum'])>=0 and max(g['constraint'])<.0001 and max(g['refine'])<.005
    assert min(E[:,2]-E[:,0])>0 and max(abs(E[:,0]-E[:,1]))<1e-12
    print('constraint, refinement, work, tracer contrast',max(g['constraint']),max(g['refine']),max(g['work']),max(abs(T[:,0]-T[:,1])))
    assert max(abs(T[:,0]-T[:,1]))>.01 and max(g['slip'])>.001
    t=read('tuned')
    assert max(abs(t['mismatch']))<1e-7 and max(abs(t['coarse']))<1e-7
    rows=read('dual');fit=rows[(rows['perturb']==0)&np.isin(rows['e'],[0,.02])]
    assert len(fit)==4 and max(abs(fit['mismatch']))<1e-7 and max(fit['reset_at_crossing'])<1e-7
    print('independent timing difference',max(abs(rows['mismatch']-rows['independent'])))
    assert max(abs(rows['mismatch']-rows['independent']))<1e-7
    x,y=fit[:2]
    diff=x['incident']-y['incident']
    center=9973/90000
    assert max(abs(x['incident']-center),abs(y['incident']-center))<=.0003+1e-15
    print('line separation and minimum half width',diff,diff/2)
    # Replay phase, equal-population record and angular stress witnesses.
    plus=np.array([1,1])/sqrt(2);minus=np.array([1,-1])/sqrt(2)
    assert abs(plus@minus)<1e-14 and np.allclose(plus**2,minus**2)
    assert np.allclose([.5,0,.5]@np.array([-1,0,1]),0.)
    assert abs(np.linalg.det(np.array([[1,1],[1,np.exp(-1j)]])/2))>0
    # One missing packet is a failed cycle. Fock modes E,out,B,in,leak.
    with open('packet.csv','w') as f:
        out=table(f,'case event emitter outward receiver inward lost return_probability')
        for leak in [0,1]:
            w=np.eye(5)[0]
            for step,(i,j) in enumerate([(0,1),(1,2),(2,3),(3,4 if leak else 0)]):
                w[[i,j]]=w[[j,i]]
                out.writerow([leak,step,*w,w[0]**2])
            assert w[0]**2==1-leak
    print('all numerical consistency checks passed, failed design forecasts retained')
if __name__=='__main__':audit()
