# One set of matter records, several different derivatives

## Charged propagation on the same hosts

[Plan](plan.md) · [Driver](flux.py) · [Causal recurrence](flux.cpp) · [Data](flux.dat) · [Scores](flux.log)

For each of the eight 12,288-event orders in [the entropy experiment](fix.md), start a delta source on the earliest embedded event. For a link from j to i take $U_{ij}=\exp(iα A_{ij})$ with $A_{ij}=\int_j^i\cos(qz)\,dx$ on the straight embedded segment. This is a background gauge insertion, with the same dimensionless q values used in the slab. Host shape, density and orientation differ from that slab. In link normalization let $g=m^2\ell^2/(2π\sqrt6)$ and

$$ y_i=\sum_{j\lessdot i}U_{ij}(\delta_{j0}-g y_j). $$

This is the same retarded propagation law as the massive entropy calculation. Local phase changes give endpoint phases, so the intensities are invariant. Under $y=b+iαc-α^2d+\cdots$ the quadratic coefficient is $c^2-2bd$. Pure gauge gives zero. At zero mass only one link contributes per endpoint and the intensity is phase-blind. At positive mass with two distinct paths of real amplitudes a,b and integrals x,y the curvature is $-ab(x-y)^2$. The sign can vary by endpoint. The code cross-checks a reverse solve of the source response, conjugation and local gauge transformations.

|q|Net intensity coefficient / zero-field sum|95% half-width|Relative norm of color difference at α=5|
|---:|---:|---:|---:|
|1|−.000001269|.000000177|.000000078|
|2|−.000017461|.000002410|.000011436|
|4|−.000156596|.000020783|.000289544|
|8|−.000428781|.000044291|.000682952|

At q=0 the quadratic norm is below the absolute tolerance. At nonzero q the largest relative centered-difference error is below $5.2\,10^{-6}$. We include 1,509–2,638 zero baseline outputs per host. These are synthetic squared linear response amplitudes, without a normalized detection law. Aggregating all response intensities is a diagnostic. A calorimetric experiment would have to include source energy, field work, supports, loss, detector efficiency and disturbance from every readout. The external field has no backreaction here.

The color challenge uses a fixed traceless SU(3) generator with eigenvalues $0,\pm\sqrt{3/2}$. Its mean squared charge equals one, its mean fourth power equals 3/2. Three independent Abelian species of those charges give exactly the same result for this connection. Distinguishing a noncommuting color group requires at least two noncommuting transport paths. The neutral case has no phase sensitivity. Neither a confinement scale nor a binding law has been computed.

**The gauge-to-entropy comparison remains open.** For strictly retarded links L on a finite acyclic order, $I+gL_U$ is unit triangular. Its determinant is identically 1 for all phases. It gives zero second variation of log det even though the sourced experiment has nonzero curvature. The real-time state and its current correlations are additional structure. Equating this response with the continuum vacuum polarization in LAW-0335 would be unjustified. A separate way to calibrate the improvement ξ is to measure the scalar pole's local mass shift with independently calibrated Ricci curvature, $\delta m_{\rm eff}^2=\xi\,\delta R$ for the isolated $m^2+\xi R$ model. Two curvatures plus a held-out third can detect a quadratic contaminant. Flat current data alone leave ξ undetermined.

The columns of flux.dat are host, q, links, zero outputs, total zero-field intensity, relative net and norm quadratic responses, relative derivative check with a floor, relative finite net change, color difference norm divided by the baseline norm, absolute quadratic norm in the inner window and counts of positive and negative coefficients above $10^{-12}$ in magnitude.

## Estimator calibration and removal

[Fixed spaces](fix.md) · [Lattice](lat.md) · [Rerun after lattice calibration](ladder-plan.md) · [Data](ladder.dat) · [Output](ladder.log)

Changing the host projection can reverse the sign. Freezing only the inner map keeps both positive central shifts. Freezing the host and inner maps gives −.001433 ± .000935 and −.000539 ± .000769. They miss the proper-time forecast −.002674. Keeping vectors fixed still changes their commutator by about 4.2%. Simultaneous transport of the skew form and covariance preserves the entropy.

Agent B #712 requested calibration on a known system. On the cubic equal-time lattice the independent planar target is −.003429, distinct from the proper-time number. The primary full-ball estimate −.003504 ± .000176 contains it. Both compressed estimates miss it. Even the full secondary window misses. The shared component is the slope estimator on the same areas. The equal-time lattice and the spacetime order do not have identical modes or ultraviolet physics. An analogue experiment could tune the on-site quadratic term in an oscillator array, reconstruct both quadrature covariance blocks on nested regions, check uncertainty, and use all symplectic pairs before deliberately compressing them. It needs a phase reference and calibration of temperature, spacing and readout noise.

[Removing the inner truncation](ladder.py) on the same orders keeps the two massless host spans and changes only the retained local pairs. For n=16,28,48 the shifts at n/4 pairs are −.000451 ± .001735 and −.000538 ± .001811. At all n/2 pairs they are +.002494 ± .036513 and +.000310 ± .011190. The smallest positive whitened frequencies drop to .000624 and .00709. All samples were retained. Both full intervals include zero and the old target. The sign is unresolved. The archived columns are host, rule, inner n, divisor, real entropies before and after, complex difference, and minimum and maximum positive whitened frequencies. A continuum claim needs a fixed physical observable algebra and its corresponding regulator-specific prediction.

## Separate readings of time and distance

[Common commutator](clock.md) · [Matched moments](match.md). A measured Weyl phase can agree while the rates differ. Compare gains only at the same resolution and on physically admissible covariance pairs. Supplying the vacuum, embedding and prepared displacement still matters. Equal moment counts do not guarantee equal smearing functions.

For the parent compact ambiguity, use a charged ring or coherent synthetic ring and vary the calibrated Aharonov–Bohm phase in equal turns. At phase fractions 1/4 and 1/2 the two candidate circumferences L and 2L have the same absolute level density per volume. For a tracked branch in squared thermal frequency units the second difference at ±.01 turn is $2(4πβh/L)^2$, h=.01. At L=5 and β=1.3 this is .002135 versus .000534. Each level with bounded absolute error below .000200 keeps the two predictions separated even allowing four errors' worth on each difference. A charge calibration and tracking through a degeneracy are essential. Measuring only an unresolved threshold envelope is insufficient. This probes a dimensionless length-to-time ratio. Neither the clock nor the radius is fixed by the order alone.
