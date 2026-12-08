from apparatus import *
out=Path(sys.argv[1]);E=matter();g=gradient();cal=[];m={}
for typ,theta in E.items():
    est=[]
    for h in (.0002,.0004):
        vel=[]
        for k in (-h,h):
            r,l=inertial(theta,k);vel.append(r-l)
            cal.append(dict(material=typ,k=k,P_R=r,P_L=l,net=r-l))
        est.append(2*h/(vel[1]-vel[0]))
    m[typ]=(4*est[0]-est[1])/3
save(out/"inertia.csv",cal)
px,py,phase,vis=ramsey(E["A"],4*g,400);save(out/"A_reference.csv",[dict(N=400,dphi=4*g,Xplus=px,Yplus=py,phase=phase,visibility=vis)])
row=load(out/"A_reference.csv")[0]
wA=np.arctan2(2*float(row["Yplus"])-1,2*float(row["Xplus"])-1)/(400*4*g)
rows=[]
for typ in E:
    w=wA*E[typ]/E["A"]; wi=wA*m[typ]/m["A"]; wn=w*(.8 if typ=="B" else 1)
    for n,d,measurement in [(440,z,"phase") for z in (-3,0,8)]+[(n,z,"impulse") for n in (64,128) for z in (-1,0,1)]:
        sign=1 if measurement=="phase" else -1
        rows.append(dict(material=typ,measure=measurement,N=n,z=d,E=E[typ],inertial_mass=m[typ],weight=w,
            weight_over_mass=w/m[typ],energy_law=sign*n*g*d*w,inertial_law=sign*n*g*d*wi,nonuniversal_law=sign*n*g*d*wn))
save(out/"forecast.csv",rows)
