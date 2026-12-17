"""Exploratory virial bounds for the leading Maxwell ground state."""
from boost import R,symbol,temple,masses
for eta in (0,1/8):
    for p in (1/2,1,2):
        for a in (1/32,1/16,1/8):
            q=[];v=[];margin=[]
            for m in masses:
                r=R(m)
                M=2*r.asinh()
                for d in (1,2):
                    _,z,H=symbol(M,M*p/(2*R(d).sqrt()),R(eta),d)
                    lo=min(h.lower() for h in H)
                    hi=max(h.upper() for h in H)
                    upper=temple(M,[H[0]/(1-z)]+H[1:])[1]
                    B=M*(a*a/4)*(1-z)*upper
                    q.append(float(((B/lo).sqrt()/M).upper()))
                    u=(B*hi).sqrt()
                    v.append(float(u.upper()))
                    margin.append(float((u/(1-z.sqrt())).upper()))
            print('tilt %.3f P/M %.2f alpha %.5f rms_k/M %.9f rms_linear_v %.9f relative_to_margin %.9f'%(eta,p,a,max(q),max(v),max(margin)))
