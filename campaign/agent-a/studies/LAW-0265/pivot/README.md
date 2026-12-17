# Move the observed pivot to positive X

**The negative crossing is a preparation choice.** An entirely positive trajectory fits three inflation targets if the source is freely adjustable. The seven-flavor threshold estimate cannot supply that trajectory in the tested slow-roll regime.

[Design](design.md) · [Bound](bound.py) · [Arb and Z3 log](bound.log) · [Background and modes](run.py) · [Examples](run.log)

## Where the crossing entered

The [parent mode calculation](../../LAW-0261/single/roll.py) uses the zero of X as its pivot event. It initializes near the negative root of the classical force. Hence both signs are required for **that** fit. A measurement of scalar power or spectral index has no direct access to the sign of X. This independent check varies the pivot position P=X₍*₎ and pays for it as an extra choice. Use a real canonical trajectory, an externally prepared alignment and a single adiabatic mode. Retain the [inherited targets](../../LAW-0261/single/README.md) for comparison. Here N counts expansion e-folds, H is the supplied plateau Hubble rate, M the reduced Planck scale, f²=M m_p and G⁴=3M²H². Energies are in GeV.

## Continuous exclusion within a stated local regime

On the small-field plateau set v=dX/dN, v′=3(g−v) and

    g(X)=a+bX+cX³,    a=L/(3H²),    c=8/m_p²,    m_p=.938272.

This is the near-origin truncation with an aligned constant source L. Use the [earlier threshold box](../../LAW-0264/flavors.md) as a hypothesis, so 0≤L≤.122L₀ for L₀=2.0071×10⁻¹⁵ GeV³. At P≥0 require b≥0, 0≤v₍*₎≤2g(P), g′(P)≤d=.020 and .94≤g(P) 2π√Aₛ/H≤1.06 with Aₛ=2.1×10⁻⁹. These last two inequalities widen the designed leading slow-roll equalities after inspection of the refits. They are explicit local assumptions, not consequences of every spectrum with the fitted tilt. Assume an expanding monotone forward branch and that the same polynomial upper bound on g holds for .45 GeV beyond P. The latter is an extrapolation beyond the small-mass chiral regime. Departures that reduce the force are allowed.

1. Since g(P)−a≤dP−2cP³≤q=(2d/3)√(d/(6c)), one has g(P)<u=.001130. Otherwise 3(u−q)(u 2π√Aₛ/1.06)² would exceed .122L₀. The upper bound on H follows from the other inequality. The target N=32.9404+ln(G/1555848.307) with .1 tolerance is then **below 32.788**. Its reheating shift −.08 is held fixed.
2. Since 3cP²≤d, the force at P+s is bounded by F(s)=u+ds+√(3dc)s²+cs³. Let w be the velocity under this larger force with w(0)=m u, m=2 or 1 for the tighter initial-speed restriction. This comparison orbit reaches B=.45 first. The system in displacement and velocity is cooperative for increasing F. At a first boundary where speeds coincide the upper orbit has at least as large an acceleration. Equality follows by continuous dependence after arbitrarily small strict upper perturbations.
3. Define r=2/(1+√(1+4F′(B)/3)). Then w≥rF throughout, because at equality the N derivative of w−rF is F[3(1−r)−r²F′(s)]≥0. In the displacement coordinate 1/w=1/F+(dw/ds)/(3F). Integration by parts therefore gives

       N(B) ≥ ∫₀ᴮ ds/F(s) + [r−m+r ln(F(B)/u)]/3.

The lower integral sum with 8192 equal cells and right endpoints exceeds 32.4173. Including the velocity lag gives **N(B)>33.0317** even for m=2 and >33.3650 for m=1. Reaching f takes longer. Arb checks the numerical inequalities and Z3 checks four algebraic reductions. The comparison and integral argument are analytical. This screen can fail for a variable condensate at the pivot, a different quartic, an extra source, non-attractor perturbations or a different expansion history.

## Constructive rival with a free source

Start at X=.0001 with zero velocity. Fit a,b,H to N, Aₛ and nₛ at each chosen P. Integrate to f using u₁=asinh(X/.002), speed dX/d(Ht), F₁=1−q₁(X/f)²−(1−q₁)(X/f)⁴ and q₁=bf²/(4M²). Restore the polynomial force factor F₁, the (1−q₁) quartic factor and kinetic contribution to H. The constant force continues formally, omitting its tiny energy density relative to the plateau. This continuation defines a count to first f, not a post-inflationary model.

Use the parent's constant-H mode equation in ξ=k/(scale factor × H) with initial data (δ,δ_ξ)=(1−iK,K) at ξ=K. Its longitudinal mass in units H² is −3g′. Project onto v ten e-folds after horizon crossing, taking symmetric derivatives in ln k. Refit at K=50 with .075 steps in ln k. Check at 350 with .05 and tighter background step. The following checks are numerical.

| P | G in PeV | b | L/L₀ | Prior e-folds | N to f | Running |
|---|---:|---:|---:|---:|---:|---:|
| .015 | 1.35993 | .012793 | .38254 | 10.783 | 32.806 | −.00217 |
| .022 | 1.28831 | .006166 | .26905 | 17.891 | 32.752 | −.00300 |
| .024 | 1.26963 | .003765 | .24862 | 20.097 | 32.737 | −.00320 |

All three give Aₛ within .001% of 2.1×10⁻⁹ and nₛ within .000001 of .965 at the refined settings. The first fails the 12 e-fold preparation test for longer wavelengths. At P=.022 the start of the ln(k/k₍*₎)=−6 mode at K=350 occurs at X≈.00684. The log uses −1 when that launch precedes preparation. Changing the initial X to .001 with v=g or .007 at rest still leaves over 12 e-folds at .022. The local tilt ratio and its running use only the central three k modes. This is a timing check, not a calculated large-scale spectrum.

At P=.022 the central DUUQQL estimate would require condensate multiplier ≈860, outside [0,10]. The largest U mass at the pivot would be about .417 Λ₇, outside the .1 Λ₇ light-quark check. Thus no seven-flavor completion follows. A secure extrapolation requires an interacting potential across the thresholds plus a new thermal history at the changed G. Angular and chiral fluctuations, metric mixing beyond the parent approximation and later perturbation conversion remain untested. The running is a potential discriminator only under the specified source and mode preparation. Absolute clock and length scales still come from the background.

Run `bash replay.sh` with the study requirements to check the saved coefficients and logs. `python run.py --refit` optionally repeats the parameter search from coarse guesses.
