from measure import *
import csv,sys
import numpy as np
def grid(tag,w,N):
    # Independent Gauss-Legendre check with the original Cut.sigma,
    # including the original below-threshold atan representation.
    m=line(tag)
    u,v=np.polynomial.legendre.leggauss(N)
    u=(u+1)*np.sqrt(float(w))/2; v=v*np.sqrt(float(w))/2
    x=[];y=[]
    for sign in [-1,1]:
        for r,z in zip(u,v):
            s=m.n+sign*A(float(r))**2
            g=sum(ch.sigma(C(s),1 if s>ch.a else 2) for ch in m.channels)-m.rest
            q=-1/g
            x.append(float(s))
            y.append(2*r*z*float(q.imag))
    return np.array(x),np.array(y)
def rounded(x):
    return int((10**12*x).mid().floor().unique_fmpz())
def run():
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow('tag w closure p norm probability ratio pass gaussBoundTicks'.split())
    for tag in [199,150]:
        ctx.prec=192
        M=line(tag)
        ctx.prec=138
        for w in ['.02','.0004']:
            x,y=grid(tag,w,192)
            a=integral(tag,w)
            assert a.imag.contains(0) and a.real>0 and abs(float(a.real)-y.sum())<1e-9
            y=y/y.sum()
            for name,t in [('short',A('.96')),('mid',T/2),('long',T)]:
                for k in [0,'m',5,6,8]:
                    p=M.m if k=='m' else A(k)
                    R=abs(integral(tag,w,p,t)/a.real)**2
                    assert 0<R<1 and R.rad()<A('1e-13')
                    direct=abs(np.sum(y*np.exp(-1j*float(t)*np.sqrt(x+float(p)**2))))**2
                    err=abs(direct-float(R))
                    assert err<5e-11
                    if k==0:
                        rest=R
                        ratio=A(1)
                    else:
                        ratio=R.log()/rest.log()*(M.n+p*p).sqrt()/M.m
                    assert abs(ratio-1)<A('.1') or abs(ratio-1)>A('.1')
                    assert ratio.rad()<A('1e-5')
                    writer.writerow([tag,w,name,k,rounded(a.real),rounded(R),int((ratio.mid()*10**6).floor().unique_fmpz()),int(abs(ratio-1)<A('.1')),int(5e-11*10**12)])
if __name__=='__main__':run()
