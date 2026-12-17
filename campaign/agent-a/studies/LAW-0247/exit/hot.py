"""Adversarial thermal continuation using a common pressure reconstruction."""
from thermal import History
from scipy.interpolate import CubicSpline
from decay import bath,temp,scale
import gate
from gate import np,out,sweep,cuts
x=np.linspace(0,np.log(800/170),3001)
T=170*np.exp(x)
a=np.array([[.1,.4,w] for w in np.arange(7,15.125,.25)])
for n,c in [(32,0),(32,1),(32,-1),(128,0),(512,0),(2048,0)]:
    e,f,d=[v.ravel() for v in History((c,c),n=n).at(x)]
    b=e*scale*T**4
    H=CubicSpline(b,f*scale*T**4)
    P=CubicSpline(b,T)
    assert abs(b[0]-gate.R.i[0])<1e-15 and abs(H(b[0])-gate.R.i[1])<1e-15
    gate.bath=lambda r:np.where(r>b[0],H(r),bath(r))
    gate.temp=lambda r:np.where(r>b[0],P(r),temp(r))
    for u in ((.1,.3,.6) if n>=512 else (.1,)):
        a[:,0]=u
        out("u",u)
        rows=sweep(a,.2,begin=-160.)
        clean=cuts(rows)[1]
        for r,i in zip(rows,clean):
            out('n c sigma peak amplitude R clean',n,c,r[2],r[3],np.sqrt(r[10]),r[18],int(i))
        out('number',n,c,sum(clean))
