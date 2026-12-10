"""Independent check of the five held joint predictions conditional on the protocol."""
from math import asin, tan, hypot, log, pi, degrees

PE = .6745
angle = asin(6378.388 / (299792.458 * 499.0052))
radar = degrees(angle)*3600, degrees(tan(angle))*3600 * (.001/PE) / 499.0052

def scores(data, model):
    # Integrate a common Gaussian offset by completing its square.
    center, u = model
    precision = u**-2 + sum(s**-2 for y, s in data)
    offset = sum((y-center)/s**2 for y, s in data) / precision
    penalty = (offset/u)**2 + log(precision*u**2)
    joint = -.5*(penalty + sum(((y-center-offset)/s)**2 + log(2*pi*s*s) for y,s in data))
    marg = -.5*sum(((y-center)/hypot(s,u))**2 + log(2*pi*(s*s+u*u)) for y,s in data)
    return joint, marg, offset/u

def run(name, sj, k):
    held = [(8.80329,.00455), (8.807,.0027/k), (8.806,.004/k), (8.8067,.0025/k), (8.7984,.0004/PE)]
    points = held + [sj]
    z = [(x-radar[0])/hypot(s,radar[1]) for x,s in points]
    mean = sum(y/s**2 for y,s in points) / sum(s**-2 for y,s in points)
    chi = sum(((y-mean)/s)**2 for y,s in points)
    mh = sum(y/s**2 for y,s in held) / sum(s**-2 for y,s in held)
    ch = sum(((y-mh)/s)**2 for y,s in held)
    ra, rm, ro = scores(held, radar)
    sa, sm, so = scores(held, sj)
    print(name, ' '.join('%.6f'%x for x in z), sum(abs(x)>3.291 for x in z))
    print('  joint %.6f marginal %.6f shifts %.6f %.6f chi2 %.6f'%(sa-ra,sm-rm,ro,so,chi))
    print('  Held mean %.9f free shift %.6f rival sigmas, held chi2 %.6f'%(mh,(mh-sj[0])/sj[1],ch))
    return sa-ra,sm-rm

print('Radar parallax %.10f sigma %.10f arcsec'%radar)
print('z in order Gill, Hinks photographic, Hinks micrometer, Perrine, Rabe, Spencer Jones, then number beyond 3.291')
print('Log scores are rival minus radar. Shifts are in calibration sigmas for radar then rival.')
a,b=run('Registered', (8.7904,.001),1.)
run('Adjusted_PE', (8.7904,.001/PE),1.)
run('Direct_PE', (8.790,.001/PE),1.)
run('Direct_and_1900_PE', (8.790,.001/PE),PE)
assert abs(a-7.43732218832784)<1e-8 and abs(b+19.987880307641987)<1e-8

print('Post-score sensitivity to shared plates. Direct Eros and earlier probable errors.')
data=[(8.80329,.00455), (8.807,.0027/PE), (8.806,.004/PE),
      (8.8067,.0025/PE), (8.79835,.00039/PE)]
for label,drop in [('all',()),('no Rabe',(4,)),('no Rabe or Perrine',(3,4)),('no Rabe or Hinks photographs',(1,4))]:
    obs=[x for j,x in enumerate(data) if j not in drop]
    m=scores(obs,radar)
    r=scores(obs,(8.790,.001/PE))
    print('%s n=%d joint %.6f marginal %.6f'%(label,len(obs),r[0]-m[0],r[1]-m[1]))
print('Rabe primary-digit z %.6f'%((data[-1][0]-radar[0])/hypot(data[-1][1],radar[1])))
