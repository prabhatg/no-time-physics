from apparatus import *
out=Path(sys.argv[1]);x,g=field(.04,0,.05);signed=np.interp(2,x,g)
save(out/"calibration.csv",[dict(x=2,rho=.04,measured_signed_acc=signed,stiffness=1,unit_mass=1)])
cal=load(out/"calibration.csv")[0];k=-float(cal["measured_signed_acc"])/(float(cal["x"])*float(cal["rho"]))
r=load(ROOT/"G92_standards.csv")[0];rate=(int(r["returned"])-int(r["emitted"]))/2
rows=[]
for name,rho,g0,f,z,s,T in cases():
    vals=[]
    for x0 in (z-s/2,z+s/2):
        if rho:
            vals.append((g0/(k*rho)-x0)*(1-np.cos(np.sqrt(k*rho)*T))-.5*f*T*T)
        else:vals.append(.5*(g0-f)*T*T)
    rows.append(dict(case=name,center=z,span=s,ticks=int(rate*T),left=vals[0],right=vals[1],differential=vals[1]-vals[0],k_fit=k))
save(out/"forecast.csv",rows)
