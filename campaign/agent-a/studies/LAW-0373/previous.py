"""Synthetic recoil and tagged-flight experiment. Python standard library."""
from itertools import product
from math import sqrt

species=((4,1),(8,.98))
mom=(1,2,3,1.5)
launch=(0,64,128,192)
rate=(.98,1.,1.02)
def round40(x,n):
    k=round(x*2**n)
    assert -2**39 <= k < 2**39
    return k/2**n

def shape(p,nodes):
    # Positive momenta only. Return F and F' for the given node set.
    for j in nodes:
        z=p-j
        if abs(z)<.25:
            t=16*z*z
            return p+.01*z*(1-t)**3,1+.01*(1-t)**2*(1-7*t)
    return p,1

def kinetic(p,M,c,nodes):
    f,g=shape(p,nodes)
    return sqrt((M*c*c)**2+(c*f)**2)-M*c*c

def speed(p,M,c,nodes):
    f,g=shape(p,nodes)
    return g*c*c*f/sqrt((M*c*c)**2+(c*f)**2)

def catch(p,K):
    # momentum p (signed), deposit K. Any outgoing product is stopped at rest.
    w=sqrt((100+K)**2-p*p)-100
    assert w>0 and abs(sqrt((100+w)**2+p*p)-100-K)<1e-10
    return w

def make(nx,ny,off,L,case):
    nodes={'shortfit':mom[:3],'longfit':mom}.get(case,())
    ell=L*(1.01 if nodes else 1)
    def y(t):return ny*(t+(.0002*max(0,t-160) if case=='drift' else 0))+off
    trials=[]; work=stored=0; end=-1; lead=0
    for n,(x,p) in enumerate(zip(launch,mom)):
        t=x/nx
        assert t>end
        tags=[t+ell+.2-(.01*L if nodes else 0)]
        work+=.25
        stored+=catch(.125,.125)+catch(-.125,.125)
        excit=[]
        for i,(m,c) in enumerate(species):
            k=kinetic(p,m,c,nodes)
            v=speed(p,m,c,nodes)
            e=round40(k+p,32)
            assert 0<v<=1
            assert abs(k-(p*p/(m+sqrt(m*m+(p/c)**2))))<1e-10
            work+=k+p
            stored+=catch(p,k)+catch(-p,p)
            excit.append(e)
            tags.append(t+ell/v+.3+.1*i)
        end=max(tags)
        stamps=[round40(y(u),24) for u in tags]
        if n==2:
            if case=='missing':stamps[2]=None
            assert y(end)-y(tags[0])<16
            # Fixed timeout 16 local units after marker, 4 for processing.
            lead=160-(tags[0]+20/ny)
            assert lead>0
        trials.append((x,p,tuple(excit) if n<3 else (),tuple(stamps)))
    return trials,ell,lead,work,stored

def fit(R):
    # No access to hidden path, chart time, offset, case, latencies or rates.
    if any(None in row[3] for row in R):return None
    q=(R[2][3][0]-R[0][3][0])/(R[2][0]-R[0][0])
    return q,[fit_one(R,i,q) for i in range(2)]

def fit_one(R,i,q):
    p=[row[1] for row in R]
    k=[row[2][i]-row[1] for row in R]
    y=[row[3][i+1] for row in R]
    T=[a*a/b for a,b in zip(p,k)]
    b=(T[1]-T[0])/(k[1]-k[0])
    m=(T[0]-b*k[0])/2
    # Model inverse speed and kinetic energy at arbitrary momentum.
    s=lambda u:sqrt((m/u)**2+b)
    A=(y[0]-y[1]-q*(R[0][0]-R[1][0]))/(s(p[0])-s(p[1]))
    E=lambda u,m,b:u*u/(m+sqrt(m*m+b*u*u))
    alt=(T[0]-k[0])/2
    return (b**(-.5),m,E(p[2],m,b)/k[2],E(p[2],alt,1)/k[2],A/q,
            lambda x,u:y[0]+q*(x-R[0][0])+A*(s(u)-s(p[0])))

def predict(R,x,p):
    h=fit(R)
    if h is None:return None
    q,rows=h
    marker=R[0][3][0]+q*(x-R[0][0])
    return (marker,*[row[-1](x,p) for row in rows]),rows

def main():
    print('history total issued time lengthA lengthB agree flightA flightB max_time_ppm max_length_ppm max_flight_error min_guard')
    for mode in ['nominal','drift','missing','shortfit','longfit']:
        count=[0]*7
        mx=[0.]*3
        lead=999
        for nx,ny,off,L in product(rate,rate,(-7,6),(1.5,3,4.5)):
            rows,D,guard,work,stored=make(nx,ny,off,L,mode)
            lead=min(lead,guard)
            past=rows[:3]
            out=predict(past,launch[3],mom[3])
            if mode in ('shortfit','longfit'):
                ref=make(nx,ny,off,L,'nominal')[0]
                assert past==ref[:3]
                assert (rows==ref)==(mode=='longfit')
            if out is None:
                assert mode=='missing'
                q=(past[2][3][0]-past[0][3][0])/launch[2]
                assert abs(q*nx/ny-1)<2e-6
                assert abs(fit_one(past,0,q)[4]/(nx*D)-1)<2e-6
                continue
            forecast,h=out
            for i,(c,m,krel,alt,length,_) in enumerate(h):
                assert max(abs(c/species[i][1]-1),abs(m/species[i][0]-1),abs(krel-1))<2e-6
                assert (abs(alt-1)<2e-6)==(i==0)
            target=rows[3][3]
            dt=1e6*abs((target[0]-forecast[0])/(target[0]-past[0][3][0]))
            d=[1e6*abs(row[4]/(nx*D)-1) for row in h]
            dy=[abs(a-b) for a,b in zip(target[1:],forecast[1:])]
            same=abs(h[0][4]/h[1][4]-1)<2e-6
            ok=[True,dt<2,d[0]<2,d[1]<2,same,dy[0]<.0001,dy[1]<.0001]
            count=[u+v for u,v in zip(count,ok)]
            mx=list(map(max,mx,[dt,max(d),max(dy)]))
        assert count==[54*int(v) for v in ([0]*7 if mode=='missing' else
            [1,mode!='drift',mode=='nominal' or mode=='drift',mode=='nominal' or mode=='drift',1,
             mode in ('nominal','longfit'),mode in ('nominal','longfit')])]
        print(mode,54,*count,*(['NA']*3 if mode=='missing' else ['%.7f'%x for x in mx]),'%.5f'%lead)
    print('source_work catcher_rest_gain catcher_motion','%.10f %.10f %.10f'%(work,stored,work-stored))
    for row in h:
        print('inferred_c M pilot3_Kratio forced_c1_Kratio','%.9f %.9f %.9f %.9f'%row[:4])
    # Off-grid group-velocity relation via a separate finite difference.
    for m,c in species:
        for u in range(1,501):
            p=u/100
            v=speed(p,m,c,mom)
            z=(kinetic(p+1e-5,m,c,mom)-kinetic(p-1e-5,m,c,mom))/(2e-5)
            assert 0<v<=1 and abs(z-v)<1e-8
    print('1000 derivative controls passed')

if __name__=='__main__': main()
