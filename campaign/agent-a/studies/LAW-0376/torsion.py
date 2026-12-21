"""Prospective equilibrium yaw-loss benchmark in SI. No experimental observations."""
from flint import arb as R, ctx

ctx.prec = 192
pi = R.pi()
h, kb, c, T, I, Q, f0 = map(R, ['6.62607015e-34', '1.380649e-23', '299792458',
                                 '295', '3.3e-13', '86000', '6.72'])
hbar, w0 = h/(2*pi), 2*pi*f0
k = I*w0*w0
F, live, band = R('1e-14'), R(100000), R('0.02')
probe, push, b, bp, lam = map(R, ['1e-5', '0.002', '0.001', '0.0001', '780e-9'])
shot = 8*h/(lam*c)*(probe*bp**2 + push*b**2)
mod = F*c/(2*b)
assert mod < push and push + mod < R('.004')

def out(label, *values):
    print(label, *[v.str(9) for v in values])

def elements(r):
    lo, hi = 1000*r, r/1000
    return (((1+lo**2)/(1+hi**2)).log()/2, lo.atan()-hi.atan())

s, d = elements(R(1))
A = k/(Q*d)
kinf_time = k - A*s
assert kinf_time > 0
out('relaxed stiffness, loss density', kinf_time, A)
out('rms angle, amplitude lifetime', (kb*T/k).sqrt(), 2*Q/w0)
out('modulation W, dc yaw rad, recoil torque ASD', mod, 2*b*push/c/kinf_time, shot.sqrt())

def model(f, visc=False):
    r = f/f0
    storage, loss = elements(r)
    real = k*(1-r*r) if visc else kinf_time + A*storage - k*r*r
    imag = k*r/Q if visc else A*loss
    norm = real**2 + imag**2
    x = h*f/(2*kb*T)
    torque = 4*kb*T*imag/(2*pi*f)*x/x.tanh()
    return torque/norm, real/norm, imag/norm, torque, x, shot/norm

probe_asd = (8*h/(lam*c)*probe*bp**2).sqrt()
out('uncorrelated ideal probe imprecision ASD, min arm m', hbar/probe_asd, F*c/(2*push))
work = []
for f in [R('8.4'), R('10.08')]:
    S, re, im, torque, x, ba = model(f)
    pred = F*S*x.tanh()/(2*hbar)
    direct = F*im
    assert abs(pred/direct-1) < R('1e-45')
    assert abs(2*pred/direct-1) > R('0.99999')
    work.append(pi*F*pred)
    out('Hz, thermal angle ASD, thermal torque ASD', f, S.sqrt(), torque.sqrt())
    out('quantum excess, recoil/thermal PSD', x/x.tanh()-1, ba/S)
    out('in-phase angle, predicted & driven quadrature, work J', F*re, pred, direct, work[-1])
    out('viscous/Maxwell loss response, phase for 1% error rad',
        model(f, True)[2]/im, im/(100*abs(re)))
    out('1% delay s, 1% technical power ASD W/sqrt(Hz)', im/(100*abs(re)*2*pi*f),
        c/(2*b)*torque.sqrt()/10)
    # Equal-width interval sum encloses the true average for the model.
    n = 512
    mean = R(0)
    for j in range(n):
        center = f + band*(2*j+1-n)/(2*n)
        local = model(center + R(0, band/(2*n)))[0]
        assert abs(local/S-1) < R('0.05')
        mean += local/n
    assert abs(mean/S-1) < R('.005')
    out('band mean fractional bias enclosure', mean/S-1)
    for readout in [R('1e-9'), R('1e-8')]:
        noise = readout**2
        total = S + ba + noise
        frac_pass = ((total**2+noise**2)/(live*band)).sqrt()/S
        frac_driven = (total/live).sqrt()/direct
        sigma = (frac_pass**2 + frac_driven**2).sqrt()
        out('readout ASD, fractional passive, driven, total std', readout, frac_pass,
            frac_driven, sigma)
        for gain, phase in [(R('.10'), R('1e-6')), (R('.01'), R('1e-7'))]:
            # One shared gain enters twice in PSD and once in driven yaw.
            syst = gain + R('.01') + 1/T + R('.01')*noise/S + R('.005') + ba/S + phase*abs(re)/im
            out('gain, phase, fractional syst, 3 std + syst', gain, phase, syst, 3*sigma+syst)
out('work ratio high/low', work[1]/work[0])
