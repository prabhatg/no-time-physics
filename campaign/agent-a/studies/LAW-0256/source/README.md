# A trace impulse gets the mean right and the spatial response wrong

[Initial protocol](plan.md) · [Initial states](prep.py) · [Direct and reduced equations](wave.cpp) · [Readout](run.py) · [Trajectories](path.log) · [Spectra](spectrum.log) · [Scores](score.log) · [Infrared challenge](extra.md)

The mean scalaron velocity agrees with the spatial average of local kicks at leading order by periodicity. Keeping the same calibrated source at every point yet omitting spatial propagation gives **86% and 186% rms errors in the fluctuating velocity** on the two tested lines at z=900. The nonzero modes carry substantial *relative* response, with very small absolute energy. These modes have physical momenta far above the 5 meV vacuum mass. This energy is not a cold relic density.

## Coupling and reduction

Use [LAW-0253](../../LAW-0253/dynamics.md), M=2.435×10¹⁸ GeV, m=5 meV, mI=10.7819495619 GeV, G=1500 GeV, d=G⁴/(Mm)². Write A=exp(βq+Bq²/2), β=1/√6, α=β+Bq. On the fixed branch use U=3(A²−1)²/4 and B=0. On the changed branch take U=q²/2 and B=330814, the rounded B* hypothesis. Solve U′(q₀)+4α₀ A₀⁴d=0 once at the plateau. Take the supplied Jordan variables z=mI t_J, X=mI x_J with origin of z at the nominal first outer turn. Throughout the run retain q₀ plus its perturbation, with no forced minimum tracking. The scalar source is evolved without any dust switch. The test-field response sets the geometry and conformal factor in the differential operator to their frozen values. Its normalized variable W obeys

    q=q₀+ε W,      ε=α₀ A₀² d (m/mI)²,
    Wzz−ΔW=F=4−Θ,     W=Wz=0 at launch,
    dq/d(mt_E)=α₀ A₀³ d (m/mI) Wz.

Indeed z=A₀ (mI/m) mt_E. The spatial derivative rescales identically. Equilibrium cancels the unperturbed source. We omit the small restoring/mixing term below, cosmic drag on W, metric perturbations and the response of the prescribed source to q. With those assumptions the *same* retarded kernel applies on both branches. Their normalization ratio is fixed by the action. Unknown incoming scalaron waves, even with zero mean, can change the result. The launch has a nonzero field velocity and no earlier incremental scalaron history. The comparison against the older pulse has that preparation difference.

Take p=∂z y, g=3H/mI and pz=Δy+y³(1−y⁴)/4−gp. Use the [previous line](../../LAW-0255/gauge/README.md) scalar quadratures and shell weights, no gauge background, c=0, and no extra width. Infer the isotropic stress trace for a three-dimensional scalar depending on one position. On the periodic fourth-order stencil let Dᵢ=Σⱼ cᵢⱼ(yⱼ−yᵢ)²/2 with nearest coefficient 4/(3h²) and second −1/(12h²), spacing h. Then

    Θ=4(1−y⁴)²−32p²+32D,
    Δ(y²)=2yΔy+2D,
    F=4y⁸+16(∂zz−Δ)y²+32gyp.

The last identity matters even at nonzero momentum. Instead of subtracting kinetic and gradient densities, solve for V=W−16y² with source 4y⁸+32gyp, initial V=−16y², Vz=−32yp and add back the local term. Boundary data cannot be dropped. For a spatial harmonic with eigenvalue −ω², Wz equals the integral of F against cos(ωΔz). A local kick uses unity for every kernel. The wave energy (⟨Wz²−WΔW⟩)/2 changes by ⟨F Wz⟩ per unit z. The independent reduction shares y and the integrator. Its agreement checks source algebra and discretization, not the scalar trajectory.

## Measurements in the model

Use cap .25 in DOP853 with local steps as in wave.cpp. The input shell spacing .005 and cutoff .8 come from the parent. The readout is prescribed at z=900. Define R as the kinetic plus gradient energy in k≠0 divided by the kinetic energy in k=0. The mismatch is the rms of integrated F minus propagated Wz divided by the rms of mean-subtracted Wz. UV is the fraction of nonzero response energy from indices at or above n/4.

| Seed, sites | Mean Wz | rms fluctuating Wz | R | Mismatch |
|---|---:|---:|---:|---:|
| 255, 1024 |631.61|203.33|.23645|.836|
| 255, 2048 |632.33|197.49|.22876|.859|
| 256, 2048 |818.27|151.97|.15700|1.862|
| 255, 1024, half cap |627.82|201.59|.23695|.853|
| Uniform, 1024 |27.35|<10⁻¹³|0|undefined|
| 255, 2048, cutoff .02 |454.22|191.97|.28949|.558|

The two main comparisons pass 2/2 with no missing records. At z=250 R is only 1.07 and 1.31 times 10⁻¹¹ respectively. By z=900 the first four harmonics carry >97% of nonzero energy. The fixed mean velocities dq/d(mt_E) at that point are 3.824 and 4.949 times 10⁻¹². For B* they are 9.047 and 11.707 times 10⁻¹⁷. The two models share neither U nor α. The 255 spatial comparison shifts R by 3.4%, within the 10% gate, but changing the initial cutoff changes R by 27%. The single direction does not realize a full Gaussian three-dimensional volume. At z=900 the direct and reduced velocity fields differ by <5×10⁻¹² of the homogeneous velocity in all rows, the matter energy drift accounting for drag is below 1.5×10⁻⁹, and the absolute W work residual below 7×10⁻⁸. These small drifts do not ensure phase convergence.

[Extension](extra.md) doubles the period by duplicating the 1024-site preparation on 2048. The same ratio returns. Adding one subfundamental harmonic changes it to .24537, just 3.77%. **The forecast of >10% change fails.** Yet the first mode of the replicated solution goes from zero to Im(Wz₁)=100.55. The scalar line uses a geometry and spectral measure supplied externally. No derivation of duration or length from counts. A fundamental metric with these records survives.

## A bound on the neglected scalaron restoring term

This test holds the scalar trace and background fixed while linearizing the q force. A signed spatial stencil need not give nonnegative on-site D. Globally the summed second jumps squared are at most four times the summed nearest jumps squared. Thus ⟨|D|⟩≤(5/3)⟨D⟩. For matter energy E=⟨(1−y⁴)²+16p²+16D⟩ we get ⟨|Θ|⟩≤4E. Assume E≤2 for the exact semidiscrete evolution. It is nonincreasing by drag. For n≤2048 it follows that ||F||₂≤12√n in the rms norm, |Θ|≤8n pointwise. At the two equilibria A₀≥.95, A₀≤1, α₀<1 and |U″|≤2. The coefficient of the added term −L(X,z)W, possibly destabilizing, satisfies

    |L| ≤ (m/(.95mI))² [2+(330814+4)8nd] = Lmax.

Over T≤930, let X be the supremum of the rms time-and-space derivative norm combined in quadrature. The spatial part uses the same nonnegative quadratic form −Δ as the solver. The retarded energy inequality gives X≤12√n T+Lmax T² X since ||W||₂≤TX. The difference from the massless driven response has derivative norm ≤Lmax T²X. The [Arb boxes](check.log) give Lmax T²<3.82×10⁻¹¹ and absolute error <1.93×10⁻⁵ in normalized derivative units. The site displacement |εW|≤ε√n T X is below 1.57×10⁻¹⁶. The derivative energy divided by G⁴, (A₀mI/m)² ε² X²/(2d), stays below 9.38×10⁻¹⁶. This is the driven linear perturbation's energy only. No bound on instability of the inflaton to metric changes, gravity beyond test-field order or late relic abundance is implied.

[Lean](Source.lean) proves 13 algebraic steps. [Z3 and Arb](check.py) check six exclusions and three witnesses, bracket the static roots, and enclose conditional inequalities and rounded output checks at 128 and 192 bits. The energy inequality is analytical. No numerical trajectory is interval-certified. The shared launch code and DOP853 stage generator are inherited from LAW-0255/gauge. Simulations are synthetic with no observational likelihood. Replay via bash replay.sh or bash replay.sh --skip-lean with the parent Linux x86-64-v3 dependencies. The path file stores every 50 z, the spectrum groups lattice modes at 250,600,900. The homogeneous mismatch column is zero by convention with a denominator floor. First six lines of data reproduce baseline.log.
