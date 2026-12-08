# An exact all-exit witness for finite clock strength

This independent analytical check uses a clean one-dimensional chain and a single clock site. The witness strength was selected after examining a small grid of strengths. It is a supplementary counterexample with an exact proof, separate from the batch's prospective held-out scores.

Use hopping −1 and the band-center incident wave k = π/2. The two spin states see opposite onsite potentials ±g/2 at the same site. At that site the transmitted wave and the sum of incident and reflected waves have equal amplitude. The tight-binding equation then gives t₊ = 1/(1+iy), r₊ = t₊−1, with y=g/(4 sin k). The minus-spin amplitudes are their complex conjugates. Summing transmitted and reflected spin coherences per incident launch gives

$$C(g)=t_+t_-^*+r_+r_-^*=\frac{1-y^2}{(1+iy)^2}.$$

Here C is twice the up/down element of the collected spin density matrix. Changing the analyzer orientation conjugates C and the corresponding witness together. Both outgoing leads are included. At zero strength the visibility is one; the weak clock slope −Im C′(0)=1/(2 sin k) agrees with one-site density divided by unit-amplitude incident flux.

Suppose there is a single probability distribution for a random duration τ, independent of the coupling g, such that C(g)=E[exp(−igτ)]. For each τ write s=Im exp(−igτ). Then Re exp(−2igτ)=1−2s². It follows by taking expectations that

$$3-4\,\mathrm{Im}\,C(g)-2\,\mathrm{Re}\,C(2g)=\mathbb E[(1-2s)^2]\ge0.$$

At g=8 (y=2), Im C(g)=12/25. At g=16 (y=4), Re C(2g)=225/289. The left side is **−3447/7225**, strictly negative. Any positive-distribution model has an absolute error of at least 3447/43350 on one of those two quadratures. This excludes a common positive distribution even if it assigns weight to negative times. Increasing the physical coupling changes the scattering, so the result constrains a finite-strength clock model. It places no bound on a duration measured with a different, nondisturbing instrument.

[Lean](Pooled.lean) checks the rational quadratures, witness value and strict inequality (Lean 4.19.0, using propext). [Z3](clock.smt2) checks the universal polynomial inequality for a single phase, a feasible equality case, and the minimum simultaneous measurement error. The averaging step uses positivity and linearity of expectation. Run `bash replay.sh` with Lean 4.19.0 on PATH and Z3 4.13.3 (binary or shared library).
