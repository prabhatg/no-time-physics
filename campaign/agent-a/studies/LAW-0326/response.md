# A pressure test for passive geometry

[Protocol](plan.md) · [Lean](Response.lean) · [Tensor and tower](field.py) · [Results](field.log) · [Probes](probes.log)

## The benchmark and a sharp obstruction

Take a real spatial Fourier mode along z in 3+1 flat spacetime (−+++). Write r for the energy amplitude and t for the sum of transverse stresses. At zero frequency set Txx=Tyy=t/2, Tzz=T0i=0. Equal transverse stresses and conservation are essential. Use the normalized [massless spin-2 exchange, eqs. 2.65–66](https://link.springer.com/article/10.12942/lrr-2014-7) with the common positive inverse wave-number factor removed. For source (r,t) and probe (s,u),

$$2T:T'-\mathrm{tr}(T)\mathrm{tr}(T')=rs+ru+ts,\qquad K=\begin{pmatrix}1&1\\1&0\end{pmatrix}.$$

A relative lapse x and strain y couple through rx−ty. The required *complete* quadratic energy is −g(r²+2rt)/2, with g>0. In particular a dust source slows a clock and expands the transverse ruler. A pure stress contrast changes only the clock. Amplitudes can be signed contrasts about a nonzero background.

Let the equilibrium energy be the infimum over a fixed state space of energies affine in the two sources. At the minimizing state for the midpoint, either endpoint minimum can only be smaller than the trial energy there. Add these two inequalities. This gives concavity, also by taking approximating minima. A quantum ground energy has this property by the variational principle. When twice differentiable, M=−Hess(E)/g is positive semidefinite. This includes any number of stable hidden equilibrium variables with source-independent domains and affine coupling. The midpoint lemma and the algebraic consequences are in Lean. Applying them to Hamiltonians and derivatives uses this analytical argument.

For v=(1,−2), vᵀKv=−3. If every entry differs by at most ε, positivity gives 0≤−3+9ε. **The best possible maximum error is 1/3**, attained by (2,1)(2,1)ᵀ/3. Fixing the first entry to one raises the minimum to (3−√5)/2 by the determinant inequality and the rank-one saturating matrix. Calibrate both dust readings to one and the pressure self coefficient must be at least one, against zero. Equivalently the midpoint along v already fails without any differentiability assumption for exact quadratic matching.

A bounded physical contact correction C adds at most O(k² C) in normalized units for g∝1/k². It cannot restore positivity to arbitrarily small nonzero wave number. A finite box, a divergent correction or removal of self-energies changes that argument.

**Rivals that survive.** Only measuring cross interactions is insufficient. Minimizing Q|z|²/2+z·(source+K probe) gives the desired cross block with diagonal blocks I and K² in normalized units. Probe couplings differ from source couplings. Test self responses, then exchange instruments. For unequal transverse pressures add (Txx−Tyy)(T′xx−T′yy) and, with off-diagonal shear, 4TxyT′xy. A single aligned chain has the passive kernel of (r+t)². The exclusion cannot be applied to it directly.

## Constraints and domain

Stationarize, with Q=1/g,

$$F=-Qy^2/2+x(r-Qy)-ty.$$

The multiplier imposes y=gr. The other equation gives x=−g(r+t), and F at the stationary point is the required energy. Maximizing over y first gives Qx²/2+x(r+t)+t²/(2Q). The direct stress term cancels the unwanted self response of the passive part. The indefinite auxiliary form is a saddle. Unconstrained minimization fails. The coefficients encode linearized Einstein gravity.

For equal transverse stresses at frequency ratio v=ω/k, conservation fixes T⁰ᶻ=vr and Tᶻᶻ=v²r. With d=1−v² the numerator is d(drs+ru+ts). Dividing out d away from the pole changes the normalized density coefficient to d. Direct contractions checked 2,401 paired choices per frequency including a separate anisotropy. Static errors are .0001, .01, .25 and .81 at v=.01,.1,.5,.9. Inverting the periodic spatial gradient squared with its constant mode projected out gives 0.0201% first-mode and 0.181% third-mode relative error at 128 cells. The prescribed period and grid supply length. The zero mode remains undetermined.

## Closed exchange and two independent phase probes

[Implementation](probes.py) · [All time samples](exchange.dat) · [Lean identities](Closed.lean)

In the one-excitation subspace a hop X also changes a link flux, with basis states (S occupied, flux 0) and (D occupied, flux 1). The destination occupation n equals the flux. The mode has source weight zero and destination weight one. In units E=ℏ=1 take

$$H=I+JX-\frac g2(r^2+\{r,t\}),\quad r=n+cJX,\quad t=wn,\qquad J=.25,\ g=.04.$$

The I includes the excitation in either S or D. The coefficient c specifies the mode weight of the controller interaction. Its preparation remains external. The generator is autonomous inside each run. The quadratic correction changes the hopping to J[1−gc(1+w)/2] and detuning to −g(1+2w)/2. The constant shift is −g(cJ)²/2. For hopping B and detuning Δ the transition from S is B² sin²(ΩT)/Ω² with Ω²=B²+Δ²/4. The simulation checks all 1,610 samples and total energy, including the interaction. Opposite mode placements (r,t) and (−r,−t) have identical Hamiltonians and hence even the lowest exact energy eigenstate has opposite probe shifts. Starting at S instead fixes an energy distribution. Dust and tension histories at c=0 have equal click probabilities at every observation time but different energy spectra.

Prepare two separate interferometers. Add ±h/2 times I to r for a clock probe or to t for a balanced stress probe. Interfere the two propagated states. The argument of their overlap divided by h tends to the integral of x or −y by differentiation of the propagator. This computes a calibrated phase. Preparing a balanced stress contrast, duration T=4, h and quadrature references are assumptions. Across h=.1,.01,.001 the finest result agrees with independent quadrature within 10⁻⁵. The h=.1 half-loss binomial counts have 2²⁰ attempts per quadrature. We clip a roundoff excursion at unit probability only after checking the 10⁻¹² bound. Wrapping the phase by 2π is invisible.

| Mode | Probability at T=4 | Integrated x | Integrated y |
|---|---:|---:|---:|
| Dust, c=0 | .707668 | −.043614 | .043614 |
| Tension, c=0 | .707668 | 0 | .043614 |
| Tension, c=.5 | .707668 | .000436 | .043178 |
| Completely compensated | .708073 | 0 | 0 |
| Energy compensated with residual pressure | .708073 | −.043628 | 0 |

The hidden copy has the dust readings with no visible count. The controller footprint changes even the tension null. The static interaction cannot be applied as an instantaneous relativistic communication law. In a direct extension −g n_A n_B, changing a remote preparation moves a local Y reading from zero to .039989 at unit evolution. A conserved local stress tensor and causal evolution remain mandatory. No reset, preparation or external readout work is claimed to be free.

## A falsifiable nonlinear completion

For nonnegative local energy r, define z=gr, y=z/(1+bz). Require the dust derivative to be 1−y and retain the work term −ty. The resulting total energy is

$$U_b=(1-1/b)r+\frac{\log(1+bgr)}{b^2g}-ty,\quad x=\partial_r U_b-1=-y-gt/(1+bgr)^2.$$

This is an added constitutive hypothesis on a positive-energy cell. It is not a completion of all signed Fourier modes or of general relativity. It reproduces the quadratic correction at weak coupling. For t=−r it predicts **x=−b y²**. At gr=.04, b=3 gives (−.003827,.035714) and b=4 gives (−.004756,.034483). No current measurement selects b. The tension equation follows exactly in the ansatz. Other smooth saturations can change it.

Unrestricted quadratic energy goes to minus infinity already at t=0. For |t|≤r, b>2 gives a linear lower bound (1−2/b)r. A single nondegenerate equally spaced tower at β=1, g=.04, w=t/r=1 gives log Z=.532606 at b=3 by cutoff 64, versus 61890.56 at cutoff 1024 for the quadratic truncation. At b=2 the worst-case growth is logarithmic, giving a convergent infinite tower only for β>4g in these units. This fixes a limited instability. It leaves the previous static metric potential and continuum gravity unresolved.

