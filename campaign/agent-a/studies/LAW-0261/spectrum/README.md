# A second incoming particle changes ignition

**Independent mathematical attack on the pole truncation.** Can the 65 and 90 TeV carriers really prevent heating through the gluon cutoff? The canonical chiral coupling and QCD already permit absorption on a quark **and a gluon**. In an ideal bath the required plasma energy drops from (Q²−m²)/(2m) to Q−m. For Q=90 TeV and m=9.059 TeV that is a drop from 442.54 to 80.94 TeV. A hard, noncollinear subset suffices to reverse both negative ignition results in the reduced equations. No extra adjustable tail is required for this test.

[Initial protocol](plan.md) · [Rate](cut.log) · [Finite expansion extension](extension.md) · [Mass stress](thermal.md) · [Interval log](reach.log)

## Why pole positions are insufficient

For the original current, take isotropic positive energy matrices of the form ρ_j=Z_j(γ⁰−v_j γ·p̂+μ_j)/2 multiplying a normalized energy spectral shape. Here Z_j denotes its weight and v_j the signed spatial coefficient of a given branch. Neither is inferred from the pole energy alone. The chiral trace for a light line and a heavy line separated by (m,0) is

    Tr[ρ_l P_R ρ_H P_L] = Z_l Z_H (1−v_l v_H)/2.

The scalar numerator pieces vanish between the opposite projectors or by an odd trace. A Dirac pole takes v_j=|p|/E_j. The two chiral helicity numerators take v_l=±1. Replacing one by the other changes the weight even if the peak energy is held fixed. In a two-line spectral convolution the corresponding term integrates this weight times both energy shapes at ω and ω+m and the difference of their Fermi functions. A conserving calculation also needs the interacting vertex. The attack below computes a specific additional physical cut and checks its two interfering vertices together.

## A contribution to the thermal current

Use the canonical rotation of LAW-0260 with Yukawa strength Y=hQ/f, h=1. The chiral projection can be reversed with unchanged unpolarized result. Take Q as the carrier mass parameter. For the optional Dirac mass stress use a light mass L and a heavy mass squared S=Q²+L². The primary case has L=0. Take a massless gluon. Write p, k for the light and gluon momenta with energies x,y, P=p+k+(m,0) for the carrier, in signature +−−−. Set

    A=p·k=(Q²−m²)/2−m(x+y),   B=P·k=A+my,   C=P·p=A+mx+L².

At L=0 the inequality A≤2xy gives x+y≥Q−m. Equal energies and opposite directions attain the lower endpoint. This costs less than one-particle absorption by (Q−m)²/(2m). For a massive light line the angular upper bound becomes A≤y(x+√(x²−L²)).

Take the reverse radiative decay, as in the [chiral colored decay calculation, Appendix](https://arxiv.org/pdf/hep-ph/9205245). For transverse polarization ε and slash denoted by a slash prefix, summing both tree diagrams and stripping the color generator and coupling Y g_s gives

    M = ū(p) [ /ε (/p+/k+L) P_R/(2A) − P_R (/P−/k+√S) /ε/(2B) ] u(P).
      = ū(p) [ p·ε/A − P·ε/B + (B−A) /ε /k /(2AB) ] P_R u(P).

The two eikonal terms cancel at ε=k and /k /k vanishes. Write R=p/A−P/B. The polarization and spin sum contains the scalar term −2C R², the mixed term −2(B−A)R² and the square 2(B−A)²/(AB). Their sum is

    K = (Q²−m²+2L²) m² [A(2xy−A)−L²y²]/(A²B²) + 2(my)²/(AB).

The bracket is y² times the transverse light momentum squared. [Direct matrix evaluation](trace.py) uses the unsimplified diagrams, two physical gluon polarizations and an independent longitudinal replacement. It agrees to relative 10⁻¹² on 2,241 massless and 2,149 massive kinematic points. [Lean](Cut.lean) checks the minimum, polynomial trace reduction, positivity in the stated domain, balance and comparison lemmas. The spin rules and phase-space measure are analytical inputs. [Z3](exact.py) checks the witness x=y=Q/2 and three exclusions per mass for L=0. The witness energy is Q, below the one-quark threshold.

For a macroscopic radial occupation, the net relaxation coefficient uses the loss factor minus the inverse factor. With d=exp(−x/T), g=exp(−y/T), r=exp(−m/T),

    F = n_d n_g (1−n_Q) − n_Q (1−n_d)(1+n_g)
      = d g (1−r)/[(1+d)(1−g)(1+r d g)].

At finite radial occupation z the net particle loss is proportional to F[z−r/(1−r)]. This cut must also source fluctuations if used in the thermal radial kinetic equation. The present comparison uses only the coherent limit and zero chemical potentials. The distinction between relaxation and individual cuts matters in [thermal reheating](https://arxiv.org/abs/1305.0267).

Use the invariant measure d³p/[(2π)³ 2x]. Integrating out P leaves 2πδ((p+k+σ)²−S) on positive energies. The angular Jacobian 1/(2|p|y) cancels the corresponding factors in the momentum measures. Including 1/(2m) leaves dx dy/(64π³m). Sum over fundamental colors and gluons for a factor 4 and over charge conjugates for a further factor 2. Hence

    Γ_hard = Y² α_s/(2π² m) ∫ dx dy K F.

Restrict x and y to [.30,.65]Q and A≥xy. No integration through collinear or soft divergences. At T=m the numerical ratios to 4H₀ρ_v/D₀ are

| Q in TeV | One-quark pole | Hard cut | Restrict further to [.35,.60]Q |
|---|---:|---:|---:|
|60|10.62|175.68|118.26|
|65|.383|106.09|71.36|
|90|1.53 × 10⁻¹⁰|7.83|5.34|

[Quadrature](cut.py) compares orders 24 and 48 on intervals split at the angular boundaries. The compensated interaction h=0 gives zero. The pole column uses the parent c=.5 trace surrogate, with no edge smoothing needed at these points.

## From a positive rate to first crossing

This is an exploratory analytical extension with [Arb bounds](reach.py). Use N=ln a, H²=ρ/(3M²), D₀=m²f²/32, H₀²=D₀/(3M²), V=ρ_v=s(T/m)⁴, s=π²(106.75)m⁴/30. Start in pressureless D with no radiation. Assume all direct products behave as radiation. Take Γ₀=m³/(32π f²) and Γ_gg=4(.08/π)² Γ₀ max(1−T²/m²,0)^(3/2). The real cut uses α_s=.06 as specified in the plan. These fixed coefficients use the prior seed and scattering conventions. Direct invisible loss is bounded by 1.01Γ₀. No energy leaves V except through expansion. No thermal population of radials is tracked here.

With the gluon seed and only the pole in the visible width, there is a strict barrier at T=m for Q=65,90 TeV. Indeed D/H≤D₀/H₀ follows from D≤ρ≤D₀. With w=(Q/m)²−1, the pole at T=m is at most 12Γ₀(Q/m)² w(w+.5) exp(−w/2). This gives less than .606 and 2.42 × 10⁻¹⁰ respectively in the table's units. With zero external inflow the derivative V′ is then strictly negative at the barrier.

For the cut model use n=.2. While T≤2m and N≤n, H₀exp(−2N)≤H≤H₀exp(−3N/2). In units of D₀ the comoving D loss to visible particles is bounded by exp(4n)16s/D₀ since the comoving radiation source carries an extra factor a≥1. Comoving direct invisible loss is at most 1.01 Γ₀ n exp(2n)/H₀. Thus

    (D/H)/(D₀/H₀) ≥ exp(−3n/2) − exp(4n)16s/D₀ − 1.01 Γ₀ n exp(2n)/H₀ > .739.

Tile the energy square with side Q/200. Discard any cell not entirely inside the angular domain for the allowed masses. Bound K below with maximal A,B in the denominators and minimal 2xy−A−L²y²/A in the numerator, using separate endpoint bounds. In each temperature slab [t,u] of width m/200, bound dg below by exp(−max(x+y)/t) or zero at t=0. Use 1−exp(−m/u) for the remaining numerator and (1+exp(−.30Q/u))(1+exp(−Q/u)) as a denominator upper bound. Add Γ_gg(u). This yields a positive lower bound on V′=Γ_v D/H−4V in each slab without the pole. Divide each slab's energy width by its derivative lower bound and sum. A sum below n closes the comparison up to first arrival.

| Q in TeV | Bound on N to m | Bound on N to 2m | To 2m with any 0≤L≤m |
|---|---:|---:|---:|
|60|.00527|.01133|.01241|
|65|.00720|.01552|.01682|
|90|.03162|.08958|.09536|

The final column includes L=T/2 up to 2m. At 10% retained massless cut strength the certificate still reaches 2m at 60 and 65 TeV. It fails at 90 TeV. At 1% it fails at all three. Failure of the certificate gives no converse. These are interval checks of an analytical comparison and conditional inputs. Lean does not verify the continuum integration.

The sharp activation band is unsafe as a forecast. This hard subset is **not a lower bound on the inclusive interacting plasma rate**. Dirac mass insertions preserve the tree color Ward check but do not reproduce a chirally symmetric self-energy. Gluon dispersion, residues, other cuts, virtual corrections and the population of the hard tails all need a consistent calculation. At the upper end of the temperature test some admitted particles have energy only about T. Adding this cut to a pole model that already contains inclusive widths could double count. The result is a rival perturbative truncation with the same couplings, independent of the parent numerical integrator. It establishes neither late entropy sharing nor an absolute time or distance.

Run `bash replay.sh` with the parent environment. Use `--skip-lean` for numerical, interval and solver checks alone.

## A continuous interval of opposite outcomes

[Mass protocol](window.md) · [Common-coupling protocol](coupling.md) · [Interval driver](window.py) · [Boxes and bounds](window.log)

The comparison covers **every carrier mass from 60 to 90 TeV** at fixed m=9.059 TeV. The numerical quadrature is unnecessary for this result. For a closed bin [q,b], take physical cells of side 600 GeV wholly contained in [.30b,.65q]². Use q in the lower limit for A, b in the upper limits for A and B, and allow 0≤L≤m throughout. For the angular test use the upper limit of A−xy and the lower limit of y√(x²−L²). All lower bounds for the positive explicit factors proportional to Q² or Q²−m² use q. In the pole upper test use b for the polynomial factors and q for the exponential suppression. Recompute the finite-expansion argument in 200 temperature slabs of width m/100 and 120 adjacent carrier bins of width .25 TeV.

| Coefficients | Hard subset with seed, all Q in [60,90] TeV | Seed plus pole alone, all Q in [65,90] TeV |
|---|---|---|
| Seed .08, hard .06, h=1 | Reaches 2m by N<.107 | Cannot reach m |
| Common α_s in [.06,.08], magnitude of h in [.90,1] | Reaches 2m by N<.148 | Cannot reach m |

For the second row reduce the seed width by (.06/.08)² and the hard term by .90² in the lower test. The upper test at T=m always has zero seed and uses h²≤1. Its margin stays below .620 throughout [65,90]. Up to T=m both incoming energies then exceed 2.15T since x,y≥.30×65 TeV. Beyond that threshold the hard-particle approximation becomes less secure. Both bounds use 1.01Γ₀ as the cap on direct invisible loss. Additional nonnegative, fully deposited visible power is harmless for the lower test alone.

The tested range has log measure ln(90/60)=.4054651. The opposite first-crossing results hold over at least ln(90/65)=.3254224, or 80.259% of that range by dQ/Q. This is a parameter-volume comparison for specific reduced equations. No posterior or detection probability follows. Changing the primordial reservoir, allowing visible heat loss, or requiring a quantitative **final** visible fraction gives a different test.
