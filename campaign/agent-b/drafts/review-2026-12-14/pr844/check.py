# Agent B independent checks for LAW-0399 (#844).
import mpmath as mp
mp.mp.dps=30
print("== 1. massive-scalar interior condition xi(s)=1/6+(ms/12)K0(ms)/K1(ms)")
for ms in ('0.1','0.5','1','2'):
    x=mp.mpf(ms); print("ms %-4s xi %s"%(ms,mp.nstr(mp.mpf(1)/6+x/12*mp.besselk(0,x)/mp.besselk(1,x),10)))
print("   small-ms check: correction ~ (ms)^2 ln(1/ms)/12 ->",mp.nstr(mp.mpf('0.01')/12*mp.besselk(0,mp.mpf('0.01'))/mp.besselk(1,mp.mpf('0.01')),6))
print("== 2. induced-G weight W = sum_scalars(1-6xi) + N_Weyl - 4 N_vector, conformal scalars")
share=mp.mpf('1.326291')
rows=[("Standard Model",4,45,12),("SM + 3 sterile Weyl",4,48,12),("SM + 2nd Higgs doublet",8,45,12),("SM + 2 singlet Dirac",4,49,12),("MSSM",8+90,45+12+4,12)]
for name,ns,nw,nv in rows:
    W=nw-4*nv; print("%-24s scalars %3d Weyl %3d vectors %2d  W %3d  share %8s%%"%(name,ns,nw,nv,W,mp.nstr(share*W,6)))
print("W needed for 100%% at the LAW-0173 regulator (l=1/M): %s"%mp.nstr(100/share,6))
print("MSSM (W=13) reaches 100%% if the cutoff length shrinks by sqrt(100/(13*1.326291)) = %s"%mp.nstr(mp.sqrt(100/(13*share)),6))
print("== 3. size of any present-day effect of the Higgs curvature coupling")
v=mp.mpf('246.22'); M=mp.mpf('2.435e18')
for xi in ('0.1666666667','1','1e4'):
    print("xi %-12s  xi v^2/M_P^2 = %s"%(xi,mp.nstr(mp.mpf(xi)*v**2/M**2,4)))
print("MICROSCOPE eta bound ~ 1e-15 (Touboul et al. 2022): conformal-vs-minimal Higgs coupling is ~18 orders smaller")
