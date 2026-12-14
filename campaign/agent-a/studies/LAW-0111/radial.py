"""Energy transfer between studies, no quantum stress tensor assumed."""
from gravity import grid,reference,alpha0
from field import table,root
import csv,numpy as np
def calc(L,E,sign,put):
    rhs,launch=grid(L)
    y=launch(7.,E,sign)
    dt=1.5/L
    H0=rhs(y,True)[1][0]
    clock=np.zeros(2);base=np.array([alpha0*root(4,.95),root(10,1.3)])
    for j in range(2*L+1):
        k,a=rhs(y,True)
        if j%(L//16)==0:put([L,sign,E,dt*j,*a,*clock,*(clock-dt*j*base),a[0]-H0])
        if j==2*L:break
        p=rhs(y+dt*k/2);q=rhs(y+dt*p/2)
        y=y+dt*(k+2*p+2*q+rhs(y+dt*q))/6
        clock+=dt/2*(a[2:4]+rhs(y,True)[1][2:4])
    assert abs(a[0]-H0)<1e-7 and abs(H0-1.3-reference(7.,E))<2e-5
    return clock
if __name__=='__main__':
    E=next(float(r['thermal']) for r in csv.DictReader(open('line.csv')) if r['theta']=='80' and r['rule']=='active')
    f,w=table('radial','L sign input t ADM m rateA rateB center flux lapse actionRate tauA tauB shiftA shiftB drift')
    for n in [512,1024]:
        a,b=(calc(n,E,s,w) for s in [-1,1])
        print(n,'out/in',*a,*b,'difference',*(a-b))
    f.close()
