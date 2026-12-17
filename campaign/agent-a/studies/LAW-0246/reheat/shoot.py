"""Post-hoc adversarial phase-space fit, fixed xi and width."""
from decay import evolve, out, np
p=np.zeros(2)
for i in range(5):
    step=.275 if i<4 else .1375
    eps=1e-8
    points=p[:,None]+eps*np.array([[0,1,0,-1,0],[0,0,1,0,-1]])
    data=evolve(np.tile([220.,3.,1.],(5,1)),step,points)
    z=data[:,10:12]
    J=(z[1:3]-z[3:5]).T/(2*eps)
    sig=np.linalg.svd(J,compute_uv=False)
    out('iteration step initialY initialV Tmax ratio q u inverse_singular',i,step,*data[0,13:15],data[0,6],*data[0,9:12],*(1/sig))
    p+=np.linalg.solve(J,np.array([1.,0.])-z[0])
assert abs(data[0,9]-1)<.02
vshift=np.array([-1.,1.])*1e-8
f=evolve(np.tile([350.,3.,0.],(2,1)),.275,[0.,vshift])
out('local_velocity_derivative',np.diff(np.log(f[:,9]))[0]/2e-8)
