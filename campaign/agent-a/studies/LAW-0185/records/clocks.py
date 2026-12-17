import numpy as np
from math import exp,log,pi,sqrt
from score import ratio,fmt
from pathlib import Path
tables={a[1]:[float(a[6]),float(a[7])] for a in map(str.split,Path('integrate.log').read_text().splitlines()) if a[0]=='est'}
# Columns logZ D Dhalf E V1 V2 ...
for name,vis in [('isolated',[ratio(j,1.) for j in [1,2]]),('sprinkled',tables['4-256-0-1']),('box',tables['4-256-1-0'])]:
    for q,V in enumerate(vis,1):
        gap=log((1+V)/(1-V))
        print('modular',name,q,fmt([V,gap,2*pi/gap,8/gap]))
        rho=.5*np.array([[1,V],[V,1]])
        assert abs(np.log(np.linalg.eigvalsh(rho)[1]/np.linalg.eigvalsh(rho)[0])-gap)<1.e-12
        for T,U in [(4.,4.),(4.,12.),(12.,12.)]:
            a=exp(-T/16);b=exp(-U/16)
            S=(a+b)/2;D=sqrt(a*b)*exp(-abs(T-U)/4)*V
            ports=np.array([[(S+i*j*D)/4 for i in [-1,1]] for j in [-1,1]])
            assert abs(ports.sum()+1-S-1)<1.e-12 and ports.min()>=0
            assert abs(ports.sum(0)[0]-S/2)<1.e-12
            assert abs(2*ports.trace()-S-D)<1.e-12
            print('loss,conditional,incident',name,q,int(T),int(U),fmt([1-S,D/S,D]))
print('euclidean gap1 beta8',fmt([np.tanh(4),2*pi/8]))
