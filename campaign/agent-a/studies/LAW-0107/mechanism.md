# A finite exchange with moving gravitational sources

## A shared rest energy

Adopt spherical Einstein gravity in 3+1 dimensions with signature −+++, G=c=1 and a static time normalization at infinity. Length, mass and time are in the same geometrized unit. Areal radius means circumference divided by $2\pi$. Take the material action $-\int \mu(A)d\tau$, $A=4\pi R^2$, in each internal state. The proposed common primitive is rest energy as a function of internal state and area. Its value enters inertia and the gravitational source. Its derivative sets the work law $d\mu=-p\,dA$. Its phase coupling is an additional quantum hypothesis. The gravitational field equations, matter symmetry, equations of state, switch and quantum rule are supplied.

Assume $dp/d\sigma=c_s^2=c$ constant within a segment, $\sigma=\mu/A$, and $w=p_0/\sigma_0$ at $R_0$. Integrating the area work gives

$$
\mu(R)=\frac{\mu_0}{1+c}\left[(1+w)(R_0/R)^{2c}+(c-w)(R/R_0)^2\right].
$$

The two terms in brackets, including the prefactor, are called U and V here. Then $p/\sigma=(cU-V)/(U+V)$. For the stiffening alternative, start a new segment at the compression threshold with the **same** $\mu$ and $p/\sigma$. This keeps energy and pressure continuous as compressibility changes. Sound speed and stress checks do not establish stability to nonspherical perturbations.

## Motion and impulses

For each timelike surface, write $f_\pm=1-2m_\pm/R$, $v=dR/d\tau$, $\beta_\pm=\sqrt{v^2+f_\pm}$. Use increasing outward areal radius on both sides and positive roots. In each vacuum segment the angular junction equation gives

$$
\beta_--\beta_+=\mu/R,\qquad
\Delta m=\mu\beta_- -\mu^2/(2R).
$$

This recovers LAW-0106 at zero speed. To first order in compactness and squared speed the excess over rest energy is $\mu v^2/2-m_-\mu/R-\mu^2/(2R)$. Solving for $\beta_-=\Delta m/\mu+\mu/(2R)$ gives the radial energy integral. [Proper-time dynamics](mechanics.py) differentiate it, extending continuously through turning points. Independently the pressure jump gives

$$
2R\dot v=4(p/\sigma)\beta_-\beta_+-(1+v^2-\beta_-\beta_+).
$$

[Probe](probe.py) uses this acceleration in annulus time, and [dual verification](dual.py) uses it in proper time. Vacuum clock factors satisfy $dt_\pm/d\tau=\beta_\pm/f_\pm$. See [Nakao, Yoo and Harada, sections II–IV and Appendix B](https://arxiv.org/abs/1809.00124) for spherical shell dynamics and four-momentum matching.

Initial radii are a=4 and b=10, annulus mass .95, exterior M=1.3. C is at the center and D at 18. Initial rest energies are $R(\sqrt{f_-}-\sqrt{f_+})$. Initial supports have $w=(1/\sqrt{f_-f_+}-1)/4$. At the first impulse choose the elastic state with w equal to the static value for the new vacuum masses at the starting radius. This material selection is an explicit input per packet family. No power is supplied along a free segment. Changes of internal energy at impulses pay the packet and recoil cost. A latch at zero speed can change pressure at the same rest energy. Its control, timing and erasure are idealizations.

A radial null shell carries a gravitational mass increment q. It is a collective pulse, a single excitation in the ideal transport model. In the pre-event rest frame let E be its energy, d=±1 its direction and η=+1 for absorption or −1 for emission. Four-momentum conservation gives

$$
\mu'^2=\mu^2+2\eta\mu E,\qquad
\mu'v'=(\mu+\eta E)v+\eta d E\beta_{\rm common}.
$$

The common vacuum side is the cavity at the inner boundary and the exterior at the outer one. Projecting the change through the junction gives $q=E(\beta_{\rm ann}+dv)$ with the pre-event annulus root at that interface. The pulse separates the two annulus masses until reception. In flight the enclosed gravitating mass, pulse and exterior shell increment sum to M. At static launch $E=q/\sqrt{f_a(.95)}$ and positive residual mass requires $q<0.399137675$. The earlier extended q=.45 pulse cannot be replaced by one such kick.

For q=.10 the proper launch energy is .138013 and the initial absorption energy is .111111. In the reverse events the rest frames have changed. For an emission followed by inverse absorption the energies satisfy $\mu E=\mu' E_{\rm inverse}$. The return energy at the inner shell in its approaching rest frame is .159421. [Cycles](cycles.csv) retain the raw energy differences and the corrected invariant check. This distinction is essential for a finite absorber.

## Synchronization and clocks

In the new middle vacuum, set

$$
L_m(x,y)=y-x+2m\ln\frac{y-2m}{x-2m}.
$$

If inner and outer first return durations measured in annulus time are A and B, the mismatch is $\delta=A-B-2L_m(a,b)$, with $m=.95-q$. A positive δ means the returning packet arrives before the inner crossing. The shortest nonnegative annulus waits at the two turns are $\max(0,-\delta)$ and $\max(0,\delta)$. Convert to proper waits using the local square roots. Any equal additional annulus wait preserves the match. This schedule uses prior trajectory information. Without latches the test is δ=0. The reverse packet comes from the outer shell's local crossing of b. The inner receiver cannot correct its trajectory after the fact.

Integrate flat cavity time during motion of the inner shell to obtain C. Integrate exterior time along the outer shell and add $2 L_{.95}(a,b)s_b(.95)/s_b(M)$ for the two initial or final static legs, where $s_R(m)=\sqrt{1-2m/R}$. This uses static synchronization of the start and end slices. It is not a simultaneity convention imposed on the dynamical interior. D accumulates exterior time times $s_D(M)$. The static reference at C accumulates $N_0 T$, with $N_0=s_a(.95)s_b(M)/s_b(.95)$ and T the complete asymptotic duration. Their difference is the motion offset. With a central probe shell use the cavity conversion at R=2 as well. Exterior reference energy placed at D leaves all interior timing in annulus units unchanged.

At held turning radii x,y the extra central lapse is determined by $N=s_x(m)s_y(M)/s_y(m)$. A positive shift requires

$$
x>\frac{2m}{1-[N_0 s_y(m)/s_y(M)]^2}.
$$

This explains the failed forecast. At q=.10 the first material compresses to 3.44303, below its threshold 3.59695. The stiff-inner material gives 3.62189, above 3.55473. The exterior round trip in D time for a stationary hold is

$$
2s_D(M)\left[L_M(y,D)+\frac{s_y(m)}{s_y(M)}
\left(L_m(x,y)+\frac{x}{s_x(m)}\right)\right].
$$

It assumes the hold lasts for the complete trip. This is a separate ranging measurement from the clock comparison. It is not a null ray propagated during the moving legs. The zero-transfer limit has unchanged ratio .748736309 and radar time 45.585929. The weaker scalar reader uses the same radii and gravitational increments and predicts $[1-g(m/x+(M-m)/y)]/[1-gM/D]$, with g=1.1503452 fixed once on the initial ratio. Its largest error is .008818. It borrows the trajectories and work budget, supplies no independent support dynamics and only tests a linear clock response. [Independent comparisons](static.csv)

## Results and restrictions

Of 21 cases, three exceed the single-kick ceiling, three lack a safe turn before the integration guard and one crosses the R=2 probe. The latter is retained as a mechanical trajectory only. Fourteen are usable. Five have positive central clock shifts. Neither of the two predicted positive cases for the first material succeeds. Both predicted radar decreases succeed. Pressure ratios are sampled and the independent turning-energy roots agree within $3.36\times10^{-13}$. The [shifted arrivals](miss.csv) are solved against the moving surface, keeping the residual energy and velocity instead of resetting by hand.

Holding the outer sound parameter at .8, the [resonance search](tuned.csv) gives three first-return solutions for q=.05,.10,.15. They are separately tuned. Their residuals stay below $1.6\times10^{-9}$ under an independent RK45 integration. A ±.0001 perturbation of the middle design's inner slope changes the mismatch by about .069. No latches are used on these trajectories. Repeating a cycle still requires a reversible trigger or counter. [Backreaction and record limits](quantum.md)
