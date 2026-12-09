"""Stationary areal-radius, weak-field cavity; all potentials first order."""
from math import log, pi

KICK = 0.8
GRAVITY = 0.024
CASES = [
    # name, charge, drive, mass, R, b/R, radiation and heat fractions
    ("unfired", 1, 0, 1, 2.4, 2.3, 0.65, 0.25),
    ("field", 1, 1, 1, 2.4, 2.3, 0.8, 0.1),
    ("heat", 1, 1, 1, 2.4, 2.3, 0.1, 0.8),
    ("reverse", 1, -1, 1, 2.4, 2.3, 0.8, 0.1),
    ("heavy", 1.35, -1.2, 1.7, 3.1, 2.8, 0.65, 0.22),
    ("light", 0.9, 1.5, 0.8, 1.9, 3.1, 0.3, 0.55),
    ("elastic", 1.1, 1.3, 1.2, 2.7, 1.7, 0, 0),
]
NAMES = ["center_to_mirror", "home_echo", "exterior", "rod", "inner_force"]
UNITS = ["fractional frequency", "t0", "fractional frequency", "L0", "L0/t0^2"]

def ledger(case, enabled=True):
    name, charge, drive, mass, radius, outer_ratio, frac_field, frac_heat = case
    impulse = KICK * charge * drive if enabled else 0.
    work_mech = impulse**2/(2*mass)
    work = 2*work_mech/625
    field, heat = frac_field*work, frac_heat*work
    strain = work-field-heat
    volume = 4*pi*radius**3/3
    pv = (field+2*heat)/3
    interior = 0.35+field+heat
    wall = 1.+2*mass+(1.4-work)+strain
    return dict(name=name, drive=drive, charge=charge, mass=mass, R=radius,
                b=radius*outer_ratio, impulse=impulse, pump_initial=1.4,
                pump_final=1.4-work, work=work, single_receiver_work_B119_units=work_mech, receiver_rest_pair=2*mass, field=field, heat=heat,
                wall_strain=strain, cold_interior=.35, wall_rest=1.,
                interior=interior, wall=wall, total=interior+wall,
                radial_pressure=pv/volume, pv=pv,
                surface_tension=pv/volume*radius/2,
                volume_stress_trace=3*pv, membrane_stress_trace=-3*pv)

def predicted(a, kind, g=GRAVITY):
    r,b,v,m,pv=a["R"],a["b"],a["interior"],a["total"],a["pv"]
    # Rival pressureless interior; another rival omits confining membrane
    # stresses in the active gravitational monopole.
    if kind=="unconfined": m += 3*pv
    if kind=="pressureless": pv=0.
    s=v+3*pv
    center= -g*(m+s/2)/r
    receiver= -g*m/b
    excess_rod=g*(v/3+m*log(b/r))
    echo=2*(g*(v/3-s/6)+center*(b-r)+2*g*m*log(b/r))
    return [center-receiver,echo,receiver,excess_rod,-g*s/(2*r*r)]

def numerical(a, intervals, g=GRAVITY):
    r,b,v,m,pv=a["R"],a["b"],a["interior"],a["total"],a["pv"]
    def point(x):
        if x<r:
            enclosed=v*(x/r)**3
            pressure=a["radial_pressure"]
        else:
            enclosed=m
            pressure=0.
        force=g*(enclosed/x**2+4*pi*x*pressure)
        return g*enclosed/x,force
    # Integrate inward, storing the potential at face centers on both
    # intervals. The time coordinate is normalized at spatial infinity.
    phi=-g*m/b
    end=phi
    rod=radar=0.
    for lo,hi in ((r,b),(0.,r)):
        step=(hi-lo)/intervals
        for i in range(intervals):
            x=hi-(i+.5)*step
            radial,grad=point(x)
            mid=phi-.5*grad*step
            phi-=grad*step
            rod+=step*radial
            radar+=step*(radial-mid)
    return [phi-end,2*(radar+b*phi),end,rod,-point(r/2)[1]]

def rows(axis):
    rival={0:"pressureless",1:"pressureless",2:"unconfined",
           3:"shell_only",4:"pressureless"}[axis]
    for c in CASES:
        active,initial=ledger(c),ledger(c,False)
        true=predicted(active,"complete")[axis]-predicted(initial,"complete")[axis]
        if rival=="shell_only":
            alt=0.  # pressure and reservoir exchanges are all placed on wall
        else:
            alt=predicted(active,rival)[axis]-predicted(initial,rival)[axis]
        y=numerical(active,1536)[axis]-numerical(initial,1536)[axis]
        coarse=numerical(active,384)[axis]-numerical(initial,384)[axis]
        vac=numerical(active,32,0)[axis]
        spectral=numerical(active,1536)[0]
        acceleration=numerical(active,1536)[4]
        # Compare only to the same-E, same-R twin. The mass profile then
        # cancels and the pressure change predicts R Δg = Δν/ν.
        twin = next((other for other in CASES if other[0] != c[0]
                     and other[1:6]==c[1:6] and abs(sum(other[6:])-sum(c[6:]))<1e-12
                     and other[7]!=c[7]),None)
        split_error=""
        twin_z=twin_ag=""
        if twin:
            tobs=numerical(ledger(twin),1536)
            twin_z=spectral-tobs[0];twin_ag=acceleration-tobs[4]
            split_error=c[4]*twin_ag-twin_z
            if abs(split_error)>2e-9:raise ArithmeticError("pressure pair relation")
        yield active,dict(case=c[0],prediction=true,evaluator=y,alternative=alt,
                          equal_energy_twin=twin[0] if twin else "",twin_delta_redshift=twin_z,
                          twin_delta_acceleration=twin_ag,R_delta_g_minus_delta_shift=split_error,
                          coarse=coarse,relative_to_vacuum=numerical(active,1536)[axis],
                          vacuum=vac,unit=UNITS[axis],ledger_error=active["total"]-initial["total"])

# Added after checking the preceding published result.
CASES.extend([('pressure_pair_A', 1.2, -1.1, 1.3, 2.6, 2.1, 0.93, 0.02), ('pressure_pair_B', 1.2, -1.1, 1.3, 2.6, 2.1, 0.02, 0.93)])
