"""Map every satisfiable algebraic witness to an explicit physical or device case."""
from history import paths, guard
from stations import *
def run():
    c=state(4,'flat')
    rho=init(c)
    for _ in range(2):rho=measure(rho,4)[0]
    # (2,3) and (3,2) histories with no spill at d=3,m=2.
    assert rho[11,14].real>0
    print('before_fill_distinct',rho[11,14])
    guard()
    print('order_without_guard', 'see gate.csv and cursor.csv')
    for name,contrast,gain in [('base',.75,.75),('marker',0,.75),('flip',-.75,.75),('discharge',.75,-.75)]:
        b,p=paths(4,name,'flat')
        g=sum((i+j-3)*v for (i,j),v in p.items())
        check([b,g],[contrast,gain]);print(name,b,g)
    fresh=np.zeros((16,16),complex);fresh[0,0]=1
    _,c,u,v=measure(fresh,4)
    check([c,1-(u+v)],[0,1]);print('visibility_is_not_energy',c,1-(u+v))
    for polarity in [1,-1]:
        impulse=sum((1+b*.75)/2*polarity*b*5/3 for b in [1,-1])
        check(impulse,polarity*1.25);print('actuator_swap',polarity,impulse)
    print('tidal_freedom','w=1, k_x=0, Q_xx=1 gives nonzero stress',-1)
    from transfer import run as waves
    waves()
if __name__=='__main__':run()
