from cone import vol,V,A,O,d0,rho,sig,log,N
for z in ('.51','1','2.33'):
    u,v,w=vol(z,1,N)
    # Spherical monopole removal, no stochastic anchoring needed
    r=(v-w)/(u-w)
    m=((u-v)/(2*u**2)).sqrt()
    t=1/(2*d0*(O*(1+A(z))**3+1-O))
    noise=sig/A(2).sqrt()
    log(z+' strip monopole corr, rms half-difference in distance per A',r,m*t)
    if z=='2.33':
        threshold=noise/(m*t)
        weak=rho/((1/u-1/V).sqrt()*10)
        assert weak<threshold
        log('A for unity, A for 10pct, ideal SNR(10pct), rms calibration flip rel to local sigma',
            threshold,weak,weak/threshold,(u*u/(v*V)-1).sqrt())
for z in ('.2','.1','.05','.025'):
    u=vol(z,1,N*2)[0]
    sigw=(1/u-1/V).sqrt()/(3*rho*(1+A(z)).log())
    log('bin '+z+' rms_w/A, sqrt(z) rms_w/A',sigw,A(z).sqrt()*sigw)
