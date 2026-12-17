from math import pi,sqrt
import numpy as np
import subprocess,sys
def run(seed,N=10,box=1.,uv=3.,bath=0.,ref=.45,last=620.75):
    # populate conjugate pairs in a deterministic order shared by meshes
    k=.021
    V=(box*2*pi/k)**3
    rng=np.random.default_rng(seed)
    y=np.zeros((4,N,N,N),complex)
    L=int(uv*box)
    count=0
    V0=0
    for x in range(-L,L+1):
        for z in range(-L,L+1):
            for w in range(-L,L+1):
                if (x,z,w)<=(0,0,0):continue
                p=k*sqrt(x*x+z*z+w*w)/box
                if p<k/box or p>k*uv:continue
                sig=1555850.**2/(2.435e18*.938272)/sqrt(4*p*V)
                a=sig*(rng.normal(size=4)+1j*rng.normal(size=4))*[1,1,p,p]
                y[:,x,z,w]=a;y[:,-x,-z,-w]=a.conjugate()
                count+=2
                V0+=8*p*p*sig**2
    print("run",seed,N,box,uv,bath,ref,last,count,"%.7g"%V0,flush=True)
    a=np.fft.ifftn(y,axes=(1,2,3),norm='forward').real.reshape(4,-1).T
    a+=np.array([1e-3,0.,2.e-6,0.])
    raw='\n'.join(' '.join('%.17g'%x for x in line) for line in a)
    subprocess.run([sys.argv[1],*map(str,[N,box,bath,ref,last])],input=raw,text=True,check=True)
print('run seed N box cutoff bath refinement end modeCount vacuumScale')
print('sample offset coherentSquare meanDirection winds lineDensity angular radial potential bath pressureOverEnergy energy workResidual chargeResidual minRadius maxRayArea minRayArea meanSinSquare transverseRatio common10Winds logComovingEntropyRatio bathFraction')
run(21,N=int(sys.argv[2]),ref=float(sys.argv[3]),bath=.001,last=756.75)
