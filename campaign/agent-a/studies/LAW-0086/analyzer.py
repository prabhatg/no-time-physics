"""Direct free readout on the second fixtures. No imports from calibration."""
import numpy as np
def phase(i,m,Q):
    if m in ('reversed','twin'):return -1.
    if m=='clear':return 1.
    return np.exp(.001j*(250+49*i+(430+20*i)*(Q-4)))

def scan(i,m,k,l):
    outcomes={(6,3,0):1.}
    for bit in (k,l):
        up={}
        for (a,b,p),x in outcomes.items():
            for j in range(2):
                key=a-j,b+j-bit,p^j
                up[key]=up.get(key,0)+x*(2*bit-1)**j/2
        outcomes=up
    # Rotate material basis so writer record is axis 0.
    angle=(700+68*i)/1000
    d=np.array([np.cos(angle),np.sin(angle)])*np.exp(.001j*((-1)**i*(510+80*i)))
    data=[]
    for z in (1,1j,-1,-1j):
        amp=np.zeros((2,10,10,2,2),complex)
        for (a,b,p),x in outcomes.items():
            if b<2:
                amp[0,a,b,p,0]+=x/np.sqrt(2)
            else:
                amp[0,a,b,p,0]+=x/2
                amp[1,a,b-2,p,0]+=x/2
            for bit in [0,1]:
                amp[bit,a-2,b+2-2*bit,p]+=x*(2*bit-1)*z*phase(i,m,b+2)*d/2
        data.append([np.sum(abs(v)**2) for v in amp])
    return np.array(data)/(3/8 if k==l else 1/8)
