from pathlib import Path
s=Path('weak.py').read_text().split('    z=solve_ivp')[0]
s+= '''    def table(t):
        _,s,_=bath_em(t)
        nu=2*(s/s2)**(1/3)
        age=rhs(np.log(10/t),[0,0])[1]
        return [age,nu,*rates(t,nu)]
    z=solve_ivp(rhs,(0,np.log(10/.16)),[expit(-Q/10),0],method="Radau",rtol=2e-9,atol=2e-11)
    assert z.success
    return table,z.y[0,-1]
'''
Path('rates.py').write_text(s)
