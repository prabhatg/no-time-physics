"""Static spherical incompressible composite confined by a gravitating membrane."""
from math import asin, exp, log, pi, sqrt

CASES=[("unfired",1,0,1,3.2,.08,.7,.2),("dilute",1,1,1,3.2,.024,.7,.2),
       ("compact",1,1,1,2.55,.16,.7,.2),("hot_core",1,1,1,2.55,.16,.15,.75),
       ("heavy_probe",1.25,-1.2,1.8,2.85,.14,.36,.44),
       ("light_probe",.9,1.3,.75,2.6,.18,.55,.25),
       ("wall_only",1.1,-1,.8,2.4,.14,0,0)]
UNITS=["fractional frequency","t0","L0","Eg/L0²","Eg"]

def quad(fn,a,b,n=192):
    h=(b-a)/n
    return h*(fn(a)+fn(b)+sum((4 if i%2 else 2)*fn(a+i*h) for i in range(1,n)))/3

def volume(mu,r,g,numeric):
    k=2*g*mu/r
    if k==0: factor=1.
    elif numeric:
        factor=3*quad(lambda x:x*x/sqrt(1-k*x*x),0,1,64)
    else: factor=1.5*(asin(sqrt(k))-sqrt(k*(1-k)))/k**1.5
    return 4*pi*r**3/3*factor

def interior_mass(energy,r,g,numeric):
    flat=4*pi*r**3/3
    lo,hi=0.,energy
    for _ in range(48):
        mid=(lo+hi)/2
        if mid*volume(mid,r,g,numeric)/flat>energy: hi=mid
        else: lo=mid
    return (lo+hi)/2

def body(case,active,method,n=192):
    name,q,drive,m,r,g,field_frac,heat_frac=case;b=2.4*r
    work_mech=(.8*q*drive)**2/(2*m) if active else 0.
    work=2*work_mech/625
    field=field_frac*work;heat=heat_frac*work;strain=work-field-heat
    ep=.35+field+heat
    num=method=="numerical"
    mu=interior_mass(ep,r,g,num);mu0=interior_mass(.35,r,g,num)
    fin0=1-2*g*mu0/r
    # Initial proper mass includes a pair of receivers. Squaring the angular Israel equation
    # gives the total exterior ADM mass including gravitational binding.
    ms0=2.4+2*m
    adm=mu0+ms0*sqrt(fin0)-g*ms0**2/(2*r)
    fext=1-2*g*adm/r;fi=1-2*g*mu/r
    wall=2*(adm-mu)/(sqrt(fi)+sqrt(fext))
    vp=volume(mu,r,g,num);vflat=4*pi*r**3/3
    rho=mu/vflat;pb=(field+2*heat)/(3*vp)
    pump=wall-1-2*m-strain
    bind=adm-ep-wall
    psi_out=lambda x:sqrt(1-2*g*adm/x)
    fout=psi_out(r)
    C=(rho+3*pb)/((rho+pb)*sqrt(fi))
    def f_in(x):return 1-2*g*mu*x*x/r**3
    def lapse(x):
        return fout*(3-C*sqrt(f_in(x)))/(3-C*sqrt(fi))
    if not num:
        center=lapse(0)
        inner_rod=quad(lambda x:1/sqrt(f_in(x)),0,r,n)
        rod=inner_rod+quad(lambda x:1/psi_out(x),r,b,n)
        Nhalf=lapse(r/2)
        phalf=(rho+pb)*fout/Nhalf-rho
        optical=quad(lambda x:1/(sqrt(f_in(x))*lapse(x)),0,r,n)+quad(lambda x:1/psi_out(x)**2,r,b,n)
    else:
        def grad(x,p):return g*4*pi*x*(rho/3+p)/f_in(x)
        # Integrate p via RK4 inward, exploiting N(ρ+p)=surface constant.
        p=pb;rod=0.;optical=0.;h=-r/n
        for i in range(n):
            x=r+i*h
            def drift(x,p):return -(rho+p)*grad(x,p)
            k1=drift(x,p);k2=drift(x+h/2,p+h*k1/2)
            k3=drift(x+h/2,p+h*k2/2);k4=drift(x+h,p+h*k3)
            pmid=p+h*k2/2
            Nmid=fout*(rho+pb)/(rho+pmid)
            rod-=h/sqrt(f_in(x+h/2));optical-=h/(sqrt(f_in(x+h/2))*Nmid)
            p+=h*(k1+2*k2+2*k3+k4)/6
            if i+1==n//2:
                phalf=p
                Nhalf=fout*(rho+pb)/(rho+phalf)
        inner_rod=rod
        center=fout*(rho+pb)/(rho+p)
        step=(b-r)/n
        for i in range(n):
            x=r+(i+.5)*step;rod+=step/psi_out(x);optical+=step/psi_out(x)**2
    if num:
        # Direct mixed extrinsic curvature jumps on both faces.
        kp0=g*(mu/r**2+4*pi*r*pb)/sqrt(fi)
        kp1=g*adm/(r*r*fout)
        pshell=(kp1-kp0+(fout-sqrt(fi))/r)/(8*pi*g)
    else:
        pshell=((1-g*adm/r)/fout-(1-g*mu/r+4*pi*g*r*r*pb)/sqrt(fi))/(8*pi*g*r)
    # Redshifted active-mass check is independent of the matching
    # condition used to determine the shell energy. The incompressible
    # scaffold carries the pressure gradient above p(R).
    def pressure(x):
        return (rho+pb)*fout/lapse(x)-rho
    def measure(x):return 4*pi*x*x/sqrt(f_in(x))
    trace=quad(lambda x:3*pressure(x)*measure(x),0,r,max(64,n//2))
    active_interior=quad(lambda x:lapse(x)*(rho+3*pressure(x))*measure(x),0,r,max(64,n//2))
    walltrace=8*pi*r*r*pshell
    active_wall=fout*(wall+walltrace)
    komar=active_interior+active_wall
    if abs(komar-adm)>2e-7:
        raise ArithmeticError("Komar mass / exterior ADM closure")
    obs=[center/psi_out(b)-1,2*center*optical-2*b,rod-b,-pshell,pump-(1.4-work)]
    d=dict(case=name,R=r,b=b,G=g,charge=q,drive=drive,mass=m,kick_calibration=.8,
      work=work,single_receiver_work_B119_units=work_mech,receiver_rest_pair=2*m,cold_rest=.35,field=field,heat=heat,wall_strain=strain,wall_rest=1.,
      initial_pump=1.4,remaining_pump=pump,interior_proper=ep,interior_gravitating=mu,
      wall_proper=wall,binding=bind,total_ADM=adm,
      boundary_pressure=pb,surface_tension=-pshell,central_lapse=center,
      half_radius_inward_release_acceleration=-g*4*pi*(r/2)*(rho/3+phalf)/sqrt(f_in(r/2)),
      half_radius_to_mirror_frequency_ratio=Nhalf/psi_out(b),independent_inner_rod=inner_rod,
      central_total_pressure=pressure(0),integrated_interior_stress_trace=trace,
      integrated_field_stress_trace=field,integrated_heat_stress_trace=2*heat,
      integrated_scaffold_stress_trace=trace-field-2*heat,integrated_wall_stress_trace=walltrace,
      redshifted_active_bulk=active_interior,redshifted_active_membrane=active_wall,
      komar_mass=komar,komar_minus_ADM=komar-adm,proper_volume=vp,volume_energy_density=rho,cold_plus_proper_equals_ADM=ep+wall+bind)
    return obs,d

def weak(case,active):
    _,q,d,m,r,g,f,h=case;b=2.4*r
    W=(.8*q*d)**2/(625*m) if active else 0
    e=.35+W*(f+h);pv=W*(f+2*h)/3
    M=2.75+2*m;S=e+3*pv;home=-g*(M+S/2)/r
    return [home+g*M/b,2*(g*(e/3-S/6)+home*(b-r)+2*g*M*log(b/r)),
            g*(e/3+M*log(b/r)),pv/(4*pi*r**3/3)*r/2,0.]

def rows(axis):
    for case in CASES:
        ref,ledger=body(case,True,"exact");base,_=body(case,False,"exact")
        bench,bl=body(case,True,"numerical",768);bbase,_=body(case,False,"numerical",768)
        coarse,_=body(case,True,"numerical",192);cbase,_=body(case,False,"numerical",192)
        alt=weak(case,True)[axis]-weak(case,False)[axis]
        twin=next((other for other in CASES if other[0]!=case[0] and other[1:6]==case[1:6]
                   and abs(sum(other[6:])-sum(case[6:]))<1e-12 and other[7]!=case[7]),None)
        residual=delta_z=delta_acc=extended=extended_residual=inferred_k=""
        if twin:
            tref,tl=body(twin,True,"numerical",768)
            delta_acc=bl["half_radius_inward_release_acceleration"]-tl["half_radius_inward_release_acceleration"]
            delta_z=bench[0]-tref[0]
            residual=case[4]*delta_acc-delta_z
            # Independent interior rod calibration inverts L/R=asin(sqrt(k))/sqrt(k).
            lo,hi=0.,.99
            for _ in range(48):
                k=(lo+hi)/2
                if asin(sqrt(k))/sqrt(k)<bl["independent_inner_rod"]/case[4]:lo=k
                else:hi=k
            inferred_k=(lo+hi)/2
            difference=(bl["half_radius_inward_release_acceleration"]*bl["half_radius_to_mirror_frequency_ratio"]
                       -tl["half_radius_inward_release_acceleration"]*tl["half_radius_to_mirror_frequency_ratio"])
            extended=2*case[4]/(1+sqrt(1-inferred_k))*difference
            extended_residual=extended-delta_z
        yield ledger,dict(case=case[0],prediction=ref[axis]-base[axis],evaluator=bench[axis]-bbase[axis],
                 equal_energy_twin=twin[0] if twin else "",twin_delta_redshift=delta_z,
                 twin_delta_local_acceleration=delta_acc,weak_R_delta_g_minus_delta_z=residual,inferred_compactness_from_inner_rods=inferred_k,
                 extended_delta_z_predicted=extended,extended_minus_observed=extended_residual,
                 alternative=alt,coarse=coarse[axis]-cbase[axis],absolute_weak_metric_offset_or_material_reading=bench[axis],
                 gravitational_shift_from_zero_G=(bench[axis]-(weak(case,True)[3] if axis==3 else 0.)),
                 unit=UNITS[axis],mass_closure=ledger["cold_plus_proper_equals_ADM"]-ledger["total_ADM"])

# Added after checking the preceding published result.
CASES.extend([('compact_pair_A', 1.05, -1.1, 1.2, 2.4, 0.2, 0.82, 0.13), ('compact_pair_B', 1.05, -1.1, 1.2, 2.4, 0.2, 0.13, 0.82)])
