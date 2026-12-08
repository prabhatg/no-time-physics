"""Predict paired detections by interference between direct and exchange alternatives."""
from util import *
def main():
    a=args(); raw=[]; U=np.empty((2,2),complex)
    for j in range(2):
        for i in range(2):
            amp=complex(.8 if i==j else 0.,-.6 if i!=j else 0.)
            xp,xm=abs(1+amp)**2/4,abs(1-amp)**2/4
            yp,ym=abs(1j+amp)**2/4,abs(1j-amp)**2/4
            U[i,j]=xp-xm+1j*(yp-ym)
            raw.append(dict(input=j,output=i,Xplus=xp,Xminus=xm,Yplus=yp,Yminus=ym,re=U[i,j].real,im=U[i,j].imag))
    save(a.out/'bench.csv',raw)
    save(a.out/'calibration.csv',[dict(cos=U[0,0].real,sin=-U[1,0].imag,flip_probability=abs(U[1,0])**2)])
    rows=[]
    for name,phase in (('single',None),('double_0',0.),('double_quarter',np.pi/2),('double_half',np.pi)):
        m=U if phase is None else U@np.diag([1,np.exp(1j*phase)])@U
        direct,exchange=m[0,0]*m[1,1],m[0,1]*m[1,0]
        for species,sgn in (('boson',1),('fermion',-1)):
            for mu in (1.,.6,0.):
                c=abs(direct)**2+abs(exchange)**2
                split=c+2*sgn*mu**2*(direct*exchange.conjugate()).real
                same=[(1+sgn*mu**2)*abs(m[j,0]*m[j,1])**2 for j in (0,1)]
                rows.append(dict(device=name,statistics=species,overlap=mu,P20=same[0],P11=split,P02=same[1],
                                 mean0=2*same[0]+split,mean1=2*same[1]+split,classical_P11=c))
    save(a.out/'forecast.csv',rows)
if __name__=='__main__':main()
