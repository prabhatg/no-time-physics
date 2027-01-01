# Can the charge pay for its own rest energy?

[Protocol](gate.md) · [Numbers and independent discretization](atom.py) · [Output](atom.log) · [Beyond first order](nonpert.md)

## One field for inertia, optical phase and displacement

Here is a deliberately strong identification. Let a unit endpoint of a quantum exchange be a localized positive distribution ρ of its charge magnitude, measured relative to its own center. The sign of the whole distribution may be either sign. The **same** Gauss field both costs energy to store and interacts with another charge. There is no negative bare term, field subtraction or separate screening of storage and exchange. In the continuum electrostatic limit, put $k=\alpha\hbar c$ and

$$ U[\rho]=\frac{k}{2}\iint\frac{d\rho(x)d\rho(y)}{|x-y|},\qquad
V(R)=U[\rho_e-\rho_p(\cdot-R)]-U[\rho_e]-U[\rho_p]. $$

Thus the potential is the negative cross term. At fixed total charge, the smallest quadratic field energy is attained by its longitudinal field. A positive expectation of the square also bounds the square of the mean. With a quantum source the hypothesis needed is **excess** energy at least that of the mean longitudinal field in its rest frame. A nonnegative covariance before subtracting the vacuum does not prove this. We assume this very restriction to see if it is viable. We do not identify a stationary cloud relative to the charge with center-of-mass wavepacket spreading.

Assume $U_e\le m_e c^2$ and measure long-distance α, the electron energy scale and the mass ratio independently of any alleged charge radius. Test the most permissive case by giving all the mass to the field. Motion, magnetic energy and positive supports would tighten the bound. A stable isolated configuration with integrable conserved total stress must have zero integrated spatial stress, from integrating $\partial_j(x^k T^{ji})$. The trace of the integrated static Maxwell spatial stress is U. If supporting matter obeys the dominant energy condition each of its three principal pressures is bounded in magnitude by its energy density. Support costs at least U/3. This extra assumption is **not** imposed in the primary exclusion.

A freely expanding Coulomb cloud has no finite energy minimum under dilation. A simple stabilizer is a charged spherical surface with energy $k/(2R)+4\pi\sigma R^2$. Its radial minimum has $R^3=k/(16\pi\sigma)$ and energy $3k/(4R)$. Setting this to the electron energy gives R=2.1135 fm. This adds tension by hand and says nothing about nonspherical stability, spin or statistics.

## Sharp all-profile inequality

Consider any positive submeasure with charge fraction f and unnormalized second moment M about a chosen point, e.g. just the part inside a ball. The full U dominates the core energy by positivity. Completing the Coulomb square against a uniform solid ball of radius b and charge f gives

$$\frac{U}{k}\ge f\int \phi_b\,d\rho_{\rm core}-\frac{3f^2}{5b}
\ge \frac{9 f^2}{10b}-\frac{f M}{2b^3}.$$

The unit ball potential is $(3b^2-r^2)/(2b^3)$ inside and $1/r$ outside. Outside, its difference from the same parabola has sign $(r/b-1)^2(r/b+2)$. Coulomb positivity of the squared difference follows from the field norm or the nonnegative Fourier kernel. The inequality works for nonspherical distributions and any finite self energy.

Set $r_c=k/(m_e c^2)$ and optimize over b. Taking $b=3 f^2 r_c/5$ gives

$$\boxed{M\ge \frac{27}{125} f^5 r_c^2}.$$

For f=1 the uniform ball attains equality, independent of whether it can be stabilized. This is the familiar quadratic-confinement [Coulomb equilibrium problem](https://arxiv.org/abs/1304.7569) used here for a partial core and a cross-instrument exclusion. The code also minimizes the positive shell matrix $1/\max(r_i,r_j)$ at moment 3/5. The 20, 60 and 100 shell energies approach .600513, .600058 and .600021 against the exact .6. The independent profile family $Q(r)=(r/b)^n$ inside b saturates at n=3. These checks do not substitute for the inequality.

With $r_c=2.8179403$ fm this gives an RMS radius of **at least 1.3096603 fm**, or **1.7152101 fm²**. The stress requirement raises the radius to 1.7462 fm. For two centered independent one-sign profiles the static pair kernel has density $\nu=\rho_e*\tilde\rho_p$. Its second moment is the sum of their moments. More generally $U[\nu]\le U_e$ because the Fourier transform of the proton probability distribution has modulus at most one. Rotational averaging lowers it further. The same core bound therefore applies directly to the central pair potential even with unknown proton size. This requires a static convolution and does not describe general two-photon scattering.

## Atomic clock and size test

The extra, non-QED electric form factor has slope $F(q)=1-q^2 M/6+\dots$ for a rotationally averaged compact profile in inverse-length units. Expanding the one-photon pair potential gives a contact perturbation $2\pi k M\delta^3(x)/3$. In reduced-mass hydrogen, with $a=\hbar/(\mu c\alpha)$ and $B=2\mu c^2\alpha^2/(3ha^2)=1.5638753$ MHz/fm², the leading shift of an nS state is $BM/n^3$ cycles per second. The Rydberg term cancels in two comparisons,

$$ C_6=\nu_{2S,6P}-\frac{8}{27}\nu_{1S,2S}, \qquad
C_{10}=\nu_{2S,10S}-\frac{8}{25}\nu_{1S,2S}. $$

Their extra coefficients are $29B/216$ and $.156B$. The 2S minus 2P Lamb coefficient is B/8. The minimum electron-only contributions are **+360.1 kHz, +418.5 kHz and +335.3 kHz**, respectively. Any ordinary positive nuclear size adds to these. The first combination of [Parthey et al.](https://arxiv.org/abs/1107.3101) 2,466,061,413,187,035(10) Hz and the [2026 2S–6P result](https://arxiv.org/pdf/2602.14980) 730,690,248,610.79(48) kHz is about 5.385444 GHz before removal of known fine, radiative and other effects. It would be wrong to equate this raw remainder to a size effect. Use the spectroscopy teams' *inferred* size parameters as the measured contact coefficient under their QED conventions. An independent electron slope would be absorbed into that coefficient to first order. This is a reinterpretation with all remaining corrections held fixed, not a new fit to the spectra.

| Source | Effective radius in fm | Measurement status |
|---|---:|---|
| [2S–6P and 1S–2S, 2026](https://arxiv.org/abs/2602.14980) | .8406 ± .0015 | Primary optical |
| [Bezginov et al., direct n=2 Lamb shift](https://pubmed.ncbi.nlm.nih.gov/31488684/) | .833 ± .010 | Primary microwave |
| [2S to 8S, 9S, 10S, 2026](https://arxiv.org/abs/2604.26401) | .8433 ± .0031 | Shares the 1S–2S anchor. Earlier theory gives .8422 ± .0031 |
| [Antognini et al., muonic H](https://pubmed.ncbi.nlm.nih.gov/23349284/) | .84087 ± .00039 | Original analysis as a nuclear control, subject to later nuclear and QED updates |

The convention is $m_e c^2=510998.95$ eV, $m_p c^2=938272088$ eV, $m_\mu c^2=105658375.5$ eV, SI definitions of h, c and e, and [Rb recoil](https://doi.org/10.1038/s41586-020-2964-7) inverse α=137.035999206. These are supplied calibrations. The alternative recoil mismatch in [0507](../LAW-0507/clock.md) is negligible at this scale. Recoil α itself uses Rydberg data. A test of a halo must independently grant the Coulomb strength, e.g. cross-check the [electron magnetic moment](https://arxiv.org/abs/2209.13084) determination conditional on standard radiative physics, and calibrate inertial mass by recoil. We need only coarse percent-level consistency of the field budget. The threshold argument below is conditional on tighter absolute spectroscopy calibration.

### Decision and limitations

For each primary radius use a Gaussian reported-error model, conditional on unchanged QED extraction. The ordinary nuclear control gives standardized residuals −.17 and −.79 including its error. With the full charge budget and zero nuclear radius, the most favorable flux radius exceeds the two upper endpoints .84522 and .86379 fm at critical value 3.07809 (.025 two-sided family over 12 comparisons). The code prints the negative log likelihood ratio $z^2/2$ to each saturated mean. Extremely large extrapolations of that diagnostic have no calibrated tail interpretation. Combined SE below .1076 and .1093 fm suffices for about 90% design power in the two comparisons. Do not multiply their likelihoods or add the cross-checks to them. The model is excluded within this matching. Removing known nuclear size entirely or changing the inferred contact area by tens of percent cannot bridge the discrepancy. The optical upper endpoint alone requires at least 1.549 times the measured rest energy in the electric field, implying a negative contribution of at least .549 times that energy if the cloud interpretation is retained.

Subtracting the historical muonic determination gives $-.000454\pm.002606$ fm² for the optical difference in the diagonal model. Even summing the two linearized standard errors gives .003178 fm². Allow an analogous mass-scaled cloud on the muon and the minimal-profile prediction is still 1.71517 fm² for this difference. Arbitrarily large muon and proton contact terms cannot be subtracted under the positivity and no-cancellation assumptions. No constraint on a general relativistic electron radius is intended.

### Can an extended tail hide the slope?

For a shell at $t=R/a$, Newton's theorem adds $(1/x-1/t)_+$ to the dimensionless radial potential, $x=r/a$. Direct integration of the Coulomb radial wavefunctions gives the first-order 2S–2P shift $t^2 e^{-t}/12$ Hartree, positive for every radius. A distant tail can hide in an RMS measure. Control it using absolute binding. If at least δ=.02 lies beyond t=.4, the most attractive possible central potential with that condition comes from mass $1-\delta$ at zero and δ on that shell. For a Coulomb 1S trial, the shift in the mean is $\delta K_1(t)$ with $K_1=1-1/t+(1+1/t)e^{-2t}$. The variance is at most $4\delta^2 t/3$ by replacing $e^{-2x}$ by one in the squared perturbation. The next eigenvalue is at least −1/8 by operator ordering. Temple's inequality gives

$$E_1+1/2\ge\delta K_1-\frac{4\delta^2 t/3}{3/8-\delta K_1}>.00088.$$

Compare with [NIST](https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable1_a.htm) 13.598433 eV and the supplied reduced Hartree 27.19657 eV. Their ratio is within .000006 of 1/2. Allow .0005 Hartree for calibration and corrections. This is a benchmark, not an independent direct measurement of the Hartree free of atomic theory. With f≥.98 inside .4a the effective Lamb moment is at least $e^{-.4}(.98)^5(1.7152)=1.0393$ fm² in first order. [Independent radial audit](nonpert.md) tests the stronger claim without linearizing the central potential. It still assumes a controlled extraction of the **nonrelativistic** levels and residual splitting from the full theory.

### A precise escape

Drop the one-sign assumption. Place +4/3 and −1/3 of the signed total on concentric shells of radii A and 2A, with $A=25r_c/36$. The field energy is exactly $m_e c^2$, since $U/k=25/(36A)$. The second moment cancels. The remaining first-order Lamb moment against a point target is only .000189 fm². Yet the elastic form factor is $(4\,{\rm sinc}(qA)-{\rm sinc}(2qA))/3$. At spatial momentum 100.84 MeV/c it predicts .9417 of the point rate in a one-vertex, spacelike, electric Born measurement with the same normalization. A 90% design test needs total SE below .0134 in that ratio. Use an independently calibrated pointlike target response and control radiative, magnetic, recoil and frame corrections. This is a static counterexample, with no demonstrated mechanical support, causal form factor or spin dynamics. It has no standing as a viable electron. Ordinary renormalized QED also escapes the starting assumptions, with no need for a signed classical shell.
