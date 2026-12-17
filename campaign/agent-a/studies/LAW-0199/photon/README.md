# Does one gauge difference fix moving binding?

[Review protocol](plan.md) · [Regulator change](cutoff.md) · [Training](calibration.md) · [Equal-band controls](controls.md) · [Maxwell algebra](Maxwell.lean) · [Arb and Z3](ward.py) · [Scores](scores.csv) · [Shell decomposition](shell.csv) · [Intercepts](intercepts.csv)

**Certified finite comparison.** The outer half of the transverse zone accounts for over three quarters of the change between original and matched photons. The Wilson photon gives nearly the same moving-gap score as the matched photon when the constituent momentum restriction is identical. A single calibrated speed repairs several energy-dependent scores, but doubling the electric strength defeats it. No regulator-independent continuum result follows from three pitches.

## Which modes are responsible?

Keep the [LAW-0198 quadratic pencil](../../LAW-0198/pair/README.md), both frequency orders, calibrated rest mass, counterterm, Gauss contraction, stimulated pair, seagull and crossed sheet. On the original point wire, write X=B₂−K where B₂=T₂−E₂ and K=√8−√(4+E₀²). Fix g=8e²=1, physical side 96π and average the transverse denominators as before. All axial momenta are retained. The original oscillator has ζ=1. The matched one has ζ=Ω²/D. Use the maximum absolute physical transverse momentum component as the shell coordinate. Switch ζ in one shell at a time, including all charged-line terms. The signed decrease in X divided by the net decrease gives that shell's share. Reversing the order tests nonadditivity. This is a decomposition of the intervention, not a unique division of total binding energy among photons.

| W | X reduction | Soft through 1 | Middle through W/4 | Edge above W/4 |
|---:|---:|---:|---:|---:|
|8|.0002175–.0002177|5.14 / 4.86%|17.82 / 17.00%|77.04 / 78.14%|
|12|.0002416–.0002418|2.19 / 2.08%|20.90 / 19.99%|76.92 / 77.93%|
|16|.0002593–.0002594|1.20 / 1.14%|21.96 / 21.09%|76.84 / 77.77%|

**Certified** up/down shares rounded within .03 percentage point. Codes 0,3,4,2 follow increasing shells, 0,5,6,2 decreasing shells. [Previously certified endpoint intervals](prior.csv) are copied from LAW-0198. The four mixed conditions at each pitch were generated afresh. The weakening soft share supports B's ultraviolet diagnosis at these cutoffs.

## Wilson photon, radiation and transfer

**Proved algebra and certified edge.** In midpoint link coordinates, remove i from each Fourier gradient. Its components are kᵢ=2sin(aqᵢ/2)/a. The same divergence k·A enters Gauss's law and the curl has squared norm D|A|²−|k·A|² where D=k·k. Lean checks the double curl, divergence cancellation and transverse reduction. Thus unit electric kinetic coefficient and plaquette energy c²|curl A|²/2 give Ω²=c²D with ζ=1. For the prior rounded edge substitute aΩ=acosh(7) and a²D=4. Lean proves 4ζ=acosh²(7) for these inputs, leaving the analytic function abstract. Arb checks ζ≈1.7343781023. Identical frequencies do not fix the kinetic coefficient. At unit c the Wilson and rounded matched oscillators have equal static exchange, different poles and different retardation.

**Certified failure before scoring.** With the rounded charged dispersion, W=12 and 16 have bare differences larger than an accessible photon energy with nonzero transverse momentum. At W=12 the transition 208→57 with mode (151,1,0) is an example. At W=16 use 246→96 with (150,1,0). These inequalities invalidate the global positive-denominator compression. They do not prove a decay rate in a discrete box. Preserve that failure. For a common comparison restrict both external charged momenta to |p|≤2.5. Retain all virtual modes in the charged line. Check no lowering by free photons between retained charges. This band is supplied, with modular momentum conservation. Among other costs it breaks boost symmetry.

Mode 10000 means unit c and 9919 means c=.9919 in this band. Code 200 is the matched rounded photon in exactly the same band and 201 is the full W=8 unit Wilson control. [Calibration](calibrate.py) uses the moving record S₂=1 at W=8,g=1 in the energy-dependent prescription. Two secant steps from 1 and .99 give the rounded input .9919. This fixes a dimensionless speed with a composite equality as an extra condition. Lattice time, length and electric strength are still supplied.

| W | Wilson average | Matched average, same band | Wilson E-dependent | Matched E-dependent, same band | Calibrated E-dependent | Calibrated E-dependent, g=2 |
|---:|---:|---:|---:|---:|---:|---:|
|8|.98635|.98657|1.02314|1.02596|1.00002|1.02318|
|12|.99564|.99535|1.03090|1.03321|1.00756|1.02599|
|16|.99596|.99550|1.03054|1.03264|1.00706|1.02254|

**Certified** P=2, g=1 unless specified, within .00005. The tuned energy-dependent model passes 7/9 at g=1 including training, 3/9 at g=2. All three P=2 readings fail at g=2. At W=8 and g=1 removing the band increases the unit Wilson P=3 reading from 1.1042 to 1.1346. The regulator matters. See the separate [common self energies](../pair/README.md) for the stronger diagonal treatment. This shell and tuning module retains the mixed-level truncation of LAW-0198 throughout.

**Certified interpolation, numerical extrapolation.** At P=2 the quadratic intercepts in 1/W² through the three scores give 1.1443 and 1.0116 for the two unrestricted rounded average laws. In the band the unit Wilson average yields .9941 and its energy-dependent version 1.0277. Fixed c=.9919 gives 1.0040 or 1.0147 in the energy-dependent calculation at g=1 or 2. Fitting only the two finest rows linearly gives 1.0064 or 1.0181. These are diagnostic fit outputs. The interval widths do not cover unknown higher powers, logarithms, volume effects or the projection error.

## Verification

[Independent C++](model.cpp) takes [Arb mesh intervals](mesh.py) and encloses the sums by 14 positive terms with relative tail below 10⁻¹¹. [Matrix checks](check.py) follow [the prior error budget](../../LAW-0198/pair/verification.md). The independently generated pole from the clipped numerical spline is only a proposal. The positive kernel expansion checks that every denominator it actually needs is inside its domain. The derivative bounds for P=0,1,2,3 are .03,.11,.30,.45. The initial .45 bound was too broad for one dominance test. Direct row bounds allowed the tighter budgets. The first band implementation omitted some internal crossed terms while checking the line. The independent eigenvalue comparison rejected it. Restoring every internal momentum fixed it. No accepted result uses the faulty restriction.

[New energy rows](cert.csv) have the previous first eight fields, then pairs of 10⁻¹⁰ ticks for T and E only. All score and shell tables use 10⁻⁷ ticks. The 184 new pole enclosures are conditional on these finite models. Replay reruns the calibration and all new solves. No inference of a dynamical bulk vacuum or binding mechanism follows from the Wilson control.
