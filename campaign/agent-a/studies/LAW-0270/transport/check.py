from cascade import *
f=Bath(256,96)
for k in ['bare','shifted','blocked']:
    solve(f,k,mode='shifted' if k=='blocked' else k,blocked=k=='blocked',dt=.001,nk=192,nq=12)
for coeff in [1e-9,2e-9,4e-9]:
    u=freeze(coeff)
    print('sigma_Y_Omega',*['%.8g'%x for x in [coeff,u,1100*u/(.44e-9)*.12]])
