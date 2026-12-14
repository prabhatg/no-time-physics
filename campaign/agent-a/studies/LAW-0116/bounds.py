"""Exploratory analytic resource bounds and critical tag for the frozen histories."""
from kernel import *
from quantum import state
def critical(d,c,theta):
    # Solve det_odd=0 as a function of squared overlap. +inf means impossible.
    a,b=exp(-4*np.array([d+c,d-c]))
    L=a+b+4*exp(-4*d)*sin(2*theta)**2
    if L<=1+a*b:return np.inf
    return sqrt(2/(L+sqrt(max(L*L-4*a*b,0.))))
def run():
    f,row=table('threshold','D T temp model minimumOverlap')
    for r in data('records'):
        if r['ref']!='3' or r['model'] not in ['vacuumPorts','workStores']:continue
        d,c,theta=[float(r[k]) for k in ['diag','cross','theta']]
        x=critical(d,c,theta)
        if np.isfinite(x):
            assert 0<=x<1 and abs(state(d,c,theta,x)[0])<1e-12
            assert state(d,c,theta,x*.999)[0]>0 and state(d,c,theta,(x+1)/2)[0]<0
        else:assert float(r['minPT'])>=-1e-12
        row(r['D'],r['T'],r['thermal'],r['model'],x)
    f.close()
    g,put=table('capacity','D T maxSpeed variation massBound forceBound excursionBound finalPlus finalMinus')
    for r in data('phase'):
        if r['ref']!='3': continue
        T=float(r['T']);K,J=static(float(r['D']))
        # Bound squared coupling and squared frequency weighted coupling, per source.
        g2=.001**2*2*m
        B=8*m*m/pi/.06**3*(1/3+1/9)+3*g2
        C=8*m*m/pi/.06**5*(1/5+1/7)+(.16+.36+4)*g2
        assert 2*B+m*m*abs(J)<2*m
        v=3*sqrt(3)*pi/4*A/T;V=4*v
        # Each bath amplitude is bounded by the sum of both sources' total variations.
        # Take half of the total stored energy by source exchange symmetry.
        amax=4*pi**2*A/T**2
        force=2*m*(amax+om**2*A)+m*m*(K*A+abs(J)*amax)+2*B*amax+2*sqrt(B*C)*V
        excursion=m*(v*v+om**2*A*A)+m*m*(K*A*A+abs(J)*v*v)/2+B*V**2+2*B*V*v
        energy=float(r['radiation'])+sum(float(r[k]) for k in ('actuator','reaction','trigger'))
        mutual=float(r['mutual'])
        assert energy>=abs(mutual) and energy+abs(mutual)<excursion<1e-8
        put(r['D'],T,v,V,B,force,excursion,energy+mutual,energy-mutual)
    g.close()
if __name__=='__main__':run()
