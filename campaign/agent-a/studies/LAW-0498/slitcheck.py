"""LAW-0498 slit audit. Standalone Python 3. No fitted inputs."""
from math import exp, fsum, sqrt

# arXiv:2410.10664 Fig 4b. Page 18 rendered 1920 x 1080.
# Crop origin (1000,120), horizontal and vertical pixel coordinates.
# x, y, half vertical error bar, horizontal ends (None = obscured).
PIXELS = (
    (126.7,106.7,14,None),
    (171.2,231.5,34,None),
    (220.7,273.4,29,(207,235)),  # overlaps next marker
    (231.4,259.1,30,(209,254)),
    (259.0,442.1,32,(230,287)),
    (325.3,478.5,22,(285,362)),
    (441.6,536.5,33.5,(344,536)),
    (542.0,662.9,22,(384,671)),
)
SX, SY = 4/(763-105.5), .7/(745.8-41.7)
ETA = 1/(2*1.60)            # ground rms momentum in recoil units
ALT = sqrt(3.7710/36.0)     # D2 recoil and axial frequencies, kHz
SIGMA_REF = .0165           # radians


def extract():
    for x, y, h, ends in PIXELS:
        bounds = None if ends is None else ((x-ends[0])*SX, (ends[1]-x)*SX)
        yield (x-105.5)*SX, .2+(745.8-y)*SY, h*SY, bounds


def thermal(n, eta):
    a = 1+2*n
    return exp(-2*eta**2*a), 4*eta**2/a, 4*eta**2*a


def spectral(n, eta, depth):
    # Independent Fock calculation. Evaluate L_j(4 eta^2) recursively.
    r = n/(1+n)
    x = 4*eta**2
    p, prev, lag = 1-r, 0., 1.
    amp, info = [], []
    for j in range(depth):
        pp = p*r
        amp.append(p*lag)
        if p:
            info.append(x*(j+1)*(p-pp)**2/(p+pp))
        prev, lag = lag, ((2*j+1-x)*lag-j*prev)/(j+1)
        p = pp
    return exp(-x/2)*fsum(amp), fsum(info)


def rms(xs):
    return sqrt(fsum(x*x for x in xs)/len(xs))


def main():
    rows = list(extract())
    err = []
    print("n   dn(-/+)   V   dV   pred-width   pred-freq   resid-width   Fphi   Fkin")
    for n,v,sv,b in rows:
        bars = "hidden" if b is None else "%.3f/%.3f" % b
        pred,fi,kin = thermal(n,ETA)
        print("%.4f %s %.4f %.4f %.4f %.4f %+.4f %.4f %.4f" %
              (n,bars,v,sv,pred,thermal(n,ALT)[0],v-pred,fi,kin))
        for eta in (ETA, ALT):
            for d in (128, 256):
                err.extend(abs(x-y) for x,y in zip(thermal(n,eta),spectral(n,eta,d)))
    assert max(err)<1e-8
    print("Fphi lower floors conditional on exact V, attenuation only, transfer")
    for n,v,sv,_ in rows:
        def floor(c):
            return 16*ETA**4*c*c/(1-c*c)
        assert floor(thermal(n,ETA)[0]) <= thermal(n,ETA)[1]
        print("n %.4f lower at V %.5f, at V minus bar %.5f" % (n,floor(v),floor(v-sv)))
    print("max abs discrepancy closed vs spectral, depths 128/256 < 1e-8")
    print("eta width %.7f eta freq %.7f width implies f=%.5f kHz" %
          (ETA,ALT,3.7710/ETA**2))
    for name, model in [
        ("width",lambda n:thermal(n,ETA)[0]),
        ("freq",lambda n:thermal(n,ALT)[0]),
        ("ground",lambda n:thermal(0,ETA)[0]),
        ("pure_gaussian_from_total_dp",lambda n:exp(-2*ETA**2/(1+2*n))),
        ("width_95pct_contrast",lambda n:.95*thermal(n,ETA)[0]),
    ]:
        diff = [v-model(n) for n,v,_,_ in rows]
        worst = max(range(len(diff)), key=lambda j:abs(diff[j]))
        print("%s RMS %.5f largest signed residual %+.5f (row %d)" %
              (name,rms(diff),diff[worst],worst+1))
    print("reference-only loss %.6f" % (1-exp(-SIGMA_REF**2/2)))
    for j in [0,4,7]:
        n,v,sv,b=rows[j]
        # Illustrative per-axis error rectangle. For hidden horizontal
        # bars bracket by 10 px marker radius. Not a confidence region.
        lo, hi = b if b is not None else (10*SX,10*SX)
        print("row %d V-range %.4f %.4f width-pred-range %.4f %.4f" %
              (j+1,v-sv,v+sv,thermal(n+hi,ETA)[0],thermal(n-lo,ETA)[0]))
    e = max(3*SY+abs(thermal(n-3*SX,ETA)[0]-thermal(n,ETA)[0])
            for n,_,_,_ in rows)
    print("3px coordinate stress max residual shift %.5f" % e)
    print("n=1 Fock V %.6f Fphi %.6f" %
          (exp(-2*ETA**2)*abs(1-4*ETA**2),12*ETA**2))
    print("nbar=1 thermal V %.6f Fphi %.6f kinetic %.6f" % thermal(1,ETA))


if __name__ == "__main__":
    main()
