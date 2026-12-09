import csv,itertools,math,sys
from collections import defaultdict
import numpy as np
CHI=1.0592833460160171
KEYS=['capture','timeout','rotor_real','rotor_imag','spin_x','spin_y','spin_z','clicked','heat','stored','source_left','meter_work','max_rod']
def put(name,head,rows):
    with open(name,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(head)
        for row in rows:w.writerow([format(x,'.12g') if isinstance(x,(float,np.floating)) else x for x in row])
def settings():return itertools.product((2,3,4),(6,10),(.68,.82),(1,2))
def rot(v,ref):
    x,y,z=v
    angle=(1.17 if ref else .63)*CHI
    c=math.cos(angle);s=math.sin(angle)
    return np.array((c*x-s*y,s*x+c*y,z) if ref else (x,c*y-s*z,s*y+c*z))
def steps(x,d,N,p):
    if x<N:yield False,d,p
    yield True,-d,1 if x==N else 1-p

def forecast(s,rule):
    N,B,p,bank=s
    # Each state carries mass and unnormalized Bloch components.
    active={(1,1,0,1):np.array([1.,0,0,1.])};mean=np.zeros(len(KEYS))
    for used in range(1,B+1):
        nxt=defaultdict(lambda:np.zeros(4))
        for (x,d,q,r),v in active.items():
            for ref,nd,prob in steps(x,d,N,p):
                nx=x+nd;nq=q+ref;reach=max(r,nx)
                nv=prob*np.r_[v[0],rot(v[1:],ref)]
                if nx and used<B:
                    nxt[nx,nd,nq,reach]+=nv;continue
                W=nv[0];spin=nv[1:];home=int(nx==0);paid=int(home and bank>=2)
                if rule=='counts_only':
                    spin=np.array([0.,0,W])
                    for ref2 in [False]*(used-nq)+[True]*nq:spin=rot(spin,ref2)
                a=CHI*(.57*nq+.31*(used-nq));Y=0 if rule=='dephase' else spin[1]
                mean+=np.array([W*home,W*(1-home),W*math.cos(a),W*math.sin(a),*spin,
                     paid*(.04*W+.44*(W+Y)),W*nq,W*(used-nq),W*(B-used),W*2*paid,W*reach])
        active=nxt
    return mean
def enumerate_paths(s):
    N,B,p,bank=s
    ux=.63*CHI/2;uz=1.17*CHI/2
    X=np.array([[math.cos(ux),-1j*math.sin(ux)],[-1j*math.sin(ux),math.cos(ux)]])
    Z=np.diag(np.exp([-1j*uz,1j*uz]))
    def visit(x,d,fuel,reach,hist,weight,psi,rotor):
        if x==0 or fuel==0:
            heat=hist.count('R');work=hist.count('T');paid=int(x==0 and bank>=2)
            assert fuel+heat+work==B and abs(np.vdot(psi,psi)-1)<1e-12
            coh=psi[0].conjugate()*psi[1]
            xyz=(2*coh.real,2*coh.imag,abs(psi[0])**2-abs(psi[1])**2)
            bright=abs((psi[0]-1j*psi[1])/math.sqrt(2))**2
            vals=np.array([int(x==0),int(x!=0),rotor.real,rotor.imag,*xyz,paid*(.04+.88*bright),heat,work,fuel,2*paid,reach])
            yield hist,weight,vals
            return
        for nd in (-1,1):
            if x==N and nd>0:continue
            ref=nd!=d
            chance=1 if x==N else ((1-p) if ref else p)
            nx=x+nd
            yield from visit(nx,nd,fuel-1,max(reach,nx),hist+('R' if ref else 'T'),weight*chance,
                             (Z if ref else X)@psi,rotor*np.exp(1j*CHI*(.57 if ref else .31)))
    yield from visit(1,1,B,1,'',1.,np.array([1.,0.],complex),1+0j)
def run(mode):
    if mode=='forecast':
        rows=[(*s,r,k,v) for s in settings() for r in ('coherent','dephase','counts_only') for k,v in zip(KEYS,forecast(s,r))]
        put('forecasts.csv',['N','B','p','bank','rule','reading','value'],rows)
        return
    with open('forecasts.csv') as f:pred={(int(r['N']),int(r['B']),float(r['p']),int(r['bank']),r['rule'],r['reading']):float(r['value']) for r in csv.DictReader(f)}
    rows=[];raw=[];pairs=[];detail=[]
    for s in settings():
        vals=np.zeros(len(KEYS));groups=defaultdict(list)
        for hist,w,v in enumerate_paths(s):
            vals+=w*v;raw.append((*s,hist,w,*v))
            if v[0]:
                groups[len(hist),int(v[8]),int(v[-1])].append((hist,v))
                # Separate local reader needs only run lengths between reflections.
                parts=hist.split('R');y=np.array([0.,0,1.])
                for j,part in enumerate(parts):
                    for _ in range(len(part)):y=rot(y,False)
                    if j<len(parts)-1:y=rot(y,True)
                rotor=np.exp(1j*CHI*(.57*(len(parts)-1)+.31*sum(map(len,parts))))
                detail.append((*s,hist,max(abs(y-v[4:7])),abs(rotor-(v[2]+1j*v[3]))))
        assert abs(vals[0]+vals[1]-1)<1e-12
        for k,v in zip(KEYS,vals):
            for r in ('coherent','dephase','counts_only'):
                a=pred[*s,r,k];rows.append((*s,r,k,a,v,abs(a-v),int(abs(a-v)<=.01)))
        for (n,q,rng),histories in groups.items():
            lo=min(histories,key=lambda h:h[1][5]);hi=max(histories,key=lambda h:h[1][5])
            pairs.append((*s,n,q,rng,len(histories),lo[0],hi[0],hi[1][5]-lo[1][5],abs(complex(*hi[1][2:4])-complex(*lo[1][2:4]))))
    put('scores.csv',['N','B','p','bank','rule','reading','prediction','observed','error','pass'],rows)
    put('paths.csv',['N','B','p','bank','history','weight',*KEYS],raw)
    put('pairs.csv',['N','B','p','bank','events','heat','reach','paths','low_y_path','high_y_path','y_spread','rotor_gap'],pairs)
    put('ordered-reader.csv',['N','B','p','bank','history','max_Bloch_error','rotor_error'],detail)
if __name__=='__main__':run(sys.argv[1])
