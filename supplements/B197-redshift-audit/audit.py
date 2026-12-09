"""Post-score source check and independent two-target redshift calculation.

All native inputs below are transcribed from the cited papers. This script takes
no inputs from the registered comparison. Python standard library only.
"""
from decimal import Decimal as D, getcontext
import json,math
getcontext().prec=42
c=D(299792458)
surveyed=(D('49337.1'),D('1.4'))
clock=(D('49337.8'),D('4.3'))
k=D('1.000014');uk=D('0.000091')
al_gr=D('9.80')*D('0.33')*D('1e17')/c**2
g=[al_gr,D('-10.9')]
y=[D('4.1'),D('-9.8')];dy=[D('1.6'),D('2.3')]
dg=[D(0),D('.1')]
# Total errors in each target's original units for the registered ratio
# delta-method: the measured derivative w.r.t. its geodetic reference enters.
instrument=[(sy**2+(yg/eg*sg)**2).sqrt() for yg,eg,sy,sg in zip(y,g,dy,dg)]
reconstructed=clock[0]/surveyed[0]
audit={'tower_from_rounded_entries':float(reconstructed),
       'tower_error_from_rounded_entries':float((clock[1]**2+(reconstructed*surveyed[1])**2).sqrt()/surveyed[0]),
       'tower_geo_from_height_gravity_1e18':float(D('9.797248')*D('452.596')/c**2*D('1e18')),
       'Al_prediction_in_1e-17':float(al_gr),'Al_height_equivalent_to_one_stat_error_m':float(D('1.6')*D('1e-17')*c*c/D('9.8')),
       'targets_native_stat_and_reference_sd':list(map(float,instrument)),'models':{}}
for name,f in [('common',(1,1)),('half_Al',(.5,1)),('zero',(0,0))]:
    a=[D(str(i))*j for i,j in zip(f,g)]
    r=[yi-k*ai for yi,ai in zip(y,a)]
    d=[si**2+(ai*uk)**2 for si,ai in zip(instrument,a)]
    cross=uk**2*a[0]*a[1]
    det=d[0]*d[1]-cross**2
    Q=(d[1]*r[0]**2-2*cross*r[0]*r[1]+d[0]*r[1]**2)/det
    # A native-unit profiling check allowing an unknown common tower coefficient.
    b=(k/uk**2+sum(x*v/s**2 for x,v,s in zip(a,y,instrument)))/(1/uk**2+sum(x*x/s**2 for x,s in zip(a,instrument)))
    profile=((b-k)/uk)**2+sum(((v-x*b)/s)**2 for v,x,s in zip(y,a,instrument))
    assert abs(profile-Q)<D('1e-30')
    audit['models'][name]=dict(chi2=float(Q),p=math.exp(-float(Q)/2),
                               native_measured_minus_predicted=list(map(float,r)),
                               native_z=[float(ri/di.sqrt()) for ri,di in zip(r,d)],
                               native_covariance_off_diagonal=float(cross))
print(json.dumps(audit,indent=2,sort_keys=True))
